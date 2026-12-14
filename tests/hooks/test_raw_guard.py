"""Abnahmefaelle HOK-05 (hook_raw_guard.py)."""
from __future__ import annotations

import unittest

from apptrellis_testlib import ProjectCase, git, git_available, write

S = "hook_raw_guard.py"


@unittest.skipUnless(git_available(), "git nicht verfügbar")
class RawGuardTests(ProjectCase):
    def setUp(self):
        super().setUp()
        git(self.root, "init", "-q", "-b", "main")
        write(self.root / "raw/kunden.csv", "name;ort\nEcht Person;Ort\n")
        write(self.root / "README.md", "# t\n")
        write(self.root / ".gitignore", "")
        git(self.root, "add", "README.md", ".gitignore", "apptrellis.yaml")
        git(self.root, "commit", "-q", "-m", "init")

    def ignore_raw(self):
        write(self.root / ".gitignore", "raw/\n")

    def sh(self, cmd: str, tool: str = "Bash"):
        return self.shell(S, cmd, tool)

    def test_01_add_blocked_even_without_ignore(self):
        r = self.sh("git add raw/kunden.csv")
        self.assertEqual(r.code, 2)
        self.assertIn("raw/kunden.csv", r.err)
        self.assertIn("anonymisierte Fassungen", r.err)

    def test_02_force_add(self):
        self.ignore_raw()
        self.assertEqual(self.sh("git add -f raw/kunden.csv").code, 2)
        self.assertEqual(self.sh("git add --force raw/kunden.csv").code, 2)

    def test_03_add_dir(self):
        self.assertEqual(self.sh("git add raw/").code, 2)
        self.assertEqual(self.sh("git add raw").code, 2)
        self.assertEqual(self.sh("git add raw/*").code, 2)

    def test_04_windows_notation(self):
        self.assertEqual(self.sh('git add "raw\\kunden.csv"').code, 2)

    def test_05_dotdot(self):
        self.assertEqual(self.sh("git add ./docs/../raw/kunden.csv").code, 2)

    def test_06_add_all_with_ignored_raw(self):
        self.ignore_raw()
        r = self.sh("git add -A")
        self.assertEqual((r.code, r.out, r.err), (0, "", ""))

    def test_07_force_with_dot(self):
        self.ignore_raw()
        self.assertEqual(self.sh("git add -f .").code, 2)
        self.assertEqual(self.sh("git add -fA").code, 2)
        self.assertEqual(self.sh("git add --force --all").code, 2)

    def test_08_commit_with_staged_raw(self):
        git(self.root, "add", "-f", "raw/kunden.csv")
        r = self.sh('git commit -m "x"')
        self.assertEqual(r.code, 2)
        self.assertIn("raw/kunden.csv", r.err)

    def test_09_attachments_allowed(self):
        write(self.root / "docs/01-functional/attachments/kunden-anon.csv", "a;b\n")
        self.ignore_raw()
        self.assertEqual(self.sh("git add docs/01-functional/attachments/kunden-anon.csv").code, 0)

    def test_10_other_raw_folder(self):
        write(self.root / "src/raw/x.py", "x = 1\n")
        self.ignore_raw()
        self.assertEqual(self.sh("git add src/raw/x.py").code, 0)

    def test_11_not_ignored_notice(self):
        r = self.sh("git status")
        self.assertEqual(r.code, 0)
        self.assertIn("gitignore", r.out)
        self.ignore_raw()
        r = self.sh("git status")
        self.assertEqual((r.code, r.out), (0, ""))

    def test_12_commit_am_tracked_raw(self):
        git(self.root, "add", "-f", "raw/kunden.csv")
        git(self.root, "commit", "-q", "--no-verify", "-m", "versehentlich")
        write(self.root / "raw/kunden.csv", "geändert\n")
        r = self.sh('git commit -am "x"')
        self.assertEqual(r.code, 2)

    def test_13_copy_notice(self):
        self.ignore_raw()
        r = self.sh("cp raw/kunden.csv docs/kunden.csv")
        self.assertEqual(r.code, 0)
        self.assertIn("raw/", r.out)
        r = self.sh("cp raw/kunden.csv docs/01-functional/attachments/kunden.csv")
        self.assertEqual((r.code, r.out), (0, ""))
        r = self.sh("cp docs/a.csv raw/a.csv")
        self.assertEqual((r.code, r.out), (0, ""))

    def test_14_powershell(self):
        self.assertEqual(self.sh("git add raw\\kunden.csv", "PowerShell").code, 2)
        r = self.sh("Copy-Item raw\\kunden.csv docs\\kunden.csv", "PowerShell")
        self.assertEqual(r.code, 0)
        self.assertIn("raw/", r.out)

    def test_15_no_git(self):
        r = self.sh("ls raw/")
        self.assertEqual((r.code, r.out, r.err), (0, "", ""))

    def test_git_C_and_chained(self):
        self.assertEqual(self.sh("git -C . add raw/kunden.csv").code, 2)
        self.assertEqual(self.sh("cd /tmp && git add raw/kunden.csv").code, 2)

    def test_update_index_and_stage(self):
        self.assertEqual(self.sh("git update-index --add raw/kunden.csv").code, 2)
        self.assertEqual(self.sh("git stage raw/kunden.csv").code, 2)

    def test_no_project_allowed(self):
        (self.root / "apptrellis.yaml").unlink()
        self.assertEqual(self.sh("git add raw/kunden.csv").code, 0)


if __name__ == "__main__":
    unittest.main()
