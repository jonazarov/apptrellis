"""Abnahmefaelle HOK-01 (hook_design_gate.py). Faelle 1 bis 16: ohne Freigabestand (Kopfstatus, Legacy)."""
from __future__ import annotations

import os
import unittest

from apptrellis_testlib import ALL_DOCS, ProjectCase, doc_text, make_dir_link, run_hook, write

S = "hook_design_gate.py"
MODULE = "docs/02-technical/modules/persons.md"


class DesignGateTests(ProjectCase):
    def setUp(self):
        super().setUp()
        self.make_docs()
        self.doc(MODULE, "approved")

    def test_01_all_approved_allows(self):
        r = self.write_event(S, "src/app/main.py")
        self.assertEqual((r.code, r.err), (0, ""))
        r = self.write_event(S, "src/persons/list.py")
        self.assertEqual(r.code, 0)

    def test_02_draft_blocks(self):
        self.doc("docs/02-technical/data-model.md", "draft")
        r = self.write_event(S, "src/app/main.py")
        self.assertEqual(r.code, 2)
        self.assertIn("data-model.md", r.err)
        self.assertIn("draft", r.err)
        self.assertIn("/apptrellis:approve", r.err)
        self.assertLessEqual(len(r.err.strip().splitlines()), 10)

    def test_03_submitted_blocks(self):
        self.doc("docs/02-technical/component-catalog.md", "submitted")
        self.assertEqual(self.write_event(S, "src/app/main.py").code, 2)

    def test_04_missing_blocks(self):
        (self.root / "docs/02-technical/security.md").unlink()
        r = self.write_event(S, "src/app/main.py")
        self.assertEqual(r.code, 2)
        self.assertIn("security.md", r.err)
        self.assertIn("fehlt", r.err)

    def test_05_invalid_status_blocks(self):
        path = self.root / "docs/02-technical/design-basis.md"
        for text, shown in ((b"---\nversion: 1\n---\n", "ohne Status"), (b"---\nstatus: Approved\n---\n", "invalid"),
                            (b"---\nstatus: approved-ish\n---\n", "invalid")):
            write(path, text)
            r = self.write_event(S, "src/app/main.py")
            self.assertEqual(r.code, 2, text)
            self.assertIn(shown, r.err)

    def test_06_module_draft_blocks(self):
        self.doc(MODULE, "draft")
        r = self.write_event(S, "src/persons/list.py")
        self.assertEqual(r.code, 2)
        self.assertIn("persons.md", r.err)

    def test_07_shared_is_no_module(self):
        (self.root / MODULE).unlink()
        self.assertEqual(self.write_event(S, "src/shared/util.py").code, 0)

    def test_08_prototype_ignores_module_doc(self):
        self.doc(MODULE, "draft")
        self.assertEqual(self.write_event(S, "prototype/index.html").code, 0)
        self.doc("docs/01-functional/requirements.md", "draft")
        self.assertEqual(self.write_event(S, "prototype/index.html").code, 2)

    def test_09_outside_src_allowed(self):
        self.make_docs("draft")
        for rel in ("tests/test_a.py", "config/app.yaml", "docs/x.md", "migration/m.py", "README.md"):
            self.assertEqual(self.write_event(S, rel).code, 0, rel)

    def test_10_path_variants_blocked(self):
        self.doc("docs/02-technical/data-model.md", "draft")
        for rel in ("SRC\\App\\x.py", "./src/../src/x.py", "src//app/../x.py"):
            r = self.hook(S, "Write", {"file_path": rel, "content": "x"})
            self.assertEqual(r.code, 2, rel)

    def test_11_dotdot_and_symlink(self):
        self.doc("docs/02-technical/data-model.md", "draft")
        r = self.hook(S, "Write", {"file_path": str(self.root / "docs" / ".." / "src" / "x.py"), "content": "x"})
        self.assertEqual(r.code, 2)
        (self.root / "src").mkdir(exist_ok=True)
        if not make_dir_link(self.root / "tests", self.root / "src"):
            self.skipTest("Verknüpfungen nicht verfügbar")
        self.assertEqual(self.write_event(S, "tests/x.py").code, 2)

    def test_12_no_apptrellis_yaml(self):
        (self.root / "apptrellis.yaml").unlink()
        self.make_docs("draft")
        self.assertEqual(self.write_event(S, "src/x.py").code, 0)

    def test_13_no_access_model_notice(self):
        r = self.write_event(S, "src/app/main.py")
        self.assertEqual(r.code, 0)
        self.assertIn("Rechtemodell", r.out)

    def test_14_permissions_yaml_requires_access_model(self):
        write(self.root / "config/permissions.yaml", "roles: []\n")
        self.doc("docs/02-technical/access-model.md", "draft")
        r = self.write_event(S, "src/app/main.py")
        self.assertEqual(r.code, 2)
        self.assertIn("access-model.md", r.err)
        self.doc("docs/02-technical/access-model.md", "approved")
        r = self.write_event(S, "src/app/main.py")
        self.assertEqual((r.code, r.out), (0, ""))

    def test_15_crlf_bom(self):
        for rel in ALL_DOCS:
            write(self.root / rel, doc_text("approved", eol="\r\n", bom=True))
        self.assertEqual(self.write_event(S, "src/app/main.py").code, 0)

    def test_16_unreadable_input(self):
        r = run_hook(S, "Write", {}, self.root, raw_stdin="das ist kein json")
        self.assertEqual(r.code, 2)
        self.assertIn("nicht geprüft", r.err)
        r = run_hook(S, "Write", {}, self.root, raw_stdin="")
        self.assertEqual(r.code, 2)

    def test_edit_and_multiedit_events(self):
        self.doc("docs/02-technical/data-model.md", "draft")
        r = self.hook(S, "Edit", {"file_path": str(self.root / "src/a.py"), "old_string": "a", "new_string": "b"})
        self.assertEqual(r.code, 2)
        r = self.hook(S, "MultiEdit", {"file_path": str(self.root / "src/a.py"), "edits": [{"old_string": "a", "new_string": "b"}]})
        self.assertEqual(r.code, 2)
        r = self.hook(S, "Bash", {"command": "ls"})
        self.assertEqual(r.code, 0)

    def test_many_missing_documents_limited_to_ten_lines(self):
        for rel in ALL_DOCS:
            (self.root / rel).unlink()
        write(self.root / "config/permissions.yaml", "x: 1\n")
        write(self.root / "config/modules/persons.yaml", "x: 1\n")
        (self.root / MODULE).unlink()
        r = self.write_event(S, "src/persons/a.py")
        self.assertEqual(r.code, 2)
        self.assertLessEqual(len(r.err.strip().splitlines()), 10)



