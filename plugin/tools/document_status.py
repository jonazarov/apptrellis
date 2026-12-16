#!/usr/bin/env python3
# spec: TOL-02
"""Kopfstatus und Pflichtdokumente (TOL-02).

Der Freigabestand steht je Phasenschritt in ``docs/00-project/approvals.yaml`` (TOL-11). Dieses Werkzeug
liest den Status im Kopf der Dokumente, der in bestehenden Projekten weiter gilt, solange der Schritt
keinen Eintrag hat (Legacy), und den Kopf für die Formprüfung (TOL-10).

Aufruf:
    python document_status.py status   <Datei>
    python document_status.py list     [--root <Projektordner>] [--format text|json]
    python document_status.py required <Pfad> [--root <Projektordner>]
    python document_status.py gate     <Pfad> [--root <Projektordner>] [--format text|json]

Das Werkzeug schreibt nie. Nur Standardbibliothek.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hook_common import find_project_root, normalize_path  # noqa: E402

VALID_STATUS = ("draft", "submitted", "approved")

STANDARD_DOCS = (
    "docs/01-functional/requirements.md",
    "docs/02-technical/data-model.md",
    "docs/02-technical/component-catalog.md",
    "docs/02-technical/design-basis.md",
    "docs/02-technical/security.md",
)
ACCESS_MODEL = "docs/02-technical/access-model.md"
PERMISSIONS = "config/permissions.yaml"
MODULE_DIR = "docs/02-technical/modules"
MODULE_CONFIG_DIR = "config/modules"

_KEY_RE = re.compile(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$")


@dataclass(frozen=True)
class DocStatus:
    path: str
    status: str  # draft | submitted | approved | none | invalid | missing
    version: str | None = None
    date: str | None = None


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_header(text: str) -> dict[str, list[str]] | None:
    """Liest den Kopf am Dateianfang (zwischen zwei Zeilen ``---``). ``None``: kein Kopf.

    Rückgabe: Schlüssel -> Liste der Werte (mehrfache Schlüssel bleiben erkennbar)."""
    if text.startswith("﻿"):
        text = text[1:]
    lines = text.splitlines()
    if not lines or lines[0].rstrip() != "---":
        return None
    result: dict[str, list[str]] = {}
    for line in lines[1:]:
        if line.rstrip() == "---":
            return result
        m = _KEY_RE.match(line)
        if m:
            result.setdefault(m.group(1), []).append(_unquote(m.group(2)))
    return None  # Kopf nicht geschlossen


def status_of_text(text: str) -> tuple[str, str | None, str | None]:
    """(Status, Version, Datum) aus dem Dateitext.

    Status ``none``: Kopf ohne ``status`` (zulässig); ``invalid``: kein Kopf, mehrfacher oder ungültiger Wert."""
    header = parse_header(text)
    if header is None:
        return "invalid", None, None
    version = header.get("version", [None])[0]
    date = header.get("date", [None])[0]
    values = header.get("status", [])
    if not values:
        return "none", version, date
    if len(values) != 1 or values[0] not in VALID_STATUS:
        return "invalid", version, date
    return values[0], version, date


def read_text(path: Path) -> str:
    data = path.read_bytes()
    return data.decode("utf-8", "replace")


def read_status(path: Path, label: str | None = None) -> DocStatus:
    """Status einer Datei; ``missing`` wenn sie fehlt. Wirft OSError bei nicht lesbarer Datei."""
    label = label if label is not None else path.as_posix()
    if not path.is_file():
        return DocStatus(label, "missing")
    status, version, date = status_of_text(read_text(path))
    return DocStatus(label, status, version, date)


_COMMENT_STATUS = re.compile(r"^\s*(?:#|<!--)?\s*status\s*:\s*[\"']?(draft|submitted|approved)[\"']?\s*(?:-->)?\s*$")


def legacy_status(path: Path) -> str | None:
    """Kopfstatus einer Datei aus der Zeit vor dem Freigabestand je Phasenschritt; ``None``: keiner.

    Markdown: ``status`` im Kopf (gültiger Wert). YAML: Kommentarzeilen am Dateianfang (``# status: …``).
    HTML: erster Kommentar ``<!-- … -->`` am Dateianfang. Wirft OSError bei nicht lesbarer Datei."""
    name = path.name.lower()
    text = read_text(path).lstrip("\ufeff")
    if name.endswith((".md", ".markdown")):
        status = status_of_text(text)[0]
        return status if status in VALID_STATUS else None
    if name.endswith((".yaml", ".yml")):
        lines = []
        for line in text.splitlines():
            if not line.strip().startswith("#"):
                break
            lines.append(line.strip()[1:])
    elif name.endswith((".html", ".htm")):
        head = text[:4000]
        start = head.find("<!--")
        if start < 0 or head[:start].strip() and not head[:start].lstrip().lower().startswith("<!doctype"):
            return None
        end = head.find("-->", start)
        lines = head[start + 4: end if end >= 0 else len(head)].splitlines()
    else:
        return None
    for line in lines:
        m = _COMMENT_STATUS.match(line)
        if m:
            return m.group(1)
    return None


def access_model_exists(root: Path) -> bool:
    return (root / ACCESS_MODEL).exists() or (root / PERMISSIONS).exists()


def module_of(rel: str, root: Path) -> str | None:
    """Name des Moduls, wenn der erste Ordner unter ``src/`` ein Modul ist."""
    parts = rel.split("/")
    if len(parts) < 3 or parts[0] != "src":
        return None
    folder = parts[1]
    if (root / MODULE_DIR / f"{folder}.md").exists():
        return folder
    cfg = root / MODULE_CONFIG_DIR
    if cfg.is_dir():
        try:
            if any(p.stem == folder or p.name.startswith(folder + ".") for p in cfg.iterdir()):
                return folder
        except OSError:
            pass
    return None


def required_documents(rel: str | None, root: Path) -> list[str]:
    """Pflichtdokumente (relativ, mit ``/``) für einen Zielpfad unter ``src/`` oder ``prototype/``."""
    if rel is None:
        return []
    top = rel.split("/", 1)[0]
    if top not in ("src", "prototype") or rel == top:
        return []
    docs = list(STANDARD_DOCS)
    if access_model_exists(root):
        docs.append(ACCESS_MODEL)
    if top == "src":
        module = module_of(rel, root)
        if module:
            docs.append(f"{MODULE_DIR}/{module}.md")
    return docs


def gate(rel: str | None, root: Path) -> list[DocStatus]:
    return [read_status(root / d, d) for d in required_documents(rel, root)]


def list_documents(root: Path) -> list[DocStatus]:
    result: list[DocStatus] = []
    base = root / "docs"
    if not base.is_dir():
        return result
    for p in sorted(base.rglob("*.md"), key=lambda x: x.relative_to(root).as_posix()):
        try:
            text = read_text(p)
        except OSError:
            continue
        if parse_header(text) is None:
            continue
        status, version, date = status_of_text(text)
        result.append(DocStatus(p.relative_to(root).as_posix(), status, version, date))
    return result


# ---------------------------------------------------------------------------
# Kommandozeile
# ---------------------------------------------------------------------------


def _root_for(args, hint: Path | None = None) -> Path | None:
    if args.root:
        r = Path(args.root)
        return r.resolve() if (r / "apptrellis.yaml").is_file() else None
    start = Path.cwd()
    root = find_project_root(start)
    if root is None and hint is not None:
        root = find_project_root(hint if hint.is_dir() else hint.parent)
    return root


def _rel_of(path_arg: str, root: Path, args) -> str | None:
    base = Path(args.root).resolve() if args.root else Path.cwd()
    return normalize_path(path_arg, root, cwd=base).relative


def _fmt(items: list[DocStatus], fmt: str, required: set[str] | None = None) -> str:
    required = required or set()
    if fmt == "json":
        return json.dumps(
            [
                {
                    "path": d.path,
                    "status": d.status,
                    "version": d.version,
                    "date": d.date,
                    "required": d.path in required,
                    "ok": d.status == "approved",
                }
                for d in items
            ],
            ensure_ascii=False,
            indent=2,
        )
    if not items:
        return "(keine Dokumente)"
    width = max(len(d.path) for d in items)
    return "\n".join(
        f"{d.path.ljust(width)}  {d.status.ljust(9)}  {(d.version or '-').ljust(8)}  {d.date or '-'}" for d in items
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="document_status.py", description="Status und Pflichtdokumente")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("status")
    p.add_argument("file")
    p = sub.add_parser("list")
    p.add_argument("--root")
    p.add_argument("--format", choices=("text", "json"), default="text")
    p = sub.add_parser("required")
    p.add_argument("path")
    p.add_argument("--root")
    p = sub.add_parser("gate")
    p.add_argument("path")
    p.add_argument("--root")
    p.add_argument("--format", choices=("text", "json"), default="text")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0

    try:
        if args.cmd == "status":
            ds = read_status(Path(args.file))
            print(ds.status)
            return 0 if ds.status in VALID_STATUS or ds.status == "none" else 3
        if args.cmd == "list":
            root = _root_for(args)
            if root is None:
                print("Projektwurzel (apptrellis.yaml) nicht gefunden.", file=sys.stderr)
                return 2
            print(_fmt(list_documents(root), args.format, set(STANDARD_DOCS)))
            return 0
        root = _root_for(args, Path(args.path))
        if root is None:
            print("Projektwurzel (apptrellis.yaml) nicht gefunden.", file=sys.stderr)
            return 2
        rel = _rel_of(args.path, root, args)
        if args.cmd == "required":
            for d in required_documents(rel, root):
                print(d)
            return 0
        items = gate(rel, root)
        print(_fmt(items, args.format, {d.path for d in items}))
        return 0 if all(d.status == "approved" for d in items) else 1
    except OSError as exc:
        print(f"Fehler beim Lesen: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except Exception:
            pass
    sys.exit(main())
