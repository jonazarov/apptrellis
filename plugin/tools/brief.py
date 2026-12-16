#!/usr/bin/env python3
# spec: TOL-09
"""Startwerkzeug der Befehle (TOL-09): Voraussetzungen, Stand in Kurzform, Leseliste.

Aufruf:
    python brief.py start <befehl> [--root <Projektordner>]
    python brief.py elements [--root <Projektordner>]
    python brief.py tech  <name> [<Nr> ...] [--root <Projektordner>]
    python brief.py tech  --list [--root <Projektordner>]
    python brief.py doctor
    python brief.py update [--root <Projektordner>]

``start`` ersetzt die gemeinsamen Startschritte der Befehle: Es prüft die Voraussetzungen, gibt den Stand
des Projekts in Kurzform aus und nennt die Regeldateien, die der Befehl liest (rules/reading.yaml).
``elements`` gibt Klassen, Schutzbedarfsstufen und, wenn konfiguriert, alle Prozesselemente mit Variante
und Inhalt aus (ersetzt das Lesen von rules/process-elements.yaml).
``tech`` gibt von einem Technologie-Skill nur die genannten Punkte aus.
``update`` vergleicht die installierte Fassung des Plugins mit dem neuesten Release-Tag der Quelle des
Marketplaces und nennt die Befehle zur Aktualisierung (führt sie nicht aus).

Exitcodes: 0 Ausgabe erstellt (auch mit Zeile ``STOP``); 2 Aufruf- oder Lesefehler; 3 Skill nicht gefunden.
Das Werkzeug schreibt nie. Nur Standardbibliothek.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import approval  # noqa: E402
import document_status  # noqa: E402
import project_config  # noqa: E402
from hook_common import find_project_root  # noqa: E402

PLUGIN = Path(__file__).resolve().parent.parent
RULES = PLUGIN / "rules"
READING = RULES / "reading.yaml"
ELEMENTS = RULES / "process-elements.yaml"
PROJECT_DIR = "docs/00-project"
WAYS = f"{PROJECT_DIR}/ways-of-working.md"
PACKAGE_HINT = {
    "yaml": "PyYAML fehlt (nötig für check_config.py): `python -m pip install pyyaml`, nur nach Rückfrage.",
    "openpyxl": "openpyxl fehlt (Anonymisierung von Excel-Dateien); Installation nur nach Rückfrage.",
    "pytesseract": "pytesseract fehlt (Unkenntlichmachen von Bildern); Installation nur nach Rückfrage.",
}
_ID = re.compile(r"^[A-Z]{2,4}-\d+$")
_CELL_SPLIT = re.compile(r"(?<!\\)\|")


# ---------------------------------------------------------------------------
# Leser einer YAML-Teilmenge: Zuordnungen nach Einrückung, einfache Werte, [a, b], {}, Listen aus Werten
# ---------------------------------------------------------------------------


def _strip_comment(line: str) -> str:
    out: list[str] = []
    quote = ""
    for i, ch in enumerate(line):
        if quote:
            if ch == quote:
                quote = ""
        elif ch in "\"'":
            quote = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t"):
            break
        out.append(ch)
    return "".join(out).rstrip()


def _scalar(value: str):
    value = value.strip()
    if value == "{}":
        return {}
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        return [_scalar(v) for v in inner.split(",")] if inner else []
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_yaml(text: str):
    rows: list[tuple[int, str]] = []
    for raw in text.lstrip("﻿").splitlines():
        line = _strip_comment(raw)
        if line.strip():
            rows.append((len(line) - len(line.lstrip(" ")), line.strip()))
    pos = 0

    def block(indent: int):
        nonlocal pos
        if rows[pos][1].startswith("- "):
            items = []
            while pos < len(rows) and rows[pos][0] == indent and rows[pos][1].startswith("- "):
                items.append(_scalar(rows[pos][1][2:]))
                pos += 1
            return items
        result: dict = {}
        while pos < len(rows) and rows[pos][0] == indent:
            key, sep, rest = rows[pos][1].partition(":")
            if not sep:
                raise ValueError(f"Zeile ohne Schlüssel: {rows[pos][1]}")
            pos += 1
            if rest.strip():
                result[key.strip()] = _scalar(rest)
            elif pos < len(rows) and rows[pos][0] > indent:
                result[key.strip()] = block(rows[pos][0])
            else:
                result[key.strip()] = None
        return result

    return block(rows[0][0]) if rows else {}


def _load(path: Path) -> dict:
    return parse_yaml(path.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Register unter docs/00-project/ (erste Tabelle, deren Kopf mit "ID" beginnt)
# ---------------------------------------------------------------------------


def read_register(path: Path) -> list[dict[str, str]]:
    """Einträge eines Registers; Platzhalterzeilen der Vorlage zählen nicht. Fehlt die Datei: leere Liste."""
    if not path.is_file():
        return []
    header: list[str] | None = None
    rows: list[dict[str, str]] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        s = line.strip()
        if not s.startswith("|"):
            if header is not None:
                break
            continue
        cells = [c.strip().replace("\\|", "|") for c in _CELL_SPLIT.split(s.strip("|"))]
        if header is None:
            if cells and cells[0] == "ID":
                header = cells
            continue
        if cells and _ID.match(cells[0]):
            rows.append(dict(zip(header, cells)))
    return rows


def _col(row: dict[str, str], *prefixes: str) -> str:
    for key, value in row.items():
        if key.startswith(prefixes):
            return value
    return ""


def _short(text: str, limit: int = 90) -> str:
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


# ---------------------------------------------------------------------------
# start
# ---------------------------------------------------------------------------


def _plugin_version() -> str:
    try:
        return json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")).get("version", "?")
    except (OSError, ValueError):
        return "?"


def _paths(names) -> list[str]:
    return [(RULES / n).as_posix() for n in (names or [])]


def _element_lines(cfg: dict, wanted, table: dict) -> list[str]:
    elements = cfg.get("elements") or {}
    cls = cfg.get("class")
    keys = list(elements) if wanted == "all" else [k for k in (wanted or []) if k in elements]
    lines = []
    for key in keys:
        variant = elements[key].get("variant")
        note = elements[key].get("note")
        spec = (table.get("elements") or {}).get(key) or {}
        meaning = (spec.get("variants") or {}).get(variant)
        if meaning is None:
            meaning = ((spec.get("extra-values") or {}).get(variant) or {}).get("meaning", "")
        marks = []
        if variant != cls:
            marks.append(f"Abweichung vom Standard {cls}")
        if note and re.search(r"\b(DEC|EXC)-\d+", note):
            marks.append(note)
        mark = f" ({'; '.join(marks)})" if marks else ""
        lines.append(f"  {key} = {variant}{mark}: {meaning}")
    return lines


def _floor_lines(cfg: dict, table: dict) -> list[str]:
    prot = (table.get("protection") or {}).get(cfg.get("protection") or "") or {}
    out = [f"  {k} mindestens {v}" for k, v in (prot.get("floors") or {}).items()]
    out += [f"  {e}" for e in (prot.get("extra") or [])]
    return out


def start(command: str, root_arg: str | None) -> int:
    try:
        table = _load(READING)
    except (OSError, ValueError) as exc:
        print(f"Lesetabelle nicht lesbar: {exc}", file=sys.stderr)
        return 2
    entry = (table.get("commands") or {}).get(command)
    if entry is None:
        print(f"Unbekannter Befehl: {command}. Bekannt: {', '.join(table.get('commands') or {})}", file=sys.stderr)
        return 2
    mode = entry.get("config", "required")
    out = [f"AppTrellis {command} (Plugin {_plugin_version()}, Python {sys.version_info[0]}.{sys.version_info[1]})"]
    stops: list[str] = []
    hints: list[str] = []
    for pkg in entry.get("packages") or []:
        if importlib.util.find_spec(pkg) is None:
            hints.append(PACKAGE_HINT.get(pkg, f"Paket {pkg} fehlt."))

    root = Path(root_arg).resolve() if root_arg else find_project_root(Path.cwd())
    cfg: dict | None = None
    if mode != "none":
        if root is None or not (root / project_config.FILE_NAME).is_file():
            root = root or Path.cwd()
            if mode == "required":
                stops.append("`apptrellis.yaml` fehlt. Zuerst `/apptrellis:setup` ausführen.")
            else:
                hints.append("`apptrellis.yaml` fehlt (noch kein Setup).")
        else:
            try:
                cfg = project_config.to_dict(project_config.read_config(root))
            except (OSError, project_config.FormatError) as exc:
                stops.append(f"`apptrellis.yaml` nicht lesbar: {exc}")

    body: list[str] = []
    read_now = _paths(entry.get("read"))
    lookup = _paths(entry.get("lookup"))
    if cfg is not None:
        synced = cfg.get("synced") or {}
        body.append(
            f"KONFIGURATION: Klasse {cfg.get('class')}, Schutzbedarf {cfg.get('protection')}; "
            f"vermerkt: AppTrellis {synced.get('apptrellis') or '-'}, Regelwerk {synced.get('rulebook') or '-'}"
        )
        if command == "setup" and cfg.get("class"):
            hints.append("Setup lief bereits: nichts überschreiben, auf `/apptrellis:configure` und `/apptrellis:status` verweisen.")
        try:
            elements = _load(ELEMENTS)
        except (OSError, ValueError):
            elements = {}
            hints.append("`rules/process-elements.yaml` nicht lesbar; Varianten ohne Inhalt.")
        lines = _element_lines(cfg, entry.get("elements"), elements)
        if lines:
            body.append("PROZESSELEMENTE (Variante: Inhalt):")
            body += lines
            floors = _floor_lines(cfg, elements)
            if floors:
                body.append(f"UNTERGRENZEN (Schutzbedarf {cfg.get('protection')}):")
                body += floors
    if mode != "none" and root is not None:
        body += _state(root, hints)
        if read_register(root / WAYS):
            read_now.append(WAYS)
        else:
            body.append("ERKENNTNISSE ZUR ARBEITSWEISE: keine")
        lookup += [f"{PROJECT_DIR}/{n}" for n in ("open-questions.md", "decisions.md", "rule-decisions.md",
                                                    "gaps-and-exceptions.md", "project-profile.md")
                   if (root / PROJECT_DIR / n).is_file()]

    out += [f"STOP: {s}" for s in stops]
    out += [f"HINWEIS: {h}" for h in hints]
    if not stops:
        out += body
        out.append("LESEN (jetzt, vollständig):")
        out += [f"  {p}" for p in read_now]
        for key, title in (("delegate", "VOR DEM ERSTEN AUFTRAG AN EINEN FACHEXPERTEN LESEN:"),
                           ("review", "VOR EINEM PRÜFAUFTRAG UND BEI EINEM PRÜFBERICHT LESEN:")):
            if entry.get(key):
                out.append(title)
                out += [f"  {p}" for p in _paths(entry.get(key))]
        if lookup:
            out.append("NACHSCHLAGEN (nur bei Bedarf):")
            out += [f"  {p}" for p in lookup]
    print("\n".join(out))
    return 0


def elements(root_arg: str | None) -> int:
    try:
        table = _load(ELEMENTS)
    except (OSError, ValueError) as exc:
        print(f"`rules/process-elements.yaml` nicht lesbar: {exc}", file=sys.stderr)
        return 2
    out = ["KLASSEN (Standard je Prozesselement ist die gleichnamige Variante):"]
    for key, spec in (table.get("classes") or {}).items():
        out.append(f"  {key} {spec.get('name')}: {spec.get('meaning')}; Schutzbedarf-Standard {spec.get('protection-default')}")
    out.append("SCHUTZBEDARF (Merkmal der Daten; Untergrenzen):")
    for key, spec in (table.get("protection") or {}).items():
        floors = [f"{k} mindestens {v}" for k, v in (spec.get("floors") or {}).items()] + list(spec.get("extra") or [])
        out.append(f"  {key}: {spec.get('characteristic')}; {', '.join(floors) if floors else 'keine Untergrenze'}")
    root = Path(root_arg).resolve() if root_arg else find_project_root(Path.cwd())
    if root is not None and (root / project_config.FILE_NAME).is_file():
        try:
            cfg = project_config.to_dict(project_config.read_config(root))
        except (OSError, project_config.FormatError) as exc:
            print(f"`apptrellis.yaml` nicht lesbar: {exc}", file=sys.stderr)
            return 2
        out.append(f"KONFIGURATION: Klasse {cfg.get('class')}, Schutzbedarf {cfg.get('protection')}")
        out.append("PROZESSELEMENTE (Variante: Inhalt):")
        out += _element_lines(cfg, "all", table)
    else:
        out.append("PROZESSELEMENTE (Inhalt je Variante H | T | E):")
        for key, spec in (table.get("elements") or {}).items():
            v = spec.get("variants") or {}
            out.append(f"  {key}: {v.get('H')} | {v.get('T')} | {v.get('E')}")
    print("\n".join(out))
    return 0


def _state(root: Path, hints: list[str] | None = None) -> list[str]:
    out: list[str] = []
    try:
        states = approval.all_states(root)
    except approval.ApprovalsError as exc:
        states = []
        out.append(f"FREIGABESTAND: nicht lesbar ({exc}); Tore gelten als nicht freigegeben")
    if states:
        out.append("FREIGABESTAND (je Phasenschritt):")
        for st in states:
            lines = approval.state_lines(st, limit=3)
            out.append("  " + lines[0])
            out += ["  " + line for line in lines[1:]]
            if st.state == "legacy":
                out += [f"    {p}  {s}" for p, s in list(st.legacy.items())[:3]]
                if len(st.legacy) > 3:
                    out.append(f"    ... und {len(st.legacy) - 3} weitere")
        if hints is not None and any(st.state == "legacy" for st in states):
            hints.append("Kopfstatus aus früheren Fassungen (Stand legacy); /apptrellis:sync übernimmt sie in den Freigabestand.")
        if hints is not None and approval.unassigned_mockups(root):
            hints.append(approval.UNASSIGNED_TEXT)

    base = root / PROJECT_DIR
    questions = [r for r in read_register(base / "open-questions.md") if _col(r, "Status") in ("open", "deferred")]
    n_def = sum(1 for r in questions if _col(r, "Status") == "deferred")
    out.append(f"OFFENE FRAGEN: {len(questions) - n_def} open, {n_def} deferred")
    out += [f"  {r['ID']} {_col(r, 'Status')} [{_col(r, 'Dokument') or '-'}] {_short(_col(r, 'Frage'))}" for r in questions]

    gaps = [r for r in read_register(base / "gaps-and-exceptions.md") if _col(r, "Status") != "behoben"]
    out.append(f"LÜCKEN UND AUSNAHMEN (nicht behoben): {len(gaps)}")
    out += [f"  {r['ID']} [{_col(r, 'Betroffene') or '-'}; bis {_col(r, 'Bis wann') or '-'}] {_short(_col(r, 'Was'))}"
            for r in gaps]

    rules = read_register(base / "rule-decisions.md")
    if rules:
        out.append(f"REGELENTSCHEIDUNGEN: {len(rules)}")
        out += [f"  {r['ID']} {_col(r, 'Fall')}: {_short(_col(r, 'Geltende Regel'))}" for r in rules]

    decisions = read_register(base / "decisions.md")
    if decisions:
        out.append(f"ENTSCHEIDUNGEN: {len(decisions)} (letzte {decisions[-1]['ID']}; Einzelheiten in decisions.md)")

    changes = [r for r in read_register(base / "changes.md") if _col(r, "Stand") in ("erfasst", "in Arbeit", "freigegeben")]
    if changes:
        out.append(f"CHANGES (nicht abgeschlossen): {len(changes)}")
        out += [f"  {r['ID']} {_col(r, 'Stand')} ({_col(r, 'Art')}): {_short(_col(r, 'Beschreibung'))}" for r in changes]
    return out


# ---------------------------------------------------------------------------
# tech
# ---------------------------------------------------------------------------

_HEADING = re.compile(r"^## (\d+)\. ")


def _skill_dirs(root: Path | None) -> list[Path]:
    dirs = []
    if root is not None:
        dirs.append(root / ".claude" / "skills")
    dirs.append(PLUGIN / "skills")
    return dirs


def _is_knowledge_skill(path: Path) -> bool:
    try:
        head = path.read_text(encoding="utf-8", errors="replace")[:4000]
    except OSError:
        return False
    return re.search(r"^## 1\. ", head, re.M) is not None or "\n## Inhalt" in head


def tech(name: str | None, numbers: list[str], list_only: bool, root_arg: str | None) -> int:
    root = Path(root_arg).resolve() if root_arg else (find_project_root(Path.cwd()) or Path.cwd())
    if list_only:
        seen: set[str] = set()
        for d in _skill_dirs(root):
            for skill in sorted(d.glob("tech-*/SKILL.md")) if d.is_dir() else []:
                key = skill.parent.name
                if key in seen or not _is_knowledge_skill(skill):
                    continue
                seen.add(key)
                status, version, _ = document_status.status_of_text(document_status.read_text(skill))
                print(f"{key}  {status}  {version or '-'}  {skill.as_posix()}")
        return 0
    if not name:
        print("Aufruf: brief.py tech <name> [<Nr> ...] | --list", file=sys.stderr)
        return 2
    folder = name if name.startswith("tech-") else f"tech-{name}"
    path = next((d / folder / "SKILL.md" for d in _skill_dirs(root) if (d / folder / "SKILL.md").is_file()), None)
    if path is None:
        print(f"Technologie-Skill {folder} nicht gefunden. `/apptrellis:tech-add` vorschlagen.", file=sys.stderr)
        return 3
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    sections: dict[str, list[str]] = {}
    current = None
    for line in lines:
        m = _HEADING.match(line)
        if m:
            current = m.group(1)
            sections[current] = []
        elif line.startswith("## "):
            current = None
        if current is not None:
            sections[current].append(line)
    wanted = numbers or sorted(sections, key=int)
    missing = [n for n in wanted if n not in sections]
    if missing:
        print(f"Punkt(e) {', '.join(missing)} fehlen in {path.as_posix()}.", file=sys.stderr)
        return 3
    status, version, _ = document_status.status_of_text(document_status.read_text(path))
    print(f"{folder} (Status {status}, Version {version or '-'}): {path.as_posix()}")
    for n in wanted:
        print()
        print("\n".join(sections[n]).rstrip())
    return 0


# ---------------------------------------------------------------------------
# doctor: lokale Programme und Pakete
# ---------------------------------------------------------------------------

def _install_hint(key: str) -> str:
    system = platform.system()
    table = {
        "git": {"Windows": "winget install Git.Git (Git for Windows mit Git Bash)", "Darwin": "brew install git",
                "Linux": "Paketverwaltung: git"},
        "bash": {"Windows": "Git for Windows installieren (enthält Git Bash)"},
        "gh": {"Windows": "winget install GitHub.cli", "Darwin": "brew install gh", "Linux": "Paketverwaltung: gh"},
        "docker": {"Windows": "Docker Desktop (Lizenz prüfen) oder Alternative laut Technologie-Skill",
                   "Darwin": "Docker Desktop (Lizenz prüfen)", "Linux": "Paketverwaltung: docker"},
        "tesseract": {"Windows": "winget install UB-Mannheim.TesseractOCR", "Darwin": "brew install tesseract tesseract-lang",
                      "Linux": "Paketverwaltung: tesseract-ocr, tesseract-ocr-deu"},
    }
    return table.get(key, {}).get(system, "Paketverwaltung des Betriebssystems")


def _probe(args: list[str]) -> str | None:
    """Erste Ausgabezeile eines Programms oder ``None``, wenn es nicht startet."""
    if shutil.which(args[0]) is None:
        return None
    try:
        done = subprocess.run(args, capture_output=True, text=True, timeout=20, errors="replace")
    except (OSError, subprocess.SubprocessError):
        return None
    text = (done.stdout or done.stderr or "").strip()
    return text.splitlines()[0] if text else ""


def doctor() -> int:
    """Lokale Programme und Zusatzpakete: vorhanden oder fehlend mit Installationsweg."""
    rows: list[tuple[str, str, str]] = []  # Zustand, Name, Text
    ver = sys.version_info
    rows.append(("OK" if ver[:2] >= (3, 10) else "FEHLT", "Python ab 3.10",
                 f"{ver[0]}.{ver[1]}.{ver[2]}" if ver[:2] >= (3, 10) else "zu alt; Windows: winget install Python.Python.3.12"))
    needs = [
        ("git", ["git", "--version"], "Pflicht"),
        ("gh", ["gh", "--version"], "für Pull Requests aus Befehlen"),
        ("docker", ["docker", "--version"], "nur je nach Technologie"),
        ("tesseract", ["tesseract", "--version"], "nur für die Anonymisierung von Bildern"),
    ]
    for key, cmd, purpose in needs:
        line = _probe(cmd)
        if line is None:
            rows.append(("FEHLT", key, f"{purpose}; {_install_hint(key)}"))
        else:
            rows.append(("OK", key, _short(line, 60)))
    if platform.system() == "Windows":
        # ``bash`` im Suchpfad kann die WSL sein; maßgeblich ist die Git Bash neben Git for Windows.
        git_exe = shutil.which("git")
        bases = list(Path(git_exe).resolve().parents)[:3] if git_exe else []
        found = next((b / sub for b in bases for sub in ("bin/bash.exe", "usr/bin/bash.exe") if (b / sub).is_file()), None)
        rows.insert(2, ("OK", "Git Bash", str(found)) if found else
                    ("FEHLT", "Git Bash", "Pflicht: die Hooks starten in Git Bash; " + _install_hint("bash")))
    if _probe(["tesseract", "--version"]) is not None:
        langs = subprocess.run(["tesseract", "--list-langs"], capture_output=True, text=True, errors="replace")
        have = set((langs.stdout or "").split())
        gone = [lang for lang in ("deu", "eng") if lang not in have]
        if gone:
            rows.append(("FEHLT", "tesseract-Sprachdaten " + ", ".join(gone),
                         "<sprache>.traineddata aus tesseract-ocr/tessdata in den Ordner tessdata"))
    packages = [("yaml", "pyyaml", "für check_config.py"), ("openpyxl", "openpyxl", "nur für die Anonymisierung von Excel"),
                ("PIL", "pillow", "nur für die Anonymisierung von Bildern"),
                ("pytesseract", "pytesseract", "nur für die Anonymisierung von Bildern")]
    for module, pip_name, purpose in packages:
        if importlib.util.find_spec(module) is None:
            rows.append(("FEHLT", f"Python-Paket {pip_name}", f"{purpose}; python -m pip install {pip_name}"))
        else:
            rows.append(("OK", f"Python-Paket {pip_name}", ""))
    print(f"LOKALE PROGRAMME ({platform.system()}):")
    for state, name, text in rows:
        print(f"  {state:<5} {name}" + (f" | {text}" if text else ""))
    print("Installiert wird nur nach Rückfrage (Mindestregel 8).")
    return 0


# ---------------------------------------------------------------------------
# update
# ---------------------------------------------------------------------------

SEMVER = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")


def _semver(text: str) -> tuple[int, int, int] | None:
    match = SEMVER.match(text.strip())
    return tuple(int(x) for x in match.groups()) if match else None  # type: ignore[return-value]


def _read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return None


def _source_url(source: dict) -> str | None:
    """Git-Adresse der Quelle eines Marketplaces (git, github, Ordner)."""
    if not isinstance(source, dict):
        return None
    if source.get("url"):
        return str(source["url"])
    if source.get("repo"):
        return f"https://github.com/{source['repo']}.git"
    if source.get("path"):
        return str(source["path"])
    return None


def remote_release(url: str) -> tuple[str | None, str]:
    """Neuester Release-Tag v<x.y.z> der Quelle (``git ls-remote``, nur lesend) und ggf. Fehlertext."""
    if shutil.which("git") is None:
        return None, "Git nicht gefunden"
    try:
        done = subprocess.run(["git", "ls-remote", "--tags", "--refs", url, "v*"], capture_output=True, text=True,
                              timeout=30, errors="replace")
    except (OSError, subprocess.SubprocessError) as exc:
        return None, f"git ls-remote fehlgeschlagen: {exc}"
    if done.returncode != 0:
        return None, _short((done.stderr or "").strip() or f"git ls-remote Exitcode {done.returncode}", 120)
    tags = [line.rsplit("refs/tags/", 1)[-1] for line in done.stdout.splitlines() if "refs/tags/" in line]
    versions = sorted((v, t) for t in tags if (v := _semver(t)))
    if not versions:
        return None, "kein Release-Tag v<x.y.z> in der Quelle"
    return versions[-1][1].lstrip("v"), ""


def update(root_arg: str | None, plugin_root: Path = PLUGIN) -> int:
    """Installierte gegen verfügbare Fassung; nennt die Befehle zur Aktualisierung."""
    installed = json.loads((plugin_root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")).get("version", "?")
    # Installiert aus einem Marketplace: <plugins>/cache/<marketplace>/<plugin>/<version>
    parts = plugin_root.resolve().parts
    if len(parts) < 4 or parts[-4].lower() != "cache":
        print(f"PLUGIN installiert: {installed} (nicht aus einem Marketplace geladen, z.B. --plugin-dir)")
        print("STAND unbekannt: kein Marketplace, nichts zu aktualisieren")
        return 0
    plugins_dir = plugin_root.resolve().parents[3]
    marketplace, plugin = parts[-3], parts[-2]
    key = f"{plugin}@{marketplace}"
    entry = (_read_json(plugins_dir / "known_marketplaces.json") or {}).get(marketplace) or {}
    url = _source_url(entry.get("source") or {})
    project = find_project_root(Path(root_arg) if root_arg else Path.cwd())
    scope = None
    installs = (_read_json(plugins_dir / "installed_plugins.json") or {}).get("plugins", {}).get(key, [])
    installs = [i for i in installs if isinstance(i, dict)] if isinstance(installs, list) else []
    here = Path(project).resolve() if project else None
    # Vorrang: Eintrag dieses Projekts, sonst Eintrag dieses Installationsordners, sonst Benutzer
    for test in (lambda i: here is not None and i.get("projectPath") and Path(i["projectPath"]).resolve() == here,
                 lambda i: i.get("installPath") and Path(i["installPath"]).resolve() == plugin_root.resolve(),
                 lambda i: i.get("scope") == "user"):
        found = next((i for i in installs if test(i)), None)
        if found:
            scope = found.get("scope")
            break
    scope = scope or "user"
    print(f"PLUGIN {key} installiert: {installed} (Geltungsbereich {scope})")
    available, error = remote_release(url) if url else (None, "Quelle des Marketplaces nicht gefunden")
    if available is None:
        print(f"PLUGIN verfügbar: nicht ermittelbar ({error})")
        print("STAND unbekannt")
    else:
        print(f"PLUGIN verfügbar: {available} (Release-Tag v{available}, {url})")
        newer = (_semver(available) or (0, 0, 0)) > (_semver(installed) or (0, 0, 0))
        print("STAND neuer" if newer else "STAND aktuell")
        if newer:
            print(f"BEFEHL claude plugin marketplace update {marketplace}")
            print(f"BEFEHL claude plugin update {key} --scope {scope}")
            print("DANACH /reload-plugins oder neue Sitzung (Eingabe durch den Projektleiter), dann den Befehl erneut aufrufen")
    print(f"AUTOUPDATE {'an' if entry.get('autoUpdate') else 'aus'}" +
          ("" if entry.get("autoUpdate") else " (einschalten: /plugin, Reiter Marketplaces)"))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="brief.py", description="Startwerkzeug der Befehle")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("start")
    p.add_argument("command")
    p.add_argument("--root")
    p = sub.add_parser("elements")
    p.add_argument("--root")
    sub.add_parser("doctor")
    p = sub.add_parser("update")
    p.add_argument("--root")
    p = sub.add_parser("tech")
    p.add_argument("name", nargs="?")
    p.add_argument("numbers", nargs="*")
    p.add_argument("--list", action="store_true", dest="list_only")
    p.add_argument("--root")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0
    try:
        if args.cmd == "start":
            return start(args.command, args.root)
        if args.cmd == "elements":
            return elements(args.root)
        if args.cmd == "doctor":
            return doctor()
        if args.cmd == "update":
            return update(args.root)
        return tech(args.name, args.numbers, args.list_only, args.root)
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
