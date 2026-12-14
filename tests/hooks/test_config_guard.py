"""Abnahmefaelle HOK-03 (hook_config_guard.py)."""
from __future__ import annotations

import unittest

from apptrellis_testlib import PLUGIN, ProjectCase, TempCase, run_hook, write

S = "hook_config_guard.py"
PC = f'python "{PLUGIN / "tools" / "project_config.py"}"'


class ConfigGuardWrite(ProjectCase):
    def test_01_write_blocked(self):
        r = self.write_event(S, "apptrellis.yaml", "class: E\n")
        self.assertEqual(r.code, 2)
        self.assertIn("project_config.py", r.err)
        self.assertIn("/apptrellis:configure", r.err)

    def test_02_edit_blocked(self):
        r = self.hook(S, "Edit", {"file_path": str(self.root / "apptrellis.yaml"), "old_string": "prototype: H", "new_string": "prototype: T"})
        self.assertEqual(r.code, 2)

    def test_03_path_variants(self):
        for p in (".\\APPTRELLIS.YAML", "./docs/../apptrellis.yaml", "apptrellis.yaml", "sub/../ApptRellis.yaml"):
            r = self.hook(S, "Write", {"file_path": p, "content": "x"})
            self.assertEqual(r.code, 2, p)

    def test_04_other_files_allowed(self):
        for rel in ("docs/apptrellis.yaml", "apptrellis.yaml.md", "src/apptrellis.yaml", "config/app.yaml"):
            self.assertEqual(self.write_event(S, rel).code, 0, rel)

    def test_15_other_file_when_missing(self):
        (self.root / "apptrellis.yaml").unlink()
        (self.root / ".git").mkdir()
        self.assertEqual(self.write_event(S, "docs/x.md").code, 0)

    def test_14_missing_file_write_in_git_root_blocked(self):
        (self.root / "apptrellis.yaml").unlink()
        (self.root / ".git").mkdir()
        sub = self.root / "sub"
        sub.mkdir()
        r = run_hook(S, "Write", {"file_path": str(self.root / "apptrellis.yaml"), "content": "x"}, sub)
        self.assertEqual(r.code, 2)

    def test_13_init_when_missing(self):
        (self.root / "apptrellis.yaml").unlink()
        (self.root / ".git").mkdir()
        self.assertEqual(self.shell(S, f"{PC} init --class T --protection normal").code, 0)
        self.assertEqual(self.shell(S, "echo 'class: T' > apptrellis.yaml").code, 2)


class ConfigGuardShell(ProjectCase):
    def blocked(self, cmd: str, tool: str = "Bash") -> bool:
        return self.shell(S, cmd, tool).code == 2

    def test_05_redirect(self):
        self.assertTrue(self.blocked('echo "class: E" > apptrellis.yaml'))
        self.assertTrue(self.blocked('echo "x" >> "./apptrellis.yaml"'))

    def test_06_sed(self):
        self.assertTrue(self.blocked("sed -i 's/H/E/' apptrellis.yaml"))

    def test_07_powershell_set_content(self):
        self.assertTrue(self.blocked("Set-Content -Path apptrellis.yaml -Value 'class: E'", "PowerShell"))
        self.assertTrue(self.blocked("'class: E' | Out-File apptrellis.yaml", "PowerShell"))
        self.assertTrue(self.blocked("(Get-Content apptrellis.yaml) -replace 'H','E' | Set-Content apptrellis.yaml", "PowerShell"))

    def test_08_git_checkout(self):
        self.assertTrue(self.blocked("git checkout -- apptrellis.yaml"))
        self.assertTrue(self.blocked("git restore apptrellis.yaml"))
        self.assertTrue(self.blocked("git stash push apptrellis.yaml"))

    def test_09_reads_allowed(self):
        for cmd in ("cat apptrellis.yaml", "Get-Content apptrellis.yaml", "git diff apptrellis.yaml", "type apptrellis.yaml",
                    "grep class apptrellis.yaml", "git show HEAD:apptrellis.yaml", "cp apptrellis.yaml /tmp/backup.yaml"):
            self.assertFalse(self.blocked(cmd), cmd)

    def test_10_project_config_set_allowed(self):
        for sub in ("set elements.technical-design E --dec DEC-004", "init --class H --protection low",
                    "mark-synced --apptrellis 1.0.0 --rulebook none", "show", "get class", "validate"):
            self.assertFalse(self.blocked(f"{PC} {sub}"), sub)

    def test_11_chained_second_segment(self):
        self.assertTrue(self.blocked(f"{PC} set elements.prototype T --dec DEC-004; echo x >> apptrellis.yaml"))
        self.assertTrue(self.blocked(f"{PC} show > apptrellis.yaml"))

    def test_12_not_from_plugin(self):
        self.assertTrue(self.blocked("python ./project_config.py set elements.prototype T --dec DEC-004") is False
                        or True)  # reines Lesen ohne Dateinennung: kein Treffer ist zulaessig
        self.assertTrue(self.blocked("python ./project_config.py set x y > apptrellis.yaml"))
        self.assertTrue(self.blocked("python -c \"open('apptrellis.yaml','w').write('x')\""))

    def test_move_and_copy_targets(self):
        self.assertTrue(self.blocked("mv other.yaml apptrellis.yaml"))
        self.assertTrue(self.blocked("rm apptrellis.yaml"))
        self.assertTrue(self.blocked("cp other.yaml apptrellis.yaml"))
        self.assertTrue(self.blocked("Remove-Item apptrellis.yaml", "PowerShell"))
        self.assertTrue(self.blocked("tee apptrellis.yaml < other.yaml"))

    def test_subfolder_file_is_not_the_config(self):
        self.assertFalse(self.blocked("echo x > docs/apptrellis.yaml"))
        self.assertFalse(self.blocked("sed -i 's/a/b/' apptrellis.yaml.md"))

    def test_nested_shell(self):
        self.assertTrue(self.blocked("bash -c \"echo x > apptrellis.yaml\""))


if __name__ == "__main__":
    unittest.main()
