"""Abnahmefaelle TOL-09 (brief.py)."""
from __future__ import annotations

import unittest

import contextlib
import io
import json

from apptrellis_testlib import PLUGIN, TempCase, doc_text, git, git_available, run_tool, write

import brief

CONFIG = (
    "class: T\nprotection: normal\nelements:\n  rulebook: T\n  requirements: T\n  design-directions: T\n"
    "  technology-recommendation: T\n  technical-design: E  # abweichend, DEC-004\n  design-mockups: T\n"
    "  prototype: H  # abweichend, DEC-005\n  maturity-decision: T\n  independent-review: T\n  tests: T\n"
    "  acceptance: T\n  operations: T\nsynced:\n  apptrellis: 0.1.0\n  rulebook: none\n"
)
HEAD = "---\nstatus: draft\nversion: 0.1.0\ndate: 2026-12-14\n---\n\n# Titel\n\n## 1. Einträge\n\n"
QUESTIONS = HEAD + (
    "| ID | Frage | Adressat | Dokument / Feature | Status | Antwort / Verweis (REQ / DEC) | Datum |\n"
    "|---|---|---|---|---|---|---|\n"
    "| OQ-001 | Wer darf stornieren? | Projektleiter | requirements.md | deferred | | 2026-12-14 |\n"
    "| OQ-002 | Erledigte Frage | Projektleiter | requirements.md | resolved | REQ-003 | 2026-12-14 |\n"
    "| OQ-003 | Welche Frist gilt? | Projektleiter | requirements.md | open | | 2026-12-14 |\n"
    "\n## 2. Änderungsprotokoll\n\n| Version | Datum | Änderung |\n|---|---|---|\n| 0.1.0 | 2026-12-14 | Angelegt |\n"
)
TEMPLATE_ROW = HEAD + (
    "| ID | Anlass | Regel | Geltung (Projekt / allgemein) | Datum | Status |\n|---|---|---|---|---|---|\n"
    "| LRN-001 | {{OCCASION}} | {{RULE}} | {{SCOPE}} | {{DATE}} | bestätigt |\n"
)
WAYS = HEAD + (
    "| ID | Anlass | Regel | Geltung (Projekt / allgemein) | Datum | Status |\n|---|---|---|---|---|---|\n"
    "| LRN-001 | Korrektur | Höchstens drei Optionen je Rückfrage. | Projekt | 2026-12-14 | bestätigt |\n"
)
GAPS = HEAD + (
    "| ID | Was (Lücke / Ausnahme) | Warum | Entschieden von | Bis wann (Frist / Überprüfungsanlass) | "
    "Betroffene Regel / Untergrenze / Prozesselement | Status | Verweis DEC |\n|---|---|---|---|---|---|---|---|\n"
    "| EXC-001 | Keine Härtungsprüfung | Hobby | Projektleiter | Go-live | acceptance | offen | DEC-002 |\n"
    "| EXC-002 | Alte Lücke | - | Projektleiter | - | tests | behoben | DEC-003 |\n"
)


class YamlTests(unittest.TestCase):
    def test_01_subset(self):
        data = brief.parse_yaml(
            "# Kommentar\nschema: 1\norder: [H, T, E]\na:\n  b:\n    floors: {}\n    extra:\n      - eins\n"
            "      - zwei  # Kommentar\n    t: \"x: y # kein Kommentar\"\n  c: wert   # Kommentar\n  d: []\n"
        )
        self.assertEqual(data["order"], ["H", "T", "E"])
        self.assertEqual(data["a"]["b"], {"floors": {}, "extra": ["eins", "zwei"], "t": "x: y # kein Kommentar"})
        self.assertEqual(data["a"]["c"], "wert")
        self.assertEqual(data["a"]["d"], [])

    def test_02_plugin_tables_readable(self):
        reading = brief.parse_yaml(brief.READING.read_text(encoding="utf-8"))
        elements = brief.parse_yaml(brief.ELEMENTS.read_text(encoding="utf-8"))
        self.assertEqual(elements["protection"]["high"]["floors"]["tests"], "E")
        self.assertEqual(elements["elements"]["maturity-decision"]["variants"]["T"],
                         "knappe Vorlage: Nutzen, Sicherheit, offene Punkte")
        for name, entry in reading["commands"].items():
            for key in ("read", "delegate", "review", "lookup"):
                for rule in entry.get(key) or []:
                    self.assertTrue((brief.RULES / rule).is_file(), f"{name}: {rule} fehlt")
            wanted = entry.get("elements")
            if isinstance(wanted, list):
                for element in wanted:
                    self.assertIn(element, elements["elements"], f"{name}: {element}")

    def test_03_every_command_skill_listed(self):
        reading = brief.parse_yaml(brief.READING.read_text(encoding="utf-8"))
        commands = set()
        for skill in (PLUGIN / "skills").glob("*/SKILL.md"):
            if "disable-model-invocation: true" in skill.read_text(encoding="utf-8")[:1500]:
                commands.add(skill.parent.name)
        self.assertEqual(commands, set(reading["commands"]))


