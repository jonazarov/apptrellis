"""Abnahmefaelle HOK-02 (hook_status_guard.py)."""
from __future__ import annotations

import os
import unittest

from apptrellis_testlib import PLUGIN, ProjectCase, doc_text, write

S = "hook_status_guard.py"
TOOL = f'python "{PLUGIN / "tools" / "approval.py"}"'
APPROVALS = "docs/00-project/approvals.yaml"


class StatusGuardWrite(ProjectCase):
    def setUp(self):
        super().setUp()
        self.path = self.root / "docs/x.md"

    def edit(self, old: str, new: str, replace_all: bool = False):
        return self.hook(S, "Edit", {"file_path": str(self.path), "old_string": old, "new_string": new,
                                     "replace_all": replace_all})

    def test_01_overwrite_draft_to_approved(self):
        write(self.path, doc_text("draft"))
        r = self.hook(S, "Write", {"file_path": str(self.path), "content": doc_text("approved").decode()})
        self.assertEqual(r.code, 2)
        self.assertIn("/apptrellis:approve", r.err)
        self.assertIn("draft", r.err)

    def test_02_edit_draft_to_approved(self):
        write(self.path, doc_text("draft"))
        self.assertEqual(self.edit("status: draft", "status: approved").code, 2)

    def test_03_edit_submitted_to_approved(self):
        write(self.path, doc_text("submitted"))
        r = self.edit("status: submitted", "status: approved")
        self.assertEqual(r.code, 2)
        self.assertIn("submitted", r.err)

    def test_04_new_file_approved(self):
        r = self.hook(S, "Write", {"file_path": str(self.path), "content": doc_text("approved").decode()})
        self.assertEqual(r.code, 2)

    def test_05_to_submitted_and_draft_allowed(self):
        write(self.path, doc_text("draft"))
        self.assertEqual(self.edit("status: draft", "status: submitted").code, 0)
        self.assertEqual(self.hook(S, "Write", {"file_path": str(self.path), "content": doc_text("draft").decode()}).code, 0)

    def test_06_approved_stays_approved(self):
        write(self.path, doc_text("approved"))
        self.assertEqual(self.edit("# Titel", "# Neuer Titel").code, 0)
        r = self.hook(S, "Write", {"file_path": str(self.path), "content": doc_text("approved", body="geändert\n").decode()})
        self.assertEqual(r.code, 0)

    def test_07_word_approved_in_body(self):
        write(self.path, doc_text("draft"))
        self.assertEqual(self.edit("Text", "Das ist approved und status: approved im Text").code, 0)

    def test_08_no_header_body_example(self):
        write(self.path, "# Ohne Kopf\n\n```\nstatus: approved\n```\n")
        self.assertEqual(self.edit("# Ohne Kopf", "# Ohne Kopf 2").code, 0)
        r = self.hook(S, "Write", {"file_path": str(self.path), "content": "# x\n\nstatus: approved\n"})
        self.assertEqual(r.code, 0)

    def test_unreadable_file_fallback_blocks_status_line(self):
        r = self.edit("status: draft", "status: approved")  # Datei fehlt: Ergebnis nicht bildbar
        self.assertEqual(r.code, 2)

    def test_multiedit_and_replace_all(self):
        write(self.path, doc_text("draft"))
        r = self.hook(S, "MultiEdit", {"file_path": str(self.path), "edits": [
            {"old_string": "# Titel", "new_string": "# T"}, {"old_string": "status: draft", "new_string": "status: approved"}]})
        self.assertEqual(r.code, 2)
        self.assertEqual(self.edit("draft", "approved", True).code, 2)

    def test_yaml_and_other_files(self):
        y = self.root / "docs/z.yaml"
        write(y, doc_text("draft"))
        r = self.hook(S, "Edit", {"file_path": str(y), "old_string": "status: draft", "new_string": "status: approved"})
        self.assertEqual(r.code, 2)
        t = self.root / "docs/z.txt"
        write(t, doc_text("draft"))
        r = self.hook(S, "Edit", {"file_path": str(t), "old_string": "status: draft", "new_string": "status: approved"})
        self.assertEqual(r.code, 0)

    def test_write_to_approvals_yaml_blocked(self):
        target = self.root / "docs/00-project/approvals.yaml"
        r = self.hook(S, "Write", {"file_path": str(target), "content": "schema: 1\nsteps: {}\n"})
        self.assertEqual(r.code, 2)
        self.assertIn("/apptrellis:approve", r.err)
        write(target, "schema: 1\nsteps: {}\n")
        r = self.hook(S, "Edit", {"file_path": str(target), "old_string": "{}", "new_string": "x"})
        self.assertEqual(r.code, 2)
        r = self.hook(S, "Write", {"file_path": "DOCS\\00-project\\Approvals.yaml", "content": "x"})
        self.assertEqual(r.code, 2 if os.name == "nt" else 0)

    def test_17_no_project(self):
        (self.root / "apptrellis.yaml").unlink()
        write(self.path, doc_text("draft"))
        self.assertEqual(self.edit("status: draft", "status: approved").code, 0)
        self.assertEqual(self.shell(S, "sed -i 's/draft/approved/' docs/x.md").code, 0)


