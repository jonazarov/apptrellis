#!/usr/bin/env python3
# spec: TOL-10
"""Formprüfung der Projektdokumente (TOL-10).

Prüft Markdown-Dokumente unter ``docs/`` gegen die Dokumentkonventionen
(``templates/document-conventions.md``): Kopf (Version, Datum; ``status`` optional), Titel, Inhaltsverzeichnis, Änderungsprotokoll,
offene Platzhalter, IDs, Dateinamen der Prüfberichte. Prüft nur die Form, nie den Inhalt.
Nur Standardbibliothek; schreibt nie.

Aufruf:
    python check_docs.py [<Datei oder Ordner> ...] [--root <Projektordner>]

Ohne Pfad: alle Dokumente unter ``docs/``. Exitcodes: 0 keine Befunde, 1 Befunde, 2 Aufruffehler.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import approval  # noqa: E402
import document_status  # noqa: E402
from hook_common import find_project_root  # noqa: E402

VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
DATE_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$")
PLACEHOLDER_RE = re.compile(r"\{\{[A-Z0-9_…. ]+\}\}")
ID_PREFIXES = ("REQ", "DEC", "OQ", "RD", "EXC", "CHG", "LRN")
ID_RE = re.compile(r"^(" + "|".join(ID_PREFIXES) + r")-(\d+)$")
LOOSE_ID_RE = re.compile(r"^(" + "|".join(ID_PREFIXES) + r")[-_ ]?\d+$", re.IGNORECASE)
REVIEW_KINDS = (
    "re-review", "review", "hardening", "drift", "user-test", "tests", "sync", "rules", "classification",
    "assessment",
)
REVIEW_NAME_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}-(" + "|".join(REVIEW_KINDS) + r")(-[a-z0-9]+(-[a-z0-9]+)*)?\.md$"
)
REVIEW_EXCEPTIONS = ("maturity-decision.md", "README.md")
FENCE_RE = re.compile(r"^(```|~~~)")


def _lines_outside_code(text: str) -> list[str]:
    out, fenced = [], False
    for line in text.splitlines():
        if FENCE_RE.match(line.strip()):
            fenced = not fenced
            continue
        if not fenced:
            out.append(line)
    return out


def _table_ids(lines: list[str]) -> list[str]:
    """Erste Spalte aller Tabellenzeilen, deren Tabelle mit der Spalte ``ID`` beginnt."""
    ids, in_id_table = [], False
    for line in lines:
        stripped = line.strip()
        if not stripped.startswith("|"):
            in_id_table = False
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        first = cells[0].strip("`* ") if cells else ""
        if first.upper() == "ID" or first.endswith("-ID"):
            in_id_table = True
            continue
        if in_id_table and first and not set(first) <= set("-: "):
            ids.append(first)
    return ids


def check_text(rel: str, text: str, presented: bool = False) -> list[tuple[str, str]]:
    """Befunde eines Dokuments als Liste ``(Code, Meldung)``.

    ``presented``: Das Dokument gehört zu einem vorgelegten oder freigegebenen Phasenschritt (TOL-11)."""
    found: list[tuple[str, str]] = []
    status, version, date = document_status.status_of_text(text)
    header = document_status.parse_header(text)
    presented = presented or status in ("submitted", "approved")
    if header is None:
        found.append(("HEAD", "Kopf fehlt (---, version, date, ---)."))
    else:
        if status == "invalid":
            found.append(("STATUS", "status ist nicht draft, submitted oder approved (status ist optional)."))
        if not version or not VERSION_RE.match(version):
            found.append(("VERSION", "version fehlt oder hat nicht die Form x.y.z."))
        if not date or not DATE_RE.match(date):
            found.append(("DATE", "date fehlt oder hat nicht die Form JJJJ-MM-TT."))

    lines = _lines_outside_code(text)
    if not any(line.startswith("# ") for line in lines):
        found.append(("TITLE", "Titel (# …) fehlt."))
    headings = [line[3:].strip() for line in lines if line.startswith("## ")]
    if not any(h.lower().lstrip("0123456789. ") == "inhalt" for h in headings):
        found.append(("TOC", "Inhaltsverzeichnis (## Inhalt) fehlt."))
    if not headings or "änderungsprotokoll" not in headings[-1].lower():
        found.append(("CHANGELOG", "Änderungsprotokoll fehlt oder ist nicht der letzte Abschnitt."))
    elif version and VERSION_RE.match(version):
        start = max(i for i, line in enumerate(lines) if line.startswith("## "))
        rows = [line for line in lines[start:] if line.strip().startswith("|")]
        if not any(re.search(r"\|\s*" + re.escape(version) + r"\s*\|", row) for row in rows):
            found.append(("CHANGELOG_VERSION", f"Änderungsprotokoll hat keinen Eintrag für Version {version}."))

    body = "\n".join(lines)
    placeholders = sorted(set(PLACEHOLDER_RE.findall(body)))
    if placeholders and presented:
        shown = ", ".join(placeholders[:5]) + (" …" if len(placeholders) > 5 else "")
        found.append(("PLACEHOLDER", f"Offene Platzhalter in einem vorgelegten oder freigegebenen Dokument: {shown}"))
    elif placeholders:
        found.append(("HINWEIS", f"{len(placeholders)} offene Platzhalter (vor der Freigabe zu ersetzen)."))
    if "<!--" in body and presented:
        found.append(("COMMENT", "Kommentar der Vorlage (<!-- … -->) nicht entfernt."))

    seen: set[str] = set()
    for value in _table_ids(lines):
        if ID_RE.match(value):
            if value in seen:
                found.append(("ID_DUPLICATE", f"ID {value} ist mehrfach vergeben."))
            seen.add(value)
        elif LOOSE_ID_RE.match(value):
            found.append(("ID_FORMAT", f"ID {value} hat nicht die Form XX-001."))

    name = rel.rsplit("/", 1)[-1]
    if "/03-review/" in "/" + rel and name not in REVIEW_EXCEPTIONS and not REVIEW_NAME_RE.match(name):
        found.append(("REVIEW_NAME", "Dateiname eines Prüfberichts: <JJJJ-MM-TT>-<art>[-<gegenstand>].md "
                                     f"(Arten: {', '.join(sorted(REVIEW_KINDS))})."))
    return found


def collect(paths: list[str], root: Path) -> tuple[list[Path], list[str]]:
    files, missing = [], []
    for arg in paths or ["docs"]:
        path = Path(arg)
        if not path.is_absolute():
            path = root / path
        if path.is_dir():
            files.extend(sorted(p for p in path.rglob("*.md") if p.is_file()))
        elif path.is_file():
            files.append(path)
        else:
            missing.append(arg)
    return files, missing


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="check_docs.py", description="Formprüfung der Projektdokumente")
    parser.add_argument("paths", nargs="*")
    parser.add_argument("--root")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0
    root = Path(args.root).resolve() if args.root else (find_project_root(Path.cwd()) or Path.cwd())
    files, missing = collect(args.paths, root)
    for arg in missing:
        print(f"Nicht gefunden: {arg}", file=sys.stderr)
    if missing:
        return 2
    try:
        presented = {f for e in approval.load(root).values() for f in (e.get("files") or {})}
    except approval.ApprovalsError as exc:
        print(f"Freigabestand nicht lesbar: {exc}", file=sys.stderr)
        return 2
    findings = hints = 0
    for path in files:
        try:
            rel = path.resolve().relative_to(root.resolve()).as_posix()
        except ValueError:
            rel = path.as_posix()
        try:
            text = document_status.read_text(path)
        except (OSError, UnicodeDecodeError) as exc:
            print(f"{rel}: READ nicht lesbar ({exc})")
            findings += 1
            continue
        for code, message in check_text(rel, text, rel in presented):
            print(f"{rel}: {code} {message}")
            if code == "HINWEIS":
                hints += 1
            else:
                findings += 1
    print(f"Geprüft: {len(files)} Dokumente. Befunde: {findings}, Hinweise: {hints}.")
    return 1 if findings else 0


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except (AttributeError, ValueError):
            pass
    sys.exit(main())
