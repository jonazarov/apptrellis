#!/usr/bin/env python3
# spec: PKG-03
"""Abgleich Spezifikation <-> Plugin (PKG-03).

Prueft, dass jede Datei in ``plugin/`` auf ihre Spezifikation verweist und
jede Spezifikation ihre Datei(en) im Plugin hat, und prueft die
Versionsstaende (Manifest, Marketplace, Changelog). Das Skript aendert keine
Dateien. Nur Standardbibliothek, Python ab 3.10.

Aufruf::

    python scripts/check_spec.py [--root <Repo>] [--base <Git-Verweis>]
                                 [--format text|json] [--strict]

Ohne ``--base`` wird die Versionserhoehung gegen den neuesten erreichbaren
Release-Tag (``v<x.y.z>``) geprueft; gibt es im Git-Repo keinen, meldet das
Skript die Warnung ``NO_RELEASE_TAG``. ``--no-base`` schaltet die Pruefung ab.

Exitcodes: 0 keine Befunde, 1 Befunde, 2 Aufruf- oder Lesefehler.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Sequence

# --------------------------------------------------------------------------
# Konstanten
# --------------------------------------------------------------------------

#: Ordner unter spec/components/ und die dort zulaessige ID-Art.
FOLDER_TO_KIND: dict[str, str] = {
    "rules": "RUL",
    "commands": "CMD",
    "agents": "AGT",
    "templates": "TPL",
    "hooks": "HOK",
    "tools": "TOL",
    "packaging": "PKG",
    "skills": "SKL",
}

SPEC_FILE_RE = re.compile(r"^(?P<id>(?P<kind>RUL|CMD|AGT|TPL|HOK|TOL|PKG|SKL)-\d{2,})-.+\.md$")
ID_RE = re.compile(r"^[A-Z]{3}-\d{2,}$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
MD_BACKREF_RE = re.compile(r"^<!--\s*spec:\s*(?P<id>[A-Z]{3}-\d{2,})\s*-->")
HASH_BACKREF_RE = re.compile(r"^\s*#\s*spec:\s*(?P<id>[A-Z]{3}-\d{2,})\b")
CHANGELOG_VERSION_RE = re.compile(r"^\[?(?P<v>\d+\.\d+\.\d+)\]?(?:\s|$)")

#: Dateiendungen, die ``# spec:`` in den ersten zehn Zeilen tragen.
HASH_COMMENT_SUFFIXES = {".py", ".yaml", ".yml", ".sh"}

CHANGELOG_SUBSECTIONS = ("Änderungen", "Nachholen in bestehenden Projekten")

#: Ausnahmen unter plugin/ (kein Befund). Muster relativ zu plugin/.
EXCLUDE_PATTERNS = ("learnings/inbox/**", "evals/**", "**/__pycache__/**")
EXCLUDE_BASENAMES = (".DS_Store",)
EXCLUDE_SUFFIXES = (".pyc",)

WARNING_CODES = {"EVAL_MISSING", "EVAL_UNDEFINED", "NO_RELEASE_TAG"}
#: Muster der Release-Tags (PKG-04); der neueste erreichbare dient ohne --base als Vergleichsstand.
RELEASE_TAG_GLOB = "v[0-9]*"
#: Arten, die einen Unit-Test brauchen; alle anderen dürfen in der Spalte „Test bzw. Fall“ leer bleiben.
TEST_REQUIRED = ("HOK", "TOL", "PKG")

MANIFEST_REL = "plugin/.claude-plugin/plugin.json"
MARKETPLACE_REL = ".claude-plugin/marketplace.json"
CHANGELOG_REL = "plugin/CHANGELOG.md"
HOOKS_REL = "plugin/hooks/hooks.json"


class CheckError(Exception):
    """Aufruf- oder Lesefehler (Exitcode 2)."""


# --------------------------------------------------------------------------
# Datenstrukturen
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class Finding:
    """Ein Befund oder eine Warnung."""

    code: str
    file: str
    message: str

    def as_dict(self) -> dict[str, str]:
        return {"code": self.code, "file": self.file, "message": self.message}


@dataclass
class Spec:
    """Eine Bestandteil-Spezifikation."""

    id: str
    path: str  # relativ zum Repo, mit "/"


@dataclass
class Mapping:
    """Zuordnung einer ID aus spec/traceability.md (alle Zeilen der ID)."""

    id: str
    plugin_patterns: list[str] = field(default_factory=list)  # relativ zu plugin/
    root_patterns: list[str] = field(default_factory=list)  # relativ zum Repo (Muster mit "../")
    eval_patterns: list[str] = field(default_factory=list)  # relativ zu plugin/ (evals/...)
    eval_root_patterns: list[str] = field(default_factory=list)  # relativ zum Repo (Muster mit "../", z.B. Tests)


@dataclass
class Report:
    findings: list[Finding] = field(default_factory=list)
    warnings: list[Finding] = field(default_factory=list)
    specs_checked: int = 0
    plugin_files: int = 0

    def add(self, code: str, file: str, message: str) -> None:
        item = Finding(code, file, message)
        target = self.warnings if code in WARNING_CODES else self.findings
        if item not in target:
            target.append(item)


# --------------------------------------------------------------------------
# Hilfen: Lesen, Muster
# --------------------------------------------------------------------------


def read_text(path: Path) -> str:
    """Liest eine Textdatei als UTF-8 (BOM und CRLF/LF toleriert)."""
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise CheckError(f"Datei nicht lesbar: {path} ({exc})") from exc
    return data.decode("utf-8-sig", errors="replace")


def read_lines(path: Path) -> list[str]:
    return read_text(path).splitlines()


def split_top_level(text: str, sep: str = ",") -> list[str]:
    """Teilt ``text`` an ``sep`` ausserhalb von ``{}`` und ``()``."""
    parts: list[str] = []
    depth = 0
    current: list[str] = []
    for ch in text:
        if ch in "{(":
            depth += 1
        elif ch in "})":
            depth = max(0, depth - 1)
        if ch == sep and depth == 0:
            parts.append("".join(current))
            current = []
        else:
            current.append(ch)
    parts.append("".join(current))
    return [p.strip() for p in parts if p.strip()]


def expand_braces(pattern: str) -> list[str]:
    """Expandiert ``{a,b}`` (auch verschachtelt) zu mehreren Mustern."""
    start = pattern.find("{")
    if start < 0:
        return [pattern]
    depth = 0
    for i in range(start, len(pattern)):
        if pattern[i] == "{":
            depth += 1
        elif pattern[i] == "}":
            depth -= 1
            if depth == 0:
                end = i
                break
    else:
        return [pattern]
    head, body, tail = pattern[:start], pattern[start + 1 : end], pattern[end + 1 :]
    result: list[str] = []
    for alt in split_top_level(body):
        result.extend(expand_braces(head + alt + tail))
    return result


def glob_to_regex(pattern: str) -> re.Pattern[str]:
    """Uebersetzt ein Muster mit ``*``, ``**`` und ``?`` in einen regulaeren Ausdruck."""
    i = 0
    out: list[str] = []
    while i < len(pattern):
        ch = pattern[i]
        if ch == "*":
            if pattern.startswith("**", i):
                if pattern.startswith("**/", i):
                    out.append("(?:.*/)?")
                    i += 3
                else:
                    out.append(".*")
                    i += 2
                continue
            out.append("[^/]*")
        elif ch == "?":
            out.append("[^/]")
        else:
            out.append(re.escape(ch))
        i += 1
    return re.compile("^" + "".join(out) + "$")


def clean_pattern(raw: str) -> str:
    """Entfernt Anmerkungen in Klammern am Ende, Backslashes und fuehrendes ``./``."""
    text = re.sub(r"\s*\([^)]*\)\s*$", "", raw.strip())
    text = text.replace("\\", "/").strip()
    while text.startswith("./"):
        text = text[2:]
    return text


def extract_patterns(cell: str) -> list[str]:
    """Liest die Muster einer Tabellenzelle (Backtick-Spannen, Komma getrennt)."""
    spans = re.findall(r"`([^`]*)`", cell)
    raw_parts: list[str] = []
    if spans:
        for span in spans:
            raw_parts.extend(split_top_level(span))
    else:
        stripped = cell.strip()
        if stripped and stripped not in {"-", "–", "—"}:
            raw_parts.extend(split_top_level(stripped))
    patterns = [clean_pattern(p) for p in raw_parts]
    return [p for p in patterns if p]


def is_excluded(rel: str) -> bool:
    """Ausnahmen unter plugin/ (``rel`` relativ zu plugin/, mit ``/``)."""
    base = rel.rsplit("/", 1)[-1]
    if base in EXCLUDE_BASENAMES or base.endswith(EXCLUDE_SUFFIXES):
        return True
    return any(glob_to_regex(p).match(rel) for p in EXCLUDE_PATTERNS)


def list_files(directory: Path, skip_dirs: Iterable[str] = ()) -> list[str]:
    """Alle Dateien unter ``directory`` rekursiv, relativ und mit ``/``, sortiert."""
    skip = set(skip_dirs)
    result: list[str] = []
    if not directory.is_dir():
        return result
    for current, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in skip]
        base = Path(current)
        for name in files:
            result.append((base / name).relative_to(directory).as_posix())
    return sorted(result)


def parse_front_matter(lines: Sequence[str]) -> tuple[dict[str, str] | None, int]:
    """Liest einen Kopf zwischen ``---``-Zeilen; liefert (Felder, Index nach dem Kopf)."""
    if not lines or lines[0].strip() != "---":
        return None, 0
    fields: dict[str, str] = {}
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            return fields, idx + 1
        key, sep, value = lines[idx].partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return None, 0  # Kopf nicht geschlossen


# --------------------------------------------------------------------------
# Schritt 1: Spezifikationen
# --------------------------------------------------------------------------


def load_specs(root: Path, report: Report) -> dict[str, Spec]:
    components = root / "spec" / "components"
    if not components.is_dir():
        raise CheckError(f"Ordner fehlt: {components}")
    specs: dict[str, Spec] = {}
    for folder in sorted(p for p in components.iterdir() if p.is_dir()):
        for path in sorted(folder.glob("*.md")):
            match = SPEC_FILE_RE.match(path.name)
            if not match:
                continue
            rel = path.relative_to(root).as_posix()
            spec_id, kind = match.group("id"), match.group("kind")
            expected_kind = FOLDER_TO_KIND.get(folder.name)
            if expected_kind != kind:
                report.add(
                    "SPEC_FORMAT",
                    rel,
                    f"Dateiname {path.name} gehört nicht in den Ordner {folder.name}/ "
                    f"(erwartet: ID {expected_kind or 'unbekannter Ordner'}-nn).",
                )
            fields, _ = parse_front_matter(read_lines(path))
            if fields is None:
                report.add("SPEC_FORMAT", rel, "Kopf (---) fehlt oder ist nicht geschlossen.")
            else:
                missing = [k for k in ("status", "version", "date") if not fields.get(k)]
                if missing:
                    report.add("SPEC_FORMAT", rel, "Kopf ohne " + ", ".join(missing) + ".")
            if spec_id in specs:
                report.add(
                    "SPEC_FORMAT",
                    rel,
                    f"Doppelte ID {spec_id} (auch in {specs[spec_id].path}).",
                )
                continue
            specs[spec_id] = Spec(spec_id, rel)
    return specs


# --------------------------------------------------------------------------
# Schritt 2: Zuordnung
# --------------------------------------------------------------------------


def load_traceability(root: Path) -> dict[str, Mapping]:
    path = root / "spec" / "traceability.md"
    if not path.is_file():
        raise CheckError(f"Datei fehlt: {path}")
    mappings: dict[str, Mapping] = {}
    for line in read_lines(path):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) < 4 or not ID_RE.match(cells[-3]):
            continue
        spec_id = cells[-3]
        mapping = mappings.setdefault(spec_id, Mapping(spec_id))
        for pattern in extract_patterns(cells[-2]):
            if pattern.startswith("../"):
                mapping.root_patterns.extend(expand_braces(pattern[3:]))
            else:
                mapping.plugin_patterns.extend(expand_braces(pattern))
        for pattern in extract_patterns(cells[-1]):
            if pattern.startswith("../"):
                mapping.eval_root_patterns.extend(expand_braces(pattern[3:]))
                continue
            if not pattern.startswith("evals/"):
                pattern = "evals/" + pattern
            mapping.eval_patterns.extend(expand_braces(pattern))
    return mappings


def matches_any(patterns: Iterable[str], rel: str) -> bool:
    return any(glob_to_regex(p).match(rel) for p in patterns)


def count_matches(patterns: Iterable[str], files: Iterable[str]) -> int:
    regexes = [glob_to_regex(p) for p in patterns]
    return sum(1 for f in files if any(r.match(f) for r in regexes))


# --------------------------------------------------------------------------
# Schritt 3 bis 5
# --------------------------------------------------------------------------


def collect_commands(node: object) -> list[str]:
    """Sammelt alle Zeichenketten unter Schluesseln ``command`` in einer JSON-Struktur."""
    found: list[str] = []
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "command" and isinstance(value, str):
                found.append(value)
            else:
                found.extend(collect_commands(value))
    elif isinstance(node, list):
        for item in node:
            found.extend(collect_commands(item))
    return found


def check_hooks(root: Path, mappings: dict[str, Mapping], specs: dict[str, Spec], report: Report) -> None:
    """HOOK_NOT_WIRED: hooks.json ruft das zugeordnete Skript unter tools/ auf."""
    commands: list[str] | None = None
    problem = ""
    hooks_path = root / HOOKS_REL
    if not hooks_path.is_file():
        problem = "plugin/hooks/hooks.json fehlt"
    else:
        try:
            commands = collect_commands(json.loads(read_text(hooks_path)))
        except json.JSONDecodeError as exc:
            problem = f"plugin/hooks/hooks.json ist kein gültiges JSON ({exc.msg})"
    for spec_id in sorted(specs):
        if not spec_id.startswith("HOK-") or spec_id not in mappings:
            continue
        scripts = [
            p.rsplit("/", 1)[-1]
            for p in mappings[spec_id].plugin_patterns
            if p.startswith("tools/") and not any(c in p for c in "*?")
        ]
        for script in scripts:
            stem = script[:-3] if script.endswith(".py") else script
            wired = commands is not None and any(
                re.search(rf"(?<![\w-]){re.escape(stem)}(?:\.py)?(?![\w-])", cmd) for cmd in commands
            )
            if not wired:
                detail = problem or f"kein Eintrag, dessen Befehl tools/{script} aufruft"
                report.add("HOOK_NOT_WIRED", HOOKS_REL, f"{spec_id}: {detail}.")


def check_spec_to_plugin(
    root: Path,
    specs: dict[str, Spec],
    mappings: dict[str, Mapping],
    plugin_files: list[str],
    report: Report,
) -> None:
    evals = list_files(root / "plugin" / "evals")
    evals_rel = [f"evals/{f}" for f in evals]
    root_files: list[str] | None = None
    for spec_id in sorted(specs):
        spec = specs[spec_id]
        mapping = mappings.get(spec_id)
        if mapping is None:
            report.add("SPEC_UNMAPPED", spec.path, f"{spec_id} kommt in spec/traceability.md nicht vor.")
            continue
        hits = count_matches(mapping.plugin_patterns, plugin_files)
        for pattern in mapping.root_patterns:
            if not any(c in pattern for c in "*?"):
                hits += 1 if (root / pattern).is_file() else 0
            else:
                if root_files is None:
                    root_files = list_files(root, skip_dirs=(".git",))
                hits += count_matches([pattern], root_files)
        if hits == 0:
            shown = ", ".join(mapping.plugin_patterns + ["../" + p for p in mapping.root_patterns]) or "(kein Muster)"
            report.add("TARGET_MISSING", spec.path, f"{spec_id}: fehlt im Plugin (Muster: {shown}).")
        if not mapping.eval_patterns and not mapping.eval_root_patterns:
            # Verhalten von Befehlen, Fachexperten, Regeln, Vorlagen und Skills wird in der Nutzung erprobt (DEC-002).
            if spec_id.split("-")[0] in TEST_REQUIRED:
                report.add("EVAL_UNDEFINED", spec.path, f"{spec_id}: kein Test in spec/traceability.md.")
        else:
            eval_hits = count_matches(mapping.eval_patterns, evals_rel)
            if mapping.eval_root_patterns:
                if root_files is None:
                    root_files = list_files(root, skip_dirs=(".git",))
                eval_hits += count_matches(mapping.eval_root_patterns, root_files)
            if eval_hits == 0:
                shown = ", ".join(mapping.eval_patterns + ["../" + p for p in mapping.eval_root_patterns])
                report.add(
                    "EVAL_MISSING",
                    spec.path,
                    f"{spec_id}: keine Datei in plugin/evals/ bzw. im Repo zu {shown}.",
                )
    check_hooks(root, mappings, specs, report)


def find_backref(root: Path, rel: str) -> tuple[bool, str | None]:
    """Liefert (Format kennt Rückverweis, gefundene ID oder None)."""
    path = root / "plugin" / rel
    suffix = path.suffix.lower()
    if suffix == ".md":
        lines = read_lines(path)
        _, start = parse_front_matter(lines)
        for line in lines[start:]:
            if line.strip():
                match = MD_BACKREF_RE.match(line.strip())
                return True, match.group("id") if match else None
        return True, None
    if suffix in HASH_COMMENT_SUFFIXES:
        for line in read_lines(path)[:10]:
            match = HASH_BACKREF_RE.match(line)
            if match:
                return True, match.group("id")
        return True, None
    return False, None


def check_plugin_to_spec(
    root: Path,
    specs: dict[str, Spec],
    mappings: dict[str, Mapping],
    plugin_files: list[str],
    report: Report,
) -> None:
    compiled = {
        spec_id: [glob_to_regex(p) for p in m.plugin_patterns] for spec_id, m in mappings.items()
    }
    for rel in plugin_files:
        shown = f"plugin/{rel}"
        ids = sorted(i for i, regexes in compiled.items() if any(r.match(rel) for r in regexes))
        if not ids:
            report.add("PLUGIN_ORPHAN", shown, "Datei trifft kein Muster in spec/traceability.md.")
            continue
        has_backref_format, found = find_backref(root, rel)
        # JSON-Dateien (plugin.json, hooks.json) werden von mehreren IDs gemeinsam genannt,
        # sofern alle zur selben Art gehoeren (PKG-01/PKG-04, alle HOK-nn); das ist gewollt.
        shared_json = rel.lower().endswith(".json") and len({i[:3] for i in ids}) == 1
        if len(ids) > 1 and not shared_json:
            report.add("PLUGIN_AMBIGUOUS", shown, "Datei trifft Muster mehrerer IDs: " + ", ".join(ids) + ".")
            continue
        if rel.startswith("templates/") or not has_backref_format or len(ids) > 1:
            continue
        expected = ids[0]
        if found is None:
            form = "<!-- spec: ID --> am Anfang des Textkörpers" if rel.lower().endswith(".md") else "# spec: ID in den ersten zehn Zeilen"
            report.add("BACKREF_MISSING", shown, f"Rückverweis fehlt (erwartet: {form}, ID {expected}).")
        elif found != expected:
            report.add("BACKREF_MISMATCH", shown, f"Rückverweis nennt {found}, die Zuordnung nennt {expected}.")


def check_trace_dangling(
    root: Path, specs: dict[str, Spec], mappings: dict[str, Mapping], plugin_files: list[str], report: Report
) -> None:
    """TRACE_DANGLING: Zuordnung ohne passende Datei und ohne ID."""
    for spec_id in sorted(mappings):
        if spec_id in specs:
            continue
        mapping = mappings[spec_id]
        hit = count_matches(mapping.plugin_patterns, plugin_files) > 0 or any(
            (root / p).exists() for p in mapping.root_patterns
        )
        if not hit:
            shown = ", ".join(mapping.plugin_patterns + ["../" + p for p in mapping.root_patterns])
            report.add(
                "TRACE_DANGLING",
                "spec/traceability.md",
                f"{spec_id}: weder Spezifikation noch Datei zu {shown}.",
            )


# --------------------------------------------------------------------------
# Schritt 6: Versionsstaende
# --------------------------------------------------------------------------


def version_tuple(version: str) -> tuple[int, int, int]:
    major, minor, patch = (int(x) for x in version.split("."))
    return major, minor, patch


def load_json(path: Path) -> tuple[object | None, str]:
    """Liefert (Inhalt, Fehlertext)."""
    try:
        return json.loads(read_text(path)), ""
    except json.JSONDecodeError as exc:
        return None, f"kein gültiges JSON ({exc.msg}, Zeile {exc.lineno})"


def parse_changelog(lines: Sequence[str]) -> list[tuple[str, int, int]]:
    """Versionsabschnitte als (Version, erste Zeile, Zeile nach dem Abschnitt)."""
    headings = [(i, line[3:].strip()) for i, line in enumerate(lines) if line.startswith("## ")]
    sections: list[tuple[str, int, int]] = []
    for pos, (idx, title) in enumerate(headings):
        match = CHANGELOG_VERSION_RE.match(title)
        if match:
            end = headings[pos + 1][0] if pos + 1 < len(headings) else len(lines)
            sections.append((match.group("v"), idx, end))
    return sections


def run_git(root: Path, args: Sequence[str]) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
    except OSError as exc:
        raise CheckError(f"Git nicht aufrufbar: {exc}") from exc


def check_versions(root: Path, base: str | None, report: Report) -> None:
    manifest_path = root / MANIFEST_REL
    changelog_path = root / CHANGELOG_REL
    manifest_version: str | None = None

    if manifest_path.is_file():
        data, error = load_json(manifest_path)
        version = data.get("version") if isinstance(data, dict) else None
        if error:
            report.add("VERSION_MISMATCH", MANIFEST_REL, f"Manifest {error}.")
        elif not isinstance(version, str) or not SEMVER_RE.match(version):
            report.add("VERSION_MISMATCH", MANIFEST_REL, f"version fehlt oder hat nicht die Form x.y.z: {version!r}.")
        else:
            manifest_version = version
            if changelog_path.is_file():
                lines = read_lines(changelog_path)
                sections = parse_changelog(lines)
                if not sections:
                    report.add("VERSION_MISMATCH", CHANGELOG_REL, "kein Versionsabschnitt (## x.y.z – JJJJ-MM-TT).")
                elif sections[0][0] != version:
                    report.add(
                        "VERSION_MISMATCH",
                        MANIFEST_REL,
                        f"version {version} weicht vom obersten Versionsabschnitt im Changelog ab ({sections[0][0]}).",
                    )
            else:
                report.add("VERSION_MISMATCH", CHANGELOG_REL, "plugin/CHANGELOG.md fehlt.")

    if changelog_path.is_file():
        lines = read_lines(changelog_path)
        for version, start, end in parse_changelog(lines):
            subs = {line[4:].strip() for line in lines[start:end] if line.startswith("### ")}
            for required in CHANGELOG_SUBSECTIONS:
                if required not in subs:
                    report.add("CHANGELOG_FORMAT", CHANGELOG_REL, f"Abschnitt {version}: Unterabschnitt „{required}“ fehlt.")

    check_marketplace(root, manifest_version, report)

    if base:
        check_version_raised(root, base, manifest_version, report)


def check_marketplace(root: Path, manifest_version: str | None, report: Report) -> None:
    path = root / MARKETPLACE_REL
    if not path.is_file():
        return
    data, error = load_json(path)
    if error:
        report.add("MARKETPLACE_MISMATCH", MARKETPLACE_REL, f"Katalog {error}.")
        return
    plugins = data.get("plugins") if isinstance(data, dict) else None
    if not isinstance(plugins, list):
        report.add("MARKETPLACE_MISMATCH", MARKETPLACE_REL, "Feld plugins fehlt oder ist keine Liste.")
        return
    for entry in plugins:
        if not isinstance(entry, dict):
            report.add("MARKETPLACE_MISMATCH", MARKETPLACE_REL, "Eintrag in plugins ist kein Objekt.")
            continue
        name = entry.get("name", "?")
        if "version" in entry and entry["version"] != manifest_version:
            report.add(
                "MARKETPLACE_MISMATCH",
                MARKETPLACE_REL,
                f"Eintrag {name}: version {entry['version']!r} weicht vom Manifest ab ({manifest_version!r}).",
            )
        source = entry.get("source")
        if not isinstance(source, str):
            report.add("MARKETPLACE_MISMATCH", MARKETPLACE_REL, f"Eintrag {name}: source fehlt oder ist keine Pfadangabe.")
            continue
        target = (root / source.replace("\\", "/")).resolve()
        if not (target / ".claude-plugin" / "plugin.json").is_file():
            report.add(
                "MARKETPLACE_MISMATCH",
                MARKETPLACE_REL,
                f"Eintrag {name}: source {source} löst nicht auf einen Ordner mit .claude-plugin/plugin.json auf.",
            )


def check_version_raised(root: Path, base: str, current: str | None, report: Report) -> None:
    diff = run_git(root, ["diff", "--name-only", base, "--", "plugin/"])
    if diff.returncode != 0:
        raise CheckError(f"git diff gegen {base!r} fehlgeschlagen: {diff.stderr.strip() or diff.returncode}")
    changed = [line for line in diff.stdout.splitlines() if line.strip()]
    if not changed:
        return
    old = run_git(root, ["show", f"{base}:{MANIFEST_REL}"])
    if old.returncode != 0:
        return  # im Verweis gab es kein Manifest: nichts zu vergleichen
    try:
        old_version = json.loads(old.stdout.lstrip("﻿")).get("version")
    except (json.JSONDecodeError, AttributeError):
        return
    if not isinstance(old_version, str) or not SEMVER_RE.match(old_version):
        return
    if current is None or version_tuple(current) <= version_tuple(old_version):
        report.add(
            "VERSION_NOT_RAISED",
            MANIFEST_REL,
            f"{len(changed)} Datei(en) unter plugin/ seit {base} geändert, version {current} ist nicht größer als {old_version}.",
        )


# --------------------------------------------------------------------------
# Gesamtlauf und Ausgabe
# --------------------------------------------------------------------------


def latest_release_tag(root: Path, report: Report) -> str | None:
    """Neuester erreichbarer Release-Tag; None ausserhalb eines Git-Repos oder ohne Tag (dann Warnung)."""
    try:
        inside = run_git(root, ["rev-parse", "--is-inside-work-tree"])
    except CheckError:
        return None  # Git nicht aufrufbar: Pruefung entfaellt ohne Meldung
    if inside.returncode != 0 or inside.stdout.strip() != "true":
        return None
    tag = run_git(root, ["describe", "--tags", "--abbrev=0", "--match", RELEASE_TAG_GLOB])
    if tag.returncode != 0 or not tag.stdout.strip():
        report.add(
            "NO_RELEASE_TAG",
            MANIFEST_REL,
            "kein Release-Tag v<x.y.z> erreichbar; die Versionserhöhung wird nicht geprüft (PKG-04: Tag nach jeder Veröffentlichung).",
        )
        return None
    return tag.stdout.strip()


def run_check(root: Path, base: str | None = None, auto_base: bool = True) -> Report:
    """Fuehrt alle Pruefungen aus. Wirft CheckError bei Aufruf- oder Lesefehlern."""
    if not root.is_dir():
        raise CheckError(f"Wurzelordner nicht gefunden: {root}")
    report = Report()
    mappings = load_traceability(root)
    specs = load_specs(root, report)
    plugin_all = list_files(root / "plugin")
    plugin_files = [f for f in plugin_all if not is_excluded(f)]
    report.specs_checked = len(specs)
    report.plugin_files = len(plugin_files)

    check_spec_to_plugin(root, specs, mappings, plugin_files, report)
    check_plugin_to_spec(root, specs, mappings, plugin_files, report)
    check_trace_dangling(root, specs, mappings, plugin_files, report)
    if base is None and auto_base:
        base = latest_release_tag(root, report)
    check_versions(root, base, report)
    return report


def summary_of(report: Report) -> dict[str, int]:
    return {
        "specs": report.specs_checked,
        "plugin_files": report.plugin_files,
        "findings": len(report.findings),
        "warnings": len(report.warnings),
    }


def render_text(report: Report) -> str:
    lines = [f"[BEFUND] {f.code} {f.file}: {f.message}" for f in report.findings]
    lines += [f"[WARNUNG] {w.code} {w.file}: {w.message}" for w in report.warnings]
    s = summary_of(report)
    lines.append(
        f"Geprüft: {s['specs']} Spezifikationen, {s['plugin_files']} Plugin-Dateien. "
        f"Befunde: {s['findings']}, Warnungen: {s['warnings']}."
    )
    return "\n".join(lines)


def render_json(report: Report) -> str:
    payload = {
        "findings": [f.as_dict() for f in report.findings],
        "warnings": [w.as_dict() for w in report.warnings],
        "summary": summary_of(report),
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="check_spec.py",
        description="Abgleich Spezifikation <-> Plugin (PKG-03). Exitcodes: 0 ohne Befunde, 1 Befunde, 2 Aufruf- oder Lesefehler.",
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent, help="Wurzelordner des Repos")
    parser.add_argument("--base", help="Git-Verweis für die Prüfung der Versionserhöhung (Standard: neuester Release-Tag v<x.y.z>)")
    parser.add_argument("--no-base", action="store_true", help="Versionserhöhung nicht prüfen")
    parser.add_argument("--format", choices=("text", "json"), default="text", help="Ausgabeformat")
    parser.add_argument("--strict", action="store_true", help="Warnungen wie Befunde behandeln")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
        except (AttributeError, ValueError):
            pass
    args = build_parser().parse_args(argv)  # Aufrufefehler: argparse beendet mit Exitcode 2
    try:
        report = run_check(args.root, args.base, auto_base=not args.no_base)
    except CheckError as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return 2
    print(render_json(report) if args.format == "json" else render_text(report))
    if report.findings or (args.strict and report.warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