class StatusGuardShell(ProjectCase):
    def blocked(self, cmd: str, tool: str = "Bash") -> bool:
        return self.shell(S, cmd, tool).code == 2

    def test_09_sed(self):
        self.assertTrue(self.blocked("sed -i 's/status: draft/status: approved/' docs/x.md"))

    def test_10_powershell_replace(self):
        self.assertTrue(self.blocked("(Get-Content docs/x.md) -replace 'draft','approved' | Set-Content docs/x.md", "PowerShell"))
        self.assertTrue(self.blocked("(Get-Content docs/x.md) -replace 'status: draft','status: approved' | Set-Content docs/x.md", "PowerShell"))

    def test_11_redirect(self):
        self.assertTrue(self.blocked('echo "status: approved" >> docs/x.md'))

    def test_12_nested_bash_c(self):
        self.assertTrue(self.blocked("""bash -c "sed -i 's/draft/approved/' docs/x.md" """))

    def test_13_approval_tool_from_plugin_allowed(self):
        self.assertFalse(self.blocked(f"{TOOL} approve design --ref CHG-012"))
        self.assertFalse(self.blocked(f"{TOOL} submit surface-mockups --ref CHG-012"))
        self.assertFalse(self.blocked(f"{TOOL} status > status.txt"))

    def test_14_approvals_yaml_other_ways_blocked(self):
        for cmd, tool in ((f"echo 'x' >> {APPROVALS}", "Bash"),
                          (f"sed -i 's/submitted/approved/' {APPROVALS}", "Bash"),
                          (f"rm {APPROVALS}", "Bash"),
                          (f"mv {APPROVALS} /tmp/a.yaml", "Bash"),
                          (f"cp other.yaml {APPROVALS}", "Bash"),
                          (f"git checkout HEAD~1 -- {APPROVALS}", "Bash"),
                          ("python ./approval.py approve design > docs/00-project/approvals.yaml", "Bash"),
                          (f"python -c \"open('{APPROVALS}','w').write('x')\"", "Bash"),
                          (f"Set-Content -Path {APPROVALS} -Value x", "PowerShell"),
                          (f"Remove-Item {APPROVALS}", "PowerShell"),
                          (f"bash -c \"rm {APPROVALS}\"", "Bash")):
            self.assertTrue(self.blocked(cmd, tool), cmd)

    def test_14b_approvals_yaml_reading_allowed(self):
        for cmd in (f"cat {APPROVALS}", f"git add {APPROVALS}", f"git diff {APPROVALS}", f"grep design {APPROVALS}"):
            self.assertFalse(self.blocked(cmd), cmd)

    def test_15_chained(self):
        self.assertTrue(self.blocked(f"{TOOL} approve design; sed -i 's/draft/approved/' docs/y.md"))
        self.assertTrue(self.blocked(f"{TOOL} approve design && echo 'status: approved' > docs/y.md"))
        self.assertTrue(self.blocked(f"{TOOL} approve design && rm {APPROVALS}"))

    def test_16_harmless(self):
        for cmd in ("git status", "grep approved docs/x.md", "cat docs/x.md", "git commit -m 'status approved'",
                    "sed -n 's/draft/approved/p' docs/x.md"):
            self.assertFalse(self.blocked(cmd), cmd)

    def test_other_write_patterns(self):
        for cmd in ("cp docs/a.md docs/b.md; echo status approved draft | tee docs/c.md",
                    "python -c \"open('docs/x.md','w').write('status: approved')\"",
                    "Set-Content -Path docs/x.md -Value 'status: approved'",
                    "perl -pi -e 's/draft/approved/ if /status/' docs/x.md"):
            self.assertTrue(self.blocked(cmd, "PowerShell" if cmd.startswith("Set") else "Bash"), cmd)


if __name__ == "__main__":
    unittest.main()