class RegisterTests(TempCase):
    def test_04_rows_and_placeholder(self):
        rows = brief.read_register(write(self.tmp / "q.md", QUESTIONS))
        self.assertEqual([r["ID"] for r in rows], ["OQ-001", "OQ-002", "OQ-003"])
        self.assertEqual(rows[0]["Status"], "deferred")
        self.assertEqual(brief.read_register(write(self.tmp / "t.md", TEMPLATE_ROW))[0]["Regel"], "{{RULE}}")
        self.assertEqual(brief.read_register(self.tmp / "fehlt.md"), [])

    def test_05_repo_template_registers_are_empty(self):
        base = PLUGIN / "templates" / "repo" / "docs" / "00-project"
        for name in ("open-questions.md", "decisions.md", "rule-decisions.md", "gaps-and-exceptions.md",
                     "ways-of-working.md", "changes.md"):
            self.assertEqual(brief.read_register(base / name), [], name)


class StartTests(TempCase):
    def project(self, config: str | None = CONFIG) -> None:
        if config is not None:
            write(self.tmp / "apptrellis.yaml", config)
        base = self.tmp / "docs" / "00-project"
        write(base / "open-questions.md", QUESTIONS)
        write(base / "gaps-and-exceptions.md", GAPS)
        write(self.tmp / "docs/01-functional/requirements.md", doc_text("approved"))

    def start(self, command: str):
        return run_tool("brief.py", "start", command, "--root", str(self.tmp), cwd=self.tmp)

    def test_06_stop_without_config(self):
        self.project(config=None)
        r = self.start("status")
        self.assertEqual(r.code, 0)
        self.assertIn("STOP: `apptrellis.yaml` fehlt", r.out)
        self.assertIn("/apptrellis:setup", r.out)
        self.assertNotIn("LESEN", r.out)

    def test_07_setup_without_config_continues(self):
        self.project(config=None)
        r = self.start("setup")
        self.assertNotIn("STOP", r.out)
        self.assertIn("HINWEIS: `apptrellis.yaml` fehlt", r.out)
        self.assertIn("rules/coordination.md", r.out)
        self.assertNotIn("process-elements.yaml", r.out)

    def test_08_setup_rerun_hint(self):
        self.project()
        self.assertIn("Setup lief bereits", self.start("setup").out)

    def test_09_state_and_elements(self):
        self.project()
        out = self.start("prototype").out
        self.assertIn("KONFIGURATION: Klasse T, Schutzbedarf normal", out)
        self.assertIn("prototype = H (Abweichung vom Standard T; abweichend, DEC-005): wird übersprungen", out)
        self.assertNotIn("technical-design =", out)
        self.assertIn("acceptance mindestens T", out)
        self.assertIn("FREIGABESTAND (je Phasenschritt):", out)
        self.assertIn("functional-spec: Kopfstatus (Legacy) (1 approved)", out)
        self.assertIn("    docs/01-functional/requirements.md  approved", out)
        self.assertIn("design: offen", out)
        self.assertIn("HINWEIS: Kopfstatus aus früheren Fassungen", out)
        self.assertIn("OFFENE FRAGEN: 1 open, 1 deferred", out)
        self.assertIn("OQ-001 deferred [requirements.md] Wer darf stornieren?", out)
        self.assertNotIn("OQ-002", out)
        self.assertIn("LÜCKEN UND AUSNAHMEN (nicht behoben): 1", out)
        self.assertNotIn("EXC-002", out)

    def test_09b_state_from_approvals(self):
        import approval

        self.project()
        write(self.tmp / "docs/01-functional/requirements.md", "---\nversion: 1.0.0\ndate: 2026-12-14\n---\n# R\n")
        approval.approve(self.tmp, "functional-spec", "CHG-001")
        out = self.start("design").out
        self.assertIn("functional-spec: freigegeben (", out)
        self.assertIn("CHG-001; 1 Dateien)", out)
        self.assertNotIn("Kopfstatus aus früheren Fassungen", out)
        write(self.tmp / "docs/01-functional/requirements.md", "---\nversion: 1.0.1\ndate: 2026-12-15\n---\n# R2\n")
        out = self.start("design").out
        self.assertIn("functional-spec: geändert (", out)
        self.assertIn("  geändert: docs/01-functional/requirements.md", out)

    def test_10_reading_lists(self):
        self.project()
        out = self.start("status").out
        self.assertIn("rules/core-rules.md", out)
        self.assertNotIn("coordination.md", out)
        self.assertNotIn("FACHEXPERTEN", out)
        self.assertIn("operations = T", out)  # elements: all
        out = self.start("approve").out
        self.assertIn("VOR DEM ERSTEN AUFTRAG AN EINEN FACHEXPERTEN LESEN:", out)
        self.assertIn("rules/delegation.md", out)
        self.assertIn("rules/findings.md", out)

    def test_11_ways_of_working_only_with_entries(self):
        self.project()
        out = self.start("idea").out
        self.assertIn("ERKENNTNISSE ZUR ARBEITSWEISE: keine", out)
        write(self.tmp / "docs/00-project/ways-of-working.md", TEMPLATE_ROW.replace("LRN-001 |", "LRN-00x |"))
        self.assertIn("ERKENNTNISSE ZUR ARBEITSWEISE: keine", self.start("idea").out)
        write(self.tmp / "docs/00-project/ways-of-working.md", WAYS)
        out = self.start("idea").out
        self.assertNotIn("ERKENNTNISSE ZUR ARBEITSWEISE: keine", out)
        self.assertIn("  docs/00-project/ways-of-working.md", out.split("LESEN (jetzt, vollständig):")[1].split("VOR ")[0])

    def test_12_unknown_command(self):
        self.assertEqual(self.start("gibtsnicht").code, 2)

    def test_13_unreadable_config(self):
        write(self.tmp / "apptrellis.yaml", "class: T\n\tkaputt\n")
        r = self.start("design")
        self.assertEqual(r.code, 0)
        self.assertIn("STOP: `apptrellis.yaml` nicht lesbar", r.out)

    def test_14_no_project_state_for_plugin_repo_command(self):
        r = self.start("learn-consolidate")
        self.assertNotIn("STOP", r.out)
        self.assertNotIn("FREIGABESTAND", r.out)
        self.assertIn("rules/findings.md", r.out)


