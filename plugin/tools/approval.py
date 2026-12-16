#!/usr/bin/env python3
# spec: TOL-11
"""Freigabestand je Phasenschritt (TOL-11).

Aufruf:
    python approval.py steps
    python approval.py status  [--format text|json] [--root <Projektordner>]
    python approval.py submit  <schritt> [--ref ID] [--root <Projektordner>]
    python approval.py approve <schritt> [--ref ID] [--root <Projektordner>]
    python approval.py gate    --path <ziel> [--root <Projektordner>]
    python approval.py import-legacy [--write] [--root <Projektordner>]

Der Stand steht in ``docs/00-project/approvals.yaml``; nur dieses Werkzeug schreibt die Datei.
Exitcodes: 0 ok; 1 Befund oder abgelehnt; 2 Aufruf- oder Lesefehler. Nur Standardbibliothek.
Zugleich Modul für HOK-01 (Torprüfung) und HOK-02.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import document_status  # noqa: E402
from hook_common import find_project_root, limit_lines, normalize_path  # noqa: E402

APPROVALS = "docs/00-project/approvals.yaml"
SCHEMA = 1
FILE_COMMENT = "# Freigabestand je Phasenschritt. Nur tools/approval.py schreibt diese Datei."
ENTRY_STATUS = ("submitted", "approved")
IGNORED_NAMES = (".gitkeep",)
_CI = os.name == "nt"

MODULE_DOCS = "docs/02-technical/modules/"
MODULE_CONFIG = "config/modules/"


@dataclass(frozen=True)
class Step:
    id: str
    phase: int
    title: str
    scope: tuple[str, ...]
    gate: bool = False
    required: tuple[str, ...] = ()


MOCKUPS = "docs/02-technical/mockups/"
COMPONENT_MOCKUPS = MOCKUPS + "components/"
SURFACE_MOCKUPS = MOCKUPS + "surfaces/"

_FOUNDATION = (
    "docs/02-technical/data-model.md",
    "docs/02-technical/component-catalog.md",
    "docs/02-technical/design-basis.md",
    "docs/02-technical/security.md",
    "docs/02-technical/access-model.md",
    "config/app.yaml",
    "config/permissions.yaml",
    "config/components/**",
)
_MODULES = ("docs/02-technical/modules/**", "config/modules/**")

STEPS: tuple[Step, ...] = (
    Step("functional-basis", 1, "Features, Rollen, Lebenszyklen, Rollenkonzept",
         ("docs/01-functional/features-roles-lifecycles.md",)),
    Step("functional-mockups", 1, "Mockups der allgemeinen Richtung", ("docs/01-functional/mockups/**",)),
    Step("functional-spec", 1, "Fachliche Spezifikation",
         ("docs/01-functional/requirements.md", "docs/01-functional/features-roles-lifecycles.md"),
         gate=True, required=("docs/01-functional/requirements.md",)),
    Step("technology", 2, "Technologie-Empfehlung", ("docs/02-technical/technology-recommendation.md",)),
    Step("design-foundation", 2, "Grundlagen", _FOUNDATION),
    Step("component-mockups", 2, "Baustein-Mockups", (COMPONENT_MOCKUPS + "**",)),
    Step("modules", 2, "Module", _MODULES),
    Step("surface-mockups", 2, "Oberflächen-Mockups", (SURFACE_MOCKUPS + "**", MOCKUPS + "index.html")),
    Step("design", 2, "Technischer Entwurf gesamt", _FOUNDATION + _MODULES, gate=True,
         required=document_status.STANDARD_DOCS[1:]),
)
STEP_BY_ID = {s.id: s for s in STEPS}
GATES = tuple(s.id for s in STEPS if s.gate)


class ApprovalsError(Exception):
    """``approvals.yaml`` nicht lesbar oder nicht im erwarteten Format."""


# ---------------------------------------------------------------------------
# Muster, Umfang, Prüfsumme
# ---------------------------------------------------------------------------


def _pattern_re(pattern: str) -> re.Pattern[str]:
    out, i = [], 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out.append("(?:.*/)?")
            i += 3
        elif pattern.startswith("**", i):
            out.append(".*")
            i += 2
        elif pattern[i] == "*":
            out.append("[^/]*")
            i += 1
        elif pattern[i] == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(pattern[i]))
            i += 1
    return re.compile("".join(out) + r"\Z", re.IGNORECASE if _CI else 0)


def matches(pattern: str, rel: str) -> bool:
    return _pattern_re(pattern).match(rel) is not None


def _base_of(pattern: str) -> str:
    parts = []
    for part in pattern.split("/"):
        if any(c in part for c in "*?["):
            break
        parts.append(part)
    return "/".join(parts)


def expand(root: Path, patterns: tuple[str, ...] | list[str]) -> list[str]:
    """Vorhandene Dateien (relativ, ``/``), die eines der Muster treffen; ohne ``.gitkeep``; sortiert."""
    found: set[str] = set()
    for pattern in patterns:
        base = root / _base_of(pattern)
        if base.is_file():
            candidates = [base]
        elif base.is_dir():
            candidates = [p for p in base.rglob("*") if p.is_file()]
        else:
            candidates = []
        for p in candidates:
            if p.name in IGNORED_NAMES:
                continue
            rel = p.relative_to(root).as_posix()
            if matches(pattern, rel):
                found.add(rel)
    return sorted(found)


def file_hash(path: Path) -> str:
    """SHA-256 über den Inhalt ohne UTF-8-BOM, Zeilenenden CRLF als LF."""
    data = path.read_bytes()
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def scope_files(root: Path, step: Step) -> list[str]:
    return expand(root, step.scope)


def required_files(root: Path, step: Step) -> list[str]:
    req = list(step.required)
    if step.id == "design" and document_status.access_model_exists(root):
        req.append(document_status.ACCESS_MODEL)
    return req


# ---------------------------------------------------------------------------
# approvals.yaml lesen und schreiben (festes Teilformat, gültiges YAML)
# ---------------------------------------------------------------------------

_PLAIN_OK = re.compile(r"^[A-Za-z0-9_./][A-Za-z0-9_./ +()=,~äöüÄÖÜß-]*$")
_NUMBERISH = re.compile(r"^[0-9][0-9.eE+-]*$")


def _quote(value: str) -> str:
    if (_PLAIN_OK.match(value) and not value.endswith(" ") and not _NUMBERISH.match(value)
            and value.lower() not in ("true", "false", "null", "yes", "no", "on", "off", "~")):
        return value
    return json.dumps(value, ensure_ascii=False)


def _parse_token(text: str, lineno: int) -> tuple[str, str]:
    """(Wert, Rest) eines Schlüssels oder Werts; Anführungszeichen nach JSON."""
    text = text.lstrip(" ")
    if text.startswith('"'):
        try:
            value, end = json.JSONDecoder().raw_decode(text)
        except ValueError as exc:
            raise ApprovalsError(f"Zeile {lineno}: Zeichenkette nicht lesbar ({exc})") from None
        if not isinstance(value, str):
            raise ApprovalsError(f"Zeile {lineno}: Zeichenkette erwartet")
        return value, text[end:]
    return text, ""


def parse_approvals(text: str) -> dict:
    """Liest das Teilformat: Zuordnungen nach Einrückung, Werte einfach oder in doppelten Anführungszeichen."""
    rows: list[tuple[int, str, int]] = []
    for lineno, raw in enumerate(text.lstrip("﻿").splitlines(), 1):
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            raise ApprovalsError(f"Zeile {lineno}: Tabulator in der Einrückung")
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        rows.append((len(raw) - len(raw.lstrip(" ")), stripped, lineno))
    pos = 0

    def block(indent: int) -> dict:
        nonlocal pos
        result: dict = {}
        while pos < len(rows):
            ind, line, lineno = rows[pos]
            if ind < indent:
                break
            if ind > indent:
                raise ApprovalsError(f"Zeile {lineno}: unerwartete Einrückung")
            if line.startswith('"'):
                key, rest = _parse_token(line, lineno)
                rest = rest.lstrip(" ")
                if not rest.startswith(":"):
                    raise ApprovalsError(f"Zeile {lineno}: Doppelpunkt fehlt")
                rest = rest[1:]
            else:
                m = re.match(r"^([^:]+?)\s*:(?:\s+(.*)|)$", line)
                if not m:
                    raise ApprovalsError(f"Zeile {lineno}: Zeile ohne Schlüssel")
                key, rest = m.group(1), m.group(2) or ""
            if key in result:
                raise ApprovalsError(f"Zeile {lineno}: Schlüssel {key} doppelt")
            pos += 1
            rest = rest.strip()
            if rest.startswith('"'):
                value, tail = _parse_token(rest, lineno)
                tail = tail.strip()
                if tail and not tail.startswith("#"):
                    raise ApprovalsError(f"Zeile {lineno}: Text nach dem Wert")
                result[key] = value
            elif rest and not rest.startswith("#"):
                value = re.split(r"\s+#", rest, maxsplit=1)[0].strip()
                result[key] = {} if value == "{}" else value
            elif pos < len(rows) and rows[pos][0] > indent:
                result[key] = block(rows[pos][0])
            else:
                result[key] = None
        return result

    data = block(rows[0][0]) if rows else {}
    if rows and rows[0][0] != 0:
        raise ApprovalsError("Einrückung der ersten Zeile")
    return data


def _validate(data: dict) -> dict[str, dict]:
    if str(data.get("schema")) != str(SCHEMA):
        raise ApprovalsError(f"schema {data.get('schema')!r} unbekannt (erwartet {SCHEMA})")
    steps = data.get("steps") or {}
    if not isinstance(steps, dict):
        raise ApprovalsError("steps ist keine Zuordnung")
    for sid, entry in steps.items():
        if not isinstance(entry, dict):
            raise ApprovalsError(f"Schritt {sid}: keine Zuordnung")
        if entry.get("status") not in ENTRY_STATUS:
            raise ApprovalsError(f"Schritt {sid}: status {entry.get('status')!r} ungültig")
        if not isinstance(entry.get("date"), str):
            raise ApprovalsError(f"Schritt {sid}: date fehlt")
        files = entry.get("files")
        if files is None:
            entry["files"] = {}
        elif not isinstance(files, dict) or not all(isinstance(v, str) for v in files.values()):
            raise ApprovalsError(f"Schritt {sid}: files ungültig")
    return steps


def load(root: Path) -> dict[str, dict]:
    """Einträge je Schritt; leer, wenn die Datei fehlt. ApprovalsError bei unlesbarer Datei."""
    path = root / APPROVALS
    if not path.exists():
        return {}
    try:
        text = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise ApprovalsError(f"{APPROVALS} nicht lesbar ({exc})") from None
    try:
        return _validate(parse_approvals(text))
    except ApprovalsError as exc:
        raise ApprovalsError(f"{APPROVALS}: {exc}") from None


def render(steps: dict[str, dict]) -> str:
    order = [s.id for s in STEPS if s.id in steps] + sorted(k for k in steps if k not in STEP_BY_ID)
    lines = [FILE_COMMENT, f"schema: {SCHEMA}"]
    if not order:
        lines.append("steps: {}")
    else:
        lines.append("steps:")
    for sid in order:
        entry = steps[sid]
        lines.append(f"  {_quote(sid)}:")
        lines.append(f"    status: {entry['status']}")
        date = entry["date"]
        lines.append(f"    date: {date if re.fullmatch(r'\d{4}-\d{2}-\d{2}', date) else _quote(date)}")
        if entry.get("ref"):
            lines.append(f"    ref: {_quote(str(entry['ref']))}")
        files = entry.get("files") or {}
        if files:
            lines.append("    files:")
            for path in sorted(files):
                lines.append(f"      {_quote(path)}: {_quote(files[path])}")
        else:
            lines.append("    files: {}")
    return "\n".join(lines) + "\n"


def save(root: Path, steps: dict[str, dict]) -> None:
    path = root / APPROVALS
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".approvals_", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(render(steps).encode("utf-8"))
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


# ---------------------------------------------------------------------------
# Stand je Schritt
# ---------------------------------------------------------------------------


@dataclass
class StepState:
    id: str
    state: str  # open | submitted | approved | changed | legacy
    entry: dict | None = None
    changed: list[str] = field(default_factory=list)
    new: list[str] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)
    legacy: dict[str, str] = field(default_factory=dict)  # Pfad -> Kopfstatus

    @property
    def deviations(self) -> list[str]:
        return ([f"geändert: {p}" for p in self.changed] + [f"neu: {p}" for p in self.new]
                + [f"fehlt: {p}" for p in self.missing])


def _diff(root: Path, recorded: dict[str, str], current: list[str] | None) -> tuple[list[str], list[str], list[str]]:
    changed, missing = [], []
    for rel, digest in sorted(recorded.items()):
        p = root / rel
        if not p.is_file():
            missing.append(rel)
        elif file_hash(p) != digest:
            changed.append(rel)
    new = [] if current is None else [p for p in current if p not in recorded]
    return changed, new, missing


def step_state(root: Path, sid: str, entries: dict[str, dict]) -> StepState:
    step = STEP_BY_ID.get(sid)
    entry = entries.get(sid)
    if entry is None:
        legacy: dict[str, str] = {}
        for rel in scope_files(root, step) if step else []:
            try:
                status = document_status.legacy_status(root / rel)
            except OSError:
                status = None
            if status:
                legacy[rel] = status
        return StepState(sid, "legacy" if legacy else "open", legacy=legacy)
    current = scope_files(root, step) if step else None
    changed, new, missing = _diff(root, entry.get("files") or {}, current)
    state = entry["status"]
    if state == "approved" and (changed or new or missing):
        state = "changed"
    return StepState(sid, state, entry, changed, new, missing)


def unassigned_mockups(root: Path) -> list[str]:
    """Mockups direkt in ``docs/02-technical/mockups/`` (frühere Ablage): gehören zu keinem Schritt."""
    folder = root / MOCKUPS
    if not folder.is_dir():
        return []
    return sorted(MOCKUPS + p.name for p in folder.iterdir()
                  if p.is_file() and p.name != "index.html" and not p.name.startswith("."))


UNASSIGNED_TEXT = ("Mockups ohne Schritt (direkt in docs/02-technical/mockups/): nach components/ (Bausteine) "
                   "oder surfaces/ (Oberflächen) verschieben; /apptrellis:sync")


def all_states(root: Path, entries: dict[str, dict] | None = None) -> list[StepState]:
    entries = load(root) if entries is None else entries
    ids = [s.id for s in STEPS] + sorted(k for k in entries if k not in STEP_BY_ID)
    return [step_state(root, sid, entries) for sid in ids]


STATE_TEXT = {"open": "offen", "submitted": "zur Freigabe vorgelegt", "approved": "freigegeben",
              "changed": "geändert", "legacy": "Kopfstatus (Legacy)"}


# ---------------------------------------------------------------------------
# Torprüfung (HOK-01)
# ---------------------------------------------------------------------------


@dataclass
class GateResult:
    ok: bool
    lines: list[str] = field(default_factory=list)  # Tor und Stand, je Problem eine Zeile
    files: list[str] = field(default_factory=list)  # betroffene Dateien


def _key(rel: str) -> str:
    return rel.lower() if _CI else rel


def _relevant(rel: str, module: str | None) -> bool:
    """Datei des Tors ``design``, die für Code eines Moduls (oder allgemeinen Code) zählt."""
    k = _key(rel)
    in_docs, in_cfg = k.startswith(_key(MODULE_DOCS)), k.startswith(_key(MODULE_CONFIG))
    if not in_docs and not in_cfg:
        return True
    if module is None:
        return False
    m = _key(module)
    name = k[len(MODULE_DOCS):] if in_docs else k[len(MODULE_CONFIG):]
    if in_docs:
        return name == f"{m}.md" or name.startswith(f"{m}/")
    return name.startswith(f"{m}.") or name.startswith(f"{m}/")


def _legacy_gate(root: Path, gate: str, rel: str, module: str | None) -> list[str]:
    if gate == "functional-spec":
        docs = [document_status.STANDARD_DOCS[0]]
    else:
        docs = [d for d in document_status.required_documents(rel, root) if d != document_status.STANDARD_DOCS[0]]
    bad = []
    for doc in docs:
        ds = document_status.read_status(root / doc, doc)
        if ds.status != "approved":
            shown = {"missing": "fehlt", "none": "ohne Status"}.get(ds.status, ds.status)
            bad.append(f"{doc}: {shown}")
    return bad


def gate_check(root: Path, rel: str | None, entries: dict[str, dict] | None = None) -> GateResult:
    """Prüft die Tore für einen Schreibzugriff auf ``rel`` (relativ zur Projektwurzel).

    ApprovalsError, wenn ``approvals.yaml`` nicht lesbar ist."""
    if rel is None:
        return GateResult(True)
    top = rel.split("/", 1)[0]
    if top not in ("src", "prototype") or rel == top:
        return GateResult(True)
    entries = load(root) if entries is None else entries
    module = document_status.module_of(rel, root) if top == "src" else None
    result = GateResult(True)
    for gate in GATES:
        entry = entries.get(gate)
        if entry is None:
            bad = _legacy_gate(root, gate, rel, module)
            if bad:
                result.ok = False
                result.lines.append(f"Tor {gate}: kein Freigabestand; Kopfstatus nicht freigegeben")
                result.files += bad
            continue
        if entry["status"] != "approved":
            result.ok = False
            result.lines.append(f"Tor {gate}: zur Freigabe vorgelegt am {entry['date']}, noch nicht freigegeben")
            continue
        st = step_state(root, gate, entries)
        dev = [(p, f"geändert: {p}") for p in st.changed] + [(p, f"neu: {p}") for p in st.new] \
            + [(p, f"fehlt: {p}") for p in st.missing]
        if gate == "design":
            dev = [d for d in dev if _relevant(d[0], module)]
        if dev:
            result.ok = False
            result.lines.append(f"Tor {gate}: seit der Freigabe vom {entry['date']} geändert")
            result.files += [d[1] for d in dev]
    return result


def gate_message(target: str, result: GateResult) -> str:
    lines = [f"Schreiben nach {target} blockiert: Tor nicht freigegeben oder seit der Freigabe geändert."]
    lines += result.lines
    lines += limit_lines(result.files, max(1, 8 - len(result.lines)), "weitere Dateien")
    lines.append("Dokumentation und Konfiguration zuerst anpassen und mit /apptrellis:approve freigeben lassen; "
                 "erst danach Code schreiben.")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# submit, approve, import-legacy
# ---------------------------------------------------------------------------


class Refused(Exception):
    """Vorlage oder Freigabe abgelehnt (Exitcode 1)."""


class UsageError(Exception):
    """Aufruffehler (Exitcode 2)."""


def _check_files(root: Path, step: Step, files: list[str]) -> None:
    if not files:
        raise Refused(f"{step.id}: Umfang leer ({', '.join(step.scope)})")
    absent = [r for r in required_files(root, step) if not (root / r).is_file()]
    if absent:
        raise Refused(f"{step.id}: Pflichtdateien fehlen: {', '.join(absent)}")


def _today() -> str:
    return datetime.date.today().isoformat()


def submit(root: Path, sid: str, ref: str | None) -> dict:
    step = _step(sid)
    entries = load(root)
    files = scope_files(root, step)
    _check_files(root, step, files)
    entry = {"status": "submitted", "date": _today(), "files": {f: file_hash(root / f) for f in files}}
    if ref:
        entry["ref"] = ref
    entries[sid] = entry
    save(root, entries)
    return entry


def approve(root: Path, sid: str, ref: str | None) -> dict:
    """Mit vorgelegtem Eintrag: genau den vorgelegten Inhalt freigeben (sonst ablehnen).
    Ohne vorgelegten Eintrag: den aktuellen Inhalt freigeben."""
    step = _step(sid)
    entries = load(root)
    old = entries.get(sid)
    files = scope_files(root, step)
    _check_files(root, step, files)
    hashes = {f: file_hash(root / f) for f in files}
    if old is not None and old["status"] == "submitted":
        recorded = old.get("files") or {}
        diff = [f"geändert: {f}" for f in files if f in recorded and recorded[f] != hashes[f]]
        diff += [f"neu: {f}" for f in files if f not in recorded]
        diff += [f"fehlt: {f}" for f in recorded if f not in hashes]
        if diff:
            raise Refused("\n".join([f"{sid}: seit der Vorlage geändert; erneut vorlegen."]
                                    + limit_lines(diff, 10, "weitere Dateien")))
        ref = ref or old.get("ref")
    entry = {"status": "approved", "date": _today(), "files": hashes}
    if ref:
        entry["ref"] = ref
    entries[sid] = entry
    save(root, entries)
    return entry


def import_legacy(root: Path, write: bool) -> list[str]:
    entries = load(root)
    out: list[str] = []
    for step in STEPS:
        if step.id in entries:
            continue
        files = scope_files(root, step)
        heads = {}
        for rel in files:
            status = document_status.legacy_status(root / rel)
            if status:
                heads[rel] = status
        if not heads:
            out.append(f"AUSGELASSEN {step.id}: keine Datei mit Kopfstatus")
            continue
        notyet = [f"{r} ({s})" for r, s in heads.items() if s != "approved"]
        if notyet:
            out.append(f"AUSGELASSEN {step.id}: nicht freigegeben: {', '.join(notyet[:5])}"
                       + (f" und {len(notyet) - 5} weitere" if len(notyet) > 5 else ""))
            continue
        absent = [r for r in required_files(root, step) if not (root / r).is_file()]
        if absent:
            out.append(f"AUSGELASSEN {step.id}: Pflichtdateien fehlen: {', '.join(absent)}")
            continue
        entries[step.id] = {"status": "approved", "date": _today(), "ref": "legacy",
                            "files": {f: file_hash(root / f) for f in files}}
        out.append(f"{'GESCHRIEBEN' if write else 'VORSCHLAG'} {step.id}: approved, ref legacy, {len(files)} Dateien")
    if write and any(line.startswith("GESCHRIEBEN") for line in out):
        save(root, entries)
    return out


def _step(sid: str) -> Step:
    step = STEP_BY_ID.get(sid)
    if step is None:
        raise UsageError(f"Unbekannter Schritt {sid}. Bekannt: {', '.join(STEP_BY_ID)}")
    return step


# ---------------------------------------------------------------------------
# Kommandozeile
# ---------------------------------------------------------------------------


def _root_for(arg: str | None) -> Path | None:
    if arg:
        r = Path(arg)
        return r.resolve() if (r / "apptrellis.yaml").is_file() else None
    return find_project_root(Path.cwd())


def _steps_table() -> str:
    rows = []
    for s in STEPS:
        marks = ["Tor"] if s.gate else []
        req = f"; Pflicht: {', '.join(s.required)}" if s.required else ""
        rows.append(f"{s.id}  Phase {s.phase}  {s.title}{' [' + ', '.join(marks) + ']' if marks else ''}\n"
                    f"  Umfang: {', '.join(s.scope)}{req}")
    return "\n".join(rows)


def _state_json(st: StepState) -> dict:
    e = st.entry or {}
    return {"step": st.id, "state": st.state, "date": e.get("date"), "ref": e.get("ref"),
            "files": len(e.get("files") or {}), "changed": st.changed, "new": st.new, "missing": st.missing,
            "legacy": st.legacy}


def state_lines(st: StepState, limit: int = 5) -> list[str]:
    e = st.entry or {}
    head = f"{st.id}: {STATE_TEXT.get(st.state, st.state)}"
    if e:
        head += f" ({e.get('date')}{', ' + str(e['ref']) if e.get('ref') else ''}; {len(e.get('files') or {})} Dateien)"
    if st.legacy:
        counts: dict[str, int] = {}
        for s in st.legacy.values():
            counts[s] = counts.get(s, 0) + 1
        head += " (" + ", ".join(f"{n} {s}" for s, n in sorted(counts.items())) + ")"
    return [head] + ["  " + d for d in limit_lines(st.deviations, limit, "weitere")]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="approval.py", description="Freigabestand je Phasenschritt")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("steps")
    p = sub.add_parser("status")
    p.add_argument("--format", choices=("text", "json"), default="text")
    p.add_argument("--root")
    for name in ("submit", "approve"):
        p = sub.add_parser(name)
        p.add_argument("step")
        p.add_argument("--ref")
        p.add_argument("--root")
    p = sub.add_parser("gate")
    p.add_argument("--path", required=True)
    p.add_argument("--root")
    p = sub.add_parser("import-legacy")
    p.add_argument("--write", action="store_true")
    p.add_argument("--root")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0
    if args.cmd == "steps":
        print(_steps_table())
        return 0
    root = _root_for(args.root)
    if root is None:
        print("Projektwurzel (apptrellis.yaml) nicht gefunden.", file=sys.stderr)
        return 2
    try:
        if args.cmd == "status":
            states = all_states(root)
            if args.format == "json":
                print(json.dumps([_state_json(s) for s in states], ensure_ascii=False, indent=2))
            else:
                print("\n".join(line for s in states for line in state_lines(s)))
                loose = unassigned_mockups(root)
                if loose:
                    print("\n".join([UNASSIGNED_TEXT] + ["  " + x for x in limit_lines(loose, 5, "weitere")]))
            return 0
        if args.cmd in ("submit", "approve"):
            func = submit if args.cmd == "submit" else approve
            entry = func(root, args.step, args.ref)
            print(f"{args.step}: {STATE_TEXT[entry['status']]} ({entry['date']}; {len(entry['files'])} Dateien)")
            return 0
        if args.cmd == "gate":
            base = Path(args.root).resolve() if args.root else Path.cwd()
            rel = normalize_path(args.path, root, cwd=base).relative
            result = gate_check(root, rel)
            if result.ok:
                print(f"{args.path}: Tore freigegeben")
                return 0
            print(gate_message(args.path, result))
            return 1
        lines = import_legacy(root, args.write)
        print("\n".join(lines) if lines else "Alle Schritte haben einen Eintrag.")
        return 0
    except Refused as exc:
        print(f"Abgelehnt: {exc}", file=sys.stderr)
        return 1
    except UsageError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    except (ApprovalsError, OSError) as exc:
        print(f"Fehler beim Lesen oder Schreiben: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except Exception:
            pass
    sys.exit(main())
