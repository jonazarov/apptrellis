#!/usr/bin/env python3
"""Zeichenbudgets und Dopplungen des Plugins (PKG-05).

Haelt den Text klein, den ein Befehl oder ein Fachexperte lesen muss:

* Obergrenzen je Datei, je Beschreibung im Kopf, je Punkt eines Technologie-Skills und fuer die
  Lektuere beim Start eines Befehls (``scripts/budgets.yaml``).
* Kein Satz steht doppelt in Dateien, die zusammen gelesen werden (Befehl und seine Regeldateien,
  Fachexperte und seine Regeldateien, Regeldateien untereinander).
* Bekannte Rueckfaelle (z.B. ``coordination.md`` in der Datei eines Fachexperten).

Aufruf:
    python scripts/check_budget.py [--root <Repo>] [--report]

``--report`` gibt zusaetzlich je Datei Zeichen und Budget aus. Exitcodes: 0 keine Befunde,
1 Befunde, 2 Aufruffehler. Nur Standardbibliothek; schreibt nie.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "plugin" / "tools"))
from brief import parse_yaml  # noqa: E402

BUDGETS_REL = "scripts/budgets.yaml"
#: Regeldateien, die jeder Fachexperte liest.
AGENT_RULES = ("core-rules.md", "agent-contract.md")
#: Rueckfaelle: (Bereich, Muster, Meldung). Bereiche: command, agent.
FORBIDDEN = (
    ("agent", r"rules/coordination\.md", "Fachexperten lesen agent-contract.md, nicht coordination.md."),
    ("agent", r"templates/document-conventions\.md", "Dokumentkonventionen stehen als Kurzfassung in agent-contract.md."),
    ("command", r"Gemeinsame Startschritte", "Befehle beginnen mit brief.py start, nicht mit eigenen Startschritten."),
    ("command", r"rules/process-elements\.yaml", "Prozesselemente kommen aus brief.py, die Datei wird nicht gelesen."),
    ("command", r"document_status\.py\"? list", "Der Status der Dokumente steht in der Ausgabe von brief.py start."),
    ("command", r"Pflichtlektüre[^.\n]{0,200}(core-rules|agent-contract|security-baseline)\.md",
     "Plugin-Regeldateien stehen in der Datei des Fachexperten, nicht im Auftrag."),
)
SENTENCE_SPLIT = re.compile(r"(?<=[.!?;])\s+")
LIST_MARK = re.compile(r"^\s*(?:[*\-]|\d+\.)\s+")
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
SECTION = re.compile(r"^## (\d+)\. .*$", re.M)


class Report:
    def __init__(self) -> None:
        self.findings: list[str] = []
        self.rows: list[tuple[str, int, int]] = []

    def size(self, kind: str, label: str, chars: int, limit: int) -> None:
        self.rows.append((label, chars, limit))
        if chars > limit:
            self.findings.append(f"{kind} {label}: {chars} Zeichen, Budget {limit}.")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def limit_of(table: dict, key: str) -> int:
    return int(table.get(key, table["default"]))


def description(text: str) -> str:
    head = FRONTMATTER.match(text)
    if not head:
        return ""
    found = re.search(r"^description:\s*(.*)$", head.group(1), re.M)
    return found.group(1).strip().strip('"') if found else ""


def is_command(text: str) -> bool:
    head = FRONTMATTER.match(text)
    return bool(head and re.search(r"^disable-model-invocation:\s*true\s*$", head.group(1), re.M))


def sentences(text: str, min_chars: int) -> set[str]:
    """Normalisierte Saetze ab ``min_chars`` Zeichen (ohne Kopf, Codebloecke und Tabellen)."""
    text = FRONTMATTER.sub("", text)
    out: set[str] = set()
    fenced = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            fenced = not fenced
            continue
        if fenced or stripped.startswith(("|", "#", "<!--")):
            continue
        stripped = LIST_MARK.sub("", stripped)
        for part in SENTENCE_SPLIT.split(stripped):
            norm = re.sub(r"\s+", " ", part).strip(" *>")
            if len(norm) >= min_chars:
                out.add(norm)
    return out


def check(root: Path) -> Report:
    report = Report()
    budgets = parse_yaml(read(root / BUDGETS_REL))
    plugin = root / "plugin"
    rules_dir = plugin / "rules"
    reading = parse_yaml(read(rules_dir / "reading.yaml"))
    min_chars = int(budgets["duplicates"]["min_chars"])
    allowed = {tuple(sorted(pair.split(" + "))) for pair in budgets["duplicates"].get("allowed", [])}

    rules = {p.name: read(p) for p in sorted(rules_dir.iterdir()) if p.is_file()}
    for name, text in rules.items():
        report.size("RULE", f"rules/{name}", len(text), limit_of(budgets["rule"], name))

    commands: dict[str, str] = {}
    for skill in sorted((plugin / "skills").glob("*/SKILL.md")):
        text, name = read(skill), skill.parent.name
        rel = f"skills/{name}/SKILL.md"
        if is_command(text):
            commands[name] = text
            report.size("COMMAND", rel, len(text), limit_of(budgets["command_skill"], name))
            report.size("DESCRIPTION", rel, len(description(text)), int(budgets["description"]["command"]))
        else:
            report.size("TECH_SKILL", rel, len(text), limit_of(budgets["tech_skill"], name))
            report.size("DESCRIPTION", rel, len(description(text)), int(budgets["description"]["tech_skill"]))
            marks = list(SECTION.finditer(text))
            for i, mark in enumerate(marks):
                end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
                report.size("TECH_SECTION", f"{rel} Punkt {mark.group(1)}", end - mark.start(),
                            int(budgets["tech_section"]["default"]))

    agents = {p.stem: read(p) for p in sorted((plugin / "agents").glob("*.md"))}
    for name, text in agents.items():
        report.size("AGENT", f"agents/{name}.md", len(text), limit_of(budgets["agent"], name))
        report.size("DESCRIPTION", f"agents/{name}.md", len(description(text)), int(budgets["description"]["agent"]))

    # Lektuere beim Start eines Befehls: SKILL.md und die Dateien unter ``read``.
    for name, text in commands.items():
        entry = reading.get(name) or {}
        total = len(text) + sum(len(rules.get(rule, "")) for rule in entry.get("read", []))
        report.size("START", f"Start von {name}", total, limit_of(budgets["start_reading"], name))

    # Rueckfaelle
    for scope, texts, prefix in (("command", commands, "skills/{}/SKILL.md"), ("agent", agents, "agents/{}.md")):
        for name, text in texts.items():
            for area, pattern, message in FORBIDDEN:
                if area == scope and re.search(pattern, text):
                    report.findings.append(f"FORBIDDEN {prefix.format(name)}: {message}")

    # Dopplungen zwischen Dateien, die zusammen gelesen werden
    rule_sentences = {name: sentences(text, min_chars) for name, text in rules.items() if name.endswith(".md")}

    def compare(label: str, own: set[str], others: list[str]) -> None:
        for other in others:
            if tuple(sorted((label.rsplit("/", 1)[-1], other))) in allowed:
                continue
            for sentence in sorted(own & rule_sentences.get(other, set())):
                report.findings.append(f"DUPLICATE {label} + rules/{other}: „{sentence[:90]}…“")

    for name, text in commands.items():
        entry = reading.get(name) or {}
        together = [r for key in ("read", "delegate", "review") for r in entry.get(key, [])]
        compare(f"skills/{name}/SKILL.md", sentences(text, min_chars), together)
    for name, text in agents.items():
        mentioned = [r for r in rule_sentences if f"rules/{r}" in text and r not in AGENT_RULES]
        compare(f"agents/{name}.md", sentences(text, min_chars), list(AGENT_RULES) + mentioned)
    names = sorted(rule_sentences)
    for i, first in enumerate(names):
        compare(f"rules/{first}", rule_sentences[first], names[i + 1:])
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="check_budget.py", description="Zeichenbudgets und Dopplungen des Plugins")
    parser.add_argument("--root", default=str(REPO))
    parser.add_argument("--report", action="store_true")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0
    root = Path(args.root).resolve()
    try:
        report = check(root)
    except (OSError, KeyError, ValueError, TypeError) as exc:
        print(f"Fehler: {exc!r}", file=sys.stderr)
        return 2
    if args.report:
        for label, chars, limit in report.rows:
            print(f"{chars:>7} / {limit:<7} {label}")
    for line in report.findings:
        print(line)
    print(f"Geprüft: {len(report.rows)} Werte. Befunde: {len(report.findings)}.")
    return 1 if report.findings else 0


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except (AttributeError, ValueError):
            pass
    sys.exit(main())