class ElementsTests(TempCase):
    def test_18_without_config(self):
        r = run_tool("brief.py", "elements", "--root", str(self.tmp), cwd=self.tmp)
        self.assertEqual(r.code, 0)
        self.assertIn("H Hobby:", r.out)
        self.assertIn("high: Besonders schützenswerte Daten", r.out)
        self.assertIn("technical-design mindestens E", r.out)
        self.assertIn("  prototype: wird übersprungen | ja; kann auf Wunsch übersprungen werden | ja, präsentierbar", r.out)

    def test_19_with_config(self):
        write(self.tmp / "apptrellis.yaml", CONFIG)
        r = run_tool("brief.py", "elements", "--root", str(self.tmp), cwd=self.tmp)
        self.assertIn("KONFIGURATION: Klasse T, Schutzbedarf normal", r.out)
        self.assertIn("technical-design = E (Abweichung vom Standard T; abweichend, DEC-004): vollständig", r.out)
        self.assertEqual(r.out.count(" = "), 12)


class TechTests(TempCase):
    def tech(self, *args: str):
        return run_tool("brief.py", "tech", *args, "--root", str(self.tmp), cwd=self.tmp)

    def test_15_single_sections(self):
        r = self.tech("python", "7")
        self.assertEqual(r.code, 0)
        self.assertIn("## 7. Schemaänderungen und Rollback", r.out)
        self.assertNotIn("## 4. ", r.out)
        self.assertNotIn("## 8. ", r.out)
        self.assertIn("tech-python (Status ", r.out)
        r = self.tech("tech-python", "5", "6")
        self.assertIn("## 5. ", r.out)
        self.assertIn("## 6. ", r.out)
        self.assertNotIn("## 7. ", r.out)

    def test_16_missing(self):
        self.assertEqual(self.tech("gibtsnicht").code, 3)
        self.assertEqual(self.tech("python", "42").code, 3)

    def test_17_project_skill_first_and_list(self):
        write(self.tmp / ".claude/skills/tech-sqlite/SKILL.md",
              "---\nname: tech-sqlite\ndescription: x\nstatus: draft\nversion: 0.1.0\ndate: 2026-12-14\n---\n\n"
              "# SQLite\n\n## Inhalt\n\n## 1. Einsatzgebiet\n\nklein\n\n## 2. Dokumentation\n\nLinks\n")
        r = self.tech("sqlite", "1")
        self.assertEqual(r.code, 0)
        self.assertIn("klein", r.out)
        self.assertNotIn("Links", r.out)
        listing = self.tech("--list").out
        self.assertIn("tech-sqlite  draft", listing)
        self.assertIn("tech-python  ", listing)
        self.assertNotIn("tech-add", listing)
        self.assertNotIn("tech-promote", listing)


