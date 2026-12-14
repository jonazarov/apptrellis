"""Abnahmefaelle HOK-01 (hook_design_gate.py)."""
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
        for text in (b"---\nversion: 1\n---\n", b"---\nstatus: Approved\n---\n", b"---\nstatus: approved-ish\n---\n"):
            write(path, text)
            r = self.write_event(S, "src/app/main.py")
            self.assertEqual(r.code, 2, text)
            self.assertIn("invalid", r.err)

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


if __name__ == "__main__":
    unittest.main()