class DesignGateApprovalsTests(ProjectCase):
    """Faelle 17 bis 24: Tore mit Eintrag in docs/00-project/approvals.yaml (TOL-11)."""

    def setUp(self):
        super().setUp()
        import approval

        self.approval = approval
        for rel in ALL_DOCS:
            write(self.root / rel, f"---\nversion: 1.0.0\ndate: 2026-12-16\n---\n# {rel}\n")
        write(self.root / MODULE, "---\nversion: 1.0.0\ndate: 2026-12-16\n---\n# Personen\n")
        write(self.root / "docs/02-technical/modules/orders.md", "---\nversion: 1.0.0\ndate: 2026-12-16\n---\n# Aufträge\n")
        write(self.root / "config/modules/orders.yaml", "views: []\n")
        approval.approve(self.root, "functional-spec", None)
        approval.approve(self.root, "design", None)

    def test_17_approved_unchanged_allows(self):
        for rel in ("src/persons/a.py", "src/orders/b.py", "src/shared/c.py", "prototype/index.html"):
            self.assertEqual(self.write_event(S, rel).code, 0, rel)

    def test_18_changed_general_file_blocks(self):
        write(self.root / "docs/02-technical/data-model.md", "geändert\n")
        r = self.write_event(S, "src/persons/a.py")
        self.assertEqual(r.code, 2)
        self.assertIn("Tor design", r.err)
        self.assertIn("geändert: docs/02-technical/data-model.md", r.err)
        self.assertIn("/apptrellis:approve", r.err)
        self.assertLessEqual(len(r.err.strip().splitlines()), 10)

    def test_19_change_in_other_module_allows(self):
        write(self.root / "config/modules/orders.yaml", "views: [x]\n")
        write(self.root / "docs/02-technical/modules/orders.md", "neu\n")
        self.assertEqual(self.write_event(S, "src/persons/a.py").code, 0)
        self.assertEqual(self.write_event(S, "prototype/index.html").code, 0)
        self.assertEqual(self.write_event(S, "src/orders/b.py").code, 2)

    def test_20_new_module_file_counts_only_for_its_module(self):
        write(self.root / "config/modules/persons.yaml", "views: []\n")
        self.assertEqual(self.write_event(S, "src/persons/a.py").code, 2)
        self.assertEqual(self.write_event(S, "src/orders/b.py").code, 0)
        write(self.root / "config/components/table.yaml", "x: 1\n")
        r = self.write_event(S, "src/orders/b.py")
        self.assertEqual(r.code, 2)
        self.assertIn("neu: config/components/table.yaml", r.err)

    def test_21_submitted_blocks(self):
        self.approval.submit(self.root, "design", None)
        r = self.write_event(S, "src/persons/a.py")
        self.assertEqual(r.code, 2)
        self.assertIn("zur Freigabe vorgelegt", r.err)

    def test_22_functional_spec_changed_blocks(self):
        write(self.root / "docs/01-functional/requirements.md", "geändert\n")
        r = self.write_event(S, "prototype/index.html")
        self.assertEqual(r.code, 2)
        self.assertIn("Tor functional-spec", r.err)

    def test_23_unreadable_approvals_blocks(self):
        write(self.root / "docs/00-project/approvals.yaml", "schema: 1\nsteps:\n  design:\n    status: kaputt\n")
        r = self.write_event(S, "src/persons/a.py")
        self.assertEqual(r.code, 2)
        self.assertIn("Freigabestand nicht lesbar", r.err)
        self.assertEqual(self.write_event(S, "docs/x.md").code, 0)

    def test_24_gate_without_entry_falls_back_to_header(self):
        data = self.approval.load(self.root)
        del data["design"]
        self.approval.save(self.root, data)
        r = self.write_event(S, "src/persons/a.py")
        self.assertEqual(r.code, 2)
        self.assertIn("kein Freigabestand", r.err)
        self.assertIn("ohne Status", r.err)
        for rel in ALL_DOCS[1:] + (MODULE,):
            self.doc(rel, "approved")
        self.assertEqual(self.write_event(S, "src/persons/a.py").code, 0)


if __name__ == "__main__":
    unittest.main()
