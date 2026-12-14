"""Abnahmefaelle TOL-04 (project_config.py)."""
from __future__ import annotations

import json
import unittest

from apptrellis_testlib import TempCase, run_tool, write

EXAMPLE = """class: H
protection: low
elements:
  rulebook: H
  requirements: H
  design-directions: H
  technology-recommendation: H
  technical-design: E     # abweichend, DEC-004
  design-mockups: H       # alle Oberflächen; "reduced" = nur Kernansichten und Baustein-Mockups
  prototype: H            # H = wird übersprungen
  maturity-decision: H
  independent-review: H
  tests: H
  acceptance: H
  operations: H
synced:
  apptrellis: 1.2.0
  rulebook: none
"""
DECISIONS = "# Entscheidungen\n\n| DEC-004 | 2026-12-01 | technischer Entwurf |\n| DEC-009 | 2026-12-02 | Mockups |\n"


class ConfigCase(TempCase):
    def setUp(self):
        super().setUp()
        self.root = self.tmp / "Proj Ä"
        self.cfg = self.root / "apptrellis.yaml"
        write(self.cfg, EXAMPLE)
        write(self.root / "docs/00-project/decisions.md", DECISIONS)
        write(self.root / "docs/00-project/gaps-and-exceptions.md", "| EXC-001 | Lücke |\n")

    def pc(self, *args: str):
        return run_tool("project_config.py", *args, "--root", str(self.root))


class ReadTests(ConfigCase):
    def test_01_get_class(self):
        r = self.pc("get", "class")
        self.assertEqual((r.code, r.out.strip()), (0, "H"))

    def test_02_get_element_and_note(self):
        r = self.pc("get", "elements.technical-design")
        self.assertEqual((r.code, r.out.strip()), (0, "E"))
        data = json.loads(self.pc("show", "--format", "json").out)
        self.assertIn("DEC-004", data["elements"]["technical-design"]["note"])
        self.assertEqual(data["elements"]["technical-design"]["variant"], "E")
        self.assertEqual(data["synced"]["apptrellis"], "1.2.0")
        self.assertIn("abweichend, DEC-004", self.pc("show").out)

    def test_03_synced(self):
        self.assertEqual(self.pc("get", "synced.apptrellis").out.strip(), "1.2.0")
        self.assertEqual(self.pc("get", "synced.rulebook").out.strip(), "none")

    def test_04_missing_file(self):
        self.cfg.unlink()
        self.assertEqual(self.pc("get", "class").code, 3)
        self.assertEqual(self.pc("show").code, 3)

    def test_05_format_errors(self):
        for bad in ("class: H\nlist:\n  - a\n  - b\n", "class: H\ntext: |\n  mehrzeilig\n",
                    "class: H\nelements:\n  a:\n    b: 1\n", "class: H\nx: &anker 1\n"):
            write(self.cfg, bad)
            r = self.pc("get", "class")
            self.assertEqual(r.code, 2, bad)
            self.assertIn("Format", r.err)

    def test_get_unknown_key(self):
        self.assertEqual(self.pc("get", "elements.gibtsnicht").code, 1)

    def test_16_crlf(self):
        write(self.cfg, EXAMPLE.replace("\n", "\r\n"))
        self.assertEqual(self.pc("get", "elements.technical-design").out.strip(), "E")
        before = self.cfg.read_bytes()
        r = self.pc("set", "elements.prototype", "T", "--dec", "DEC-004")
        self.assertEqual(r.code, 0, r.err)
        after = self.cfg.read_bytes()
        self.assertEqual(after.count(b"\r\n"), before.count(b"\r\n"))
        self.assertNotIn(b"\n", after.replace(b"\r\n", b""))

    def test_validate_ok(self):
        r = self.pc("validate")
        self.assertEqual((r.code, r.out.strip()), (0, "OK"))

    def test_14_validate_note_missing(self):
        write(self.cfg, EXAMPLE.replace("E     # abweichend, DEC-004", "E"))
        r = self.pc("validate")
        self.assertEqual(r.code, 1)
        self.assertIn("NOTE_MISSING", r.out)

    def test_14_validate_reduced_without_dec(self):
        write(self.cfg, EXAMPLE.replace("design-mockups: H       # alle", "design-mockups: reduced       # alle"))
        r = self.pc("validate")
        self.assertEqual(r.code, 1)
        self.assertIn("NOTE_MISSING", r.out)

    def test_validate_findings(self):
        write(self.cfg, EXAMPLE.replace("prototype: H ", "prototype: X ").replace("rulebook: H", "wrong: H"))
        r = self.pc("validate")
        self.assertEqual(r.code, 1)
        for code in ("INVALID_VALUE", "UNKNOWN_ELEMENT", "ELEMENT_MISSING"):
            self.assertIn(code, r.out)
        write(self.cfg, EXAMPLE.replace("DEC-004", "DEC-777"))
        self.assertIn("DEC_NOT_FOUND", self.pc("validate").out)
        write(self.cfg, EXAMPLE.split("synced:")[0])
        self.assertIn("SYNCED_MISSING", self.pc("validate").out)


class InitTests(TempCase):
    def test_06_init(self):
        root = self.tmp / "neu"
        root.mkdir()
        r = run_tool("project_config.py", "init", "--class", "T", "--protection", "normal", "--root", str(root))
        self.assertEqual(r.code, 0, r.err)
        data = json.loads(run_tool("project_config.py", "show", "--root", str(root), "--format", "json").out)
        self.assertEqual(data["class"], "T")
        self.assertEqual(data["protection"], "normal")
        self.assertEqual(len(data["elements"]), 12)
        self.assertTrue(all(v["variant"] == "T" for v in data["elements"].values()))
        self.assertEqual(data["synced"], {"apptrellis": "", "rulebook": ""})
        self.assertEqual(run_tool("project_config.py", "validate", "--root", str(root)).code, 0)
        again = run_tool("project_config.py", "init", "--class", "H", "--protection", "low", "--root", str(root))
        self.assertEqual(again.code, 3)
        self.assertIn("class: T", (root / "apptrellis.yaml").read_text(encoding="utf-8"))


