"""Abnahmefaelle HOK-04 (hook_secret_scan.py). Testwerte sind erfundene Muster ohne Gueltigkeit."""
from __future__ import annotations

import unittest

from apptrellis_testlib import ProjectCase, git, git_available, run_hook, write

S = "hook_secret_scan.py"


@unittest.skipUnless(git_available(), "git nicht verfügbar")
class SecretScanTests(ProjectCase):
    def setUp(self):
        super().setUp()
        git(self.root, "init", "-q", "-b", "main")
        write(self.root / "README.md", "# t\n")
        git(self.root, "add", "README.md")
        git(self.root, "commit", "-q", "-m", "init")

    def stage(self, rel: str, content: bytes | str) -> None:
        write(self.root / rel, content)
        git(self.root, "add", rel)

    def commit(self, cmd: str = 'git commit -m "x"', tool: str = "Bash", cwd=None):
        return self.shell(S, cmd, tool, cwd)

    def assertBlocked(self, r, *needles: str):
        self.assertEqual(r.code, 2, r.err)
        for n in needles:
            self.assertIn(n, r.err)

    def test_01_private_key(self):
        self.stage("k.txt", "-----BEGIN RSA PRIVATE KEY-----\nMIIBOgIBAAJBAKj34GkxFhD90vcNLYLInFEX6Ppy1tPf9Cnzj4p4WGeKLs1Pt8Qu\n-----END RSA PRIVATE KEY-----\n")
        r = self.commit()
        self.assertBlocked(r, "k.txt:1", "privater Schlüssel")
        self.assertNotIn("MIIBOg", r.err)

    def test_02_github_token(self):
        token = "ghp_" + "Ab3dE6gH9jK2mN5pQ8sT1vW4yZ7bC0eF3hJ6"[:36]
        self.assertEqual(len(token), 40)
        self.stage("t.py", f'T = "{token}"\n')
        r = self.commit()
        self.assertBlocked(r, "t.py:1", "GitHub")
        self.assertNotIn(token, r.err)

    def test_03_password_assignment(self):
        self.stage("c.py", 'password = "Abcdef123456"\n')
        self.assertBlocked(self.commit(), "c.py:1")
        self.stage("c.json", '{"db_password": "Zq9xK3mT7vB2"}\n')
        self.assertBlocked(self.commit(), "c.json:1")

    def test_04_env_reference(self):
        self.stage("c.py", 'password = os.environ["DB_PASSWORD"]\ntoken = process.env.API_TOKEN_VALUE\n')
        self.assertEqual(self.commit().code, 0)

    def test_05_placeholders(self):
        self.stage("c.yaml", "password: <hier-eintragen>\ntoken=${TOKEN}\napi_key: changeme-please\nsecret: xxxxxxxxxx\n")
        r = self.commit()
        self.assertEqual((r.code, r.err), (0, ""))

    def test_06_secret_file(self):
        self.stage(".env", "A=1\n")
        r = self.commit()
        self.assertBlocked(r, ".env", "Secret-Datei")

    def test_07_env_example(self):
        self.stage(".env.example", "DB_PASSWORD=<hier-eintragen>\n")
        self.assertEqual(self.commit().code, 0)

    def test_08_url_credentials(self):
        self.stage("u.txt", "url = https://user:geheim123@host/x\n")
        self.assertBlocked(self.commit(), "u.txt:1", "Adresse")

    def test_09_removed_line_allowed(self):
        self.stage("c.py", 'password = "Abcdef123456"\n')
        git(self.root, "commit", "-q", "--no-verify", "-m", "alt")
        self.stage("c.py", "# bereinigt\n")
        self.assertEqual(self.commit().code, 0)

    def test_10_commit_am(self):
        write(self.root / "c.py", "x = 1\n")
        git(self.root, "add", "c.py")
        git(self.root, "commit", "-q", "-m", "c")
        write(self.root / "c.py", 'password = "Abcdef123456"\n')
        self.assertBlocked(self.commit('git commit -am "x"'), "c.py")

    def test_11_without_a_unstaged_allowed(self):
        write(self.root / "README.md", 'password = "Abcdef123456"\n')
        self.assertEqual(self.commit('git commit -m "x"').code, 0)

    def test_12_dash_C(self):
        sub = self.root / "sub"
        sub.mkdir()
        git(sub, "init", "-q", "-b", "main")
        write(sub / "s.py", 'token = "Abcdef123456789"\n')
        git(sub, "add", "s.py")
        self.assertBlocked(self.commit('git -C sub commit -m x'), "s.py")

    def test_13_add_and_commit_chained(self):
        write(self.root / "s.py", 'password = "Abcdef123456"\n')
        r = self.commit("git add . && git commit -m x")
        self.assertBlocked(r, "stagen")

    def test_14_allow_marker(self):
        self.stage("t.py", 'password = "Abcdef123456"  # apptrellis:allow-secret\n')
        r = self.commit()
        self.assertEqual(r.code, 0)
        self.assertIn("1 Zeile", r.out)

    def test_15_binary(self):
        self.stage("b.bin", b"\x00\x01\x02password = \"Abcdef123456\"\x00")
        r = self.commit()
        self.assertEqual(r.code, 0)
        self.assertIn("Binärdatei", r.out)

    def test_16_no_commit_no_check(self):
        self.stage("c.py", 'password = "Abcdef123456"\n')
        for cmd in ("git status", "git log", "git add c.py", "git commit-tree x"):
            self.assertEqual(self.commit(cmd).code, 0, cmd)

    def test_17_powershell(self):
        self.stage("c.py", 'password = "Abcdef123456"\n')
        self.assertBlocked(self.commit('git commit -m "x"', "PowerShell"), "c.py")

    def test_18_git_missing(self):
        self.stage("c.py", 'password = "Abcdef123456"\n')
        r = run_hook(S, "Bash", {"command": 'git commit -m "x"'}, self.root, env={"PATH": str(self.tmp)})
        self.assertEqual(r.code, 0)
        self.assertIn("nicht auf Secrets geprüft", r.out)

    def test_not_a_repo(self):
        plain = self.tmp / "norepo"
        write(plain / "apptrellis.yaml", "class: H\n")
        r = run_hook(S, "Bash", {"command": 'git commit -m "x"'}, plain)
        self.assertEqual(r.code, 0)
        self.assertIn("nicht", r.out)

    def test_provider_patterns(self):
        for line in ("key = AKIAABCDEFGHIJKLMNOP", "t = xoxb-123456789012-abcdefghij", "k = sk-" + "a1B2c3D4e5F6g7H8i9J0k1",
                     "j = eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.abc123def456ghi"):
            self.stage("p.txt", line + "\n")
            self.assertBlocked(self.commit(), "p.txt:1")
        self.stage("p.txt", "key = AKIAIOSFODNN7EXAMPLE\n")
        self.assertEqual(self.commit().code, 0)

    def test_line_number_in_new_file(self):
        self.stage("c.py", 'a = 1\nb = 2\npassword = "Abcdef123456"\n')
        self.assertBlocked(self.commit(), "c.py:3")


if __name__ == "__main__":
    unittest.main()