class Doctor(TempCase):
    def test_doctor_lists_programs(self) -> None:
        res = run_tool("brief.py", "doctor")
        self.assertEqual(res.code, 0, res.err)
        self.assertIn("LOKALE PROGRAMME", res.out)
        for name in ("Python ab 3.10", "git", "Python-Paket pyyaml"):
            self.assertRegex(res.out, r"(OK|FEHLT)\s+" + name)

    def test_missing_program_has_install_hint(self) -> None:
        self.assertIsNone(brief._probe(["apptrellis-gibt-es-nicht", "--version"]))
        self.assertTrue(brief._install_hint("git"))



@unittest.skipUnless(git_available(), "git nicht verfügbar")
class Update(TempCase):
    """Fälle 21 bis 23: ``update`` vergleicht installierte und verfügbare Fassung."""

    def _setup(self, installed: str, tags: list[str], auto: bool = False) -> Path:
        remote = self.tmp / "remote"
        remote.mkdir()
        git(remote, "init", "-q")
        write(remote / "README.md", "x")
        git(remote, "add", "-A")
        git(remote, "commit", "-q", "-m", "x")
        for tag in tags:
            git(remote, "tag", tag)
        plugins = self.tmp / "plugins"
        root = plugins / "cache" / "mp" / "apptrellis" / installed
        write(root / ".claude-plugin" / "plugin.json", json.dumps({"name": "apptrellis", "version": installed}))
        write(plugins / "known_marketplaces.json", json.dumps(
            {"mp": {"source": {"source": "git", "url": str(remote)}, "autoUpdate": auto}}))
        write(plugins / "installed_plugins.json", json.dumps({"plugins": {"apptrellis@mp": [
            {"scope": "project", "projectPath": str(self.tmp / "proj"), "installPath": str(root), "version": installed}]}}))
        (self.tmp / "proj").mkdir()
        write(self.tmp / "proj" / "apptrellis.yaml", CONFIG)
        return root

    def _run(self, root: Path) -> str:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(brief.update(str(self.tmp / "proj"), plugin_root=root), 0)
        return out.getvalue()

    def test_21_newer_release_lists_commands(self) -> None:
        text = self._run(self._setup("0.1.0", ["v0.1.0", "v0.2.0", "v0.10.0"]))
        self.assertIn("PLUGIN verfügbar: 0.10.0", text)
        self.assertIn("STAND neuer", text)
        self.assertIn("BEFEHL claude plugin marketplace update mp", text)
        self.assertIn("BEFEHL claude plugin update apptrellis@mp --scope project", text)
        self.assertIn("AUTOUPDATE aus", text)

    def test_22_current_release(self) -> None:
        text = self._run(self._setup("0.2.0", ["v0.1.0", "v0.2.0"], auto=True))
        self.assertIn("STAND aktuell", text)
        self.assertNotIn("BEFEHL", text)
        self.assertIn("AUTOUPDATE an", text)

    def test_23_no_tag_or_no_marketplace(self) -> None:
        self.assertIn("STAND unbekannt", self._run(self._setup("0.1.0", [])))
        loose = self.tmp / "loose"
        write(loose / ".claude-plugin" / "plugin.json", json.dumps({"version": "0.1.0"}))
        self.assertIn("nicht aus einem Marketplace", self._run(loose))


if __name__ == "__main__":
    unittest.main()