class SetTests(ConfigCase):
    def test_07_set_without_dec(self):
        before = self.cfg.read_bytes()
        r = self.pc("set", "elements.prototype", "T")
        self.assertEqual(r.code, 1)
        self.assertEqual(self.cfg.read_bytes(), before)

    def test_08_set_with_dec(self):
        r = self.pc("set", "elements.prototype", "T", "--dec", "DEC-004")
        self.assertEqual(r.code, 0, r.err)
        self.assertEqual(self.pc("get", "elements.prototype").out.strip(), "T")
        note = json.loads(self.pc("show", "--format", "json").out)["elements"]["prototype"]["note"]
        self.assertIn("DEC-004", note)
        self.assertEqual(self.pc("validate").code, 0)

    def test_09_unknown_dec(self):
        before = self.cfg.read_bytes()
        self.assertEqual(self.pc("set", "elements.prototype", "T", "--dec", "DEC-999").code, 1)
        self.assertEqual(self.cfg.read_bytes(), before)

    def test_10_reduced(self):
        r = self.pc("set", "elements.design-mockups", "reduced", "--dec", "DEC-009")
        self.assertEqual(r.code, 0, r.err)
        self.assertEqual(self.pc("get", "elements.design-mockups").out.strip(), "reduced")
        self.assertIn("DEC-009", self.cfg.read_text(encoding="utf-8"))
        self.assertEqual(self.pc("set", "elements.prototype", "reduced", "--dec", "DEC-009").code, 1)

    def test_11_unknown_value(self):
        before = self.cfg.read_bytes()
        self.assertEqual(self.pc("set", "elements.prototype", "X").code, 1)
        self.assertEqual(self.cfg.read_bytes(), before)

    def test_12_unknown_element(self):
        self.assertEqual(self.pc("set", "elements.unbekannt", "H").code, 1)

    def test_13_other_lines_unchanged(self):
        before = self.cfg.read_text(encoding="utf-8").splitlines(keepends=True)
        self.assertEqual(self.pc("set", "elements.prototype", "T", "--dec", "DEC-004").code, 0)
        after = self.cfg.read_text(encoding="utf-8").splitlines(keepends=True)
        self.assertEqual(len(before), len(after))
        diff = [i for i, (a, b) in enumerate(zip(before, after)) if a != b]
        self.assertEqual(len(diff), 1)
        self.assertTrue(after[diff[0]].lstrip().startswith("prototype: T"))

    def test_set_back_to_standard_removes_vermerk(self):
        self.assertEqual(self.pc("set", "elements.technical-design", "H").code, 0)
        self.assertNotIn("DEC-004", self.cfg.read_text(encoding="utf-8"))

    def test_set_exc_and_protection(self):
        self.assertEqual(self.pc("set", "elements.tests", "T", "--dec", "DEC-004", "--exc", "EXC-001").code, 0)
        self.assertIn("EXC-001", self.cfg.read_text(encoding="utf-8"))
        self.assertEqual(self.pc("set", "elements.tests", "T", "--dec", "DEC-004", "--exc", "EXC-042").code, 1)
        self.assertEqual(self.pc("set", "protection", "high").code, 0)
        self.assertEqual(self.pc("get", "protection").out.strip(), "high")
        self.assertEqual(self.pc("set", "protection", "mega").code, 1)

    def test_set_class_requires_dec_for_new_deviations(self):
        before = self.cfg.read_bytes()
        self.assertEqual(self.pc("set", "class", "T").code, 1)
        self.assertEqual(self.cfg.read_bytes(), before)
        self.assertEqual(self.pc("set", "class", "T", "--dec", "DEC-009").code, 0)
        self.assertEqual(self.pc("validate").code, 0)

    def test_set_synced_not_allowed(self):
        self.assertEqual(self.pc("set", "synced.apptrellis", "1.0.0").code, 1)


class MarkSyncedTests(ConfigCase):
    def test_15_mark_synced(self):
        r = self.pc("mark-synced", "--apptrellis", "1.3.0", "--rulebook", "none")
        self.assertEqual(r.code, 0, r.err)
        self.assertEqual(self.pc("get", "synced.apptrellis").out.strip(), "1.3.0")
        self.assertEqual(self.pc("get", "synced.rulebook").out.strip(), "none")
        r = self.pc("mark-synced", "--apptrellis", "1.4.0", "--rulebook", "2026-11")
        self.assertEqual(self.pc("get", "synced.rulebook").out.strip(), "2026-11")

    def test_mark_synced_on_empty_init_and_bad_version(self):
        root = self.tmp / "i"
        root.mkdir()
        run_tool("project_config.py", "init", "--class", "H", "--protection", "low", "--root", str(root))
        r = run_tool("project_config.py", "mark-synced", "--apptrellis", "0.1.0", "--rulebook", "none", "--root", str(root))
        self.assertEqual(r.code, 0, r.err)
        self.assertEqual(run_tool("project_config.py", "get", "synced.apptrellis", "--root", str(root)).out.strip(), "0.1.0")
        self.assertEqual(self.pc("mark-synced", "--apptrellis", "abc", "--rulebook", "none").code, 1)


if __name__ == "__main__":
    unittest.main()
