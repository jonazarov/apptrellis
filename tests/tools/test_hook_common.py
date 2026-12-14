"""Abnahmefaelle TOL-05 (hook_common.py)."""
from __future__ import annotations

import io
import json
import os
import unittest
from pathlib import Path

from apptrellis_testlib import PLUGIN, TempCase, make_dir_link, run_hook, write

import hook_common as hc


def segs(text: str, shell: str = "bash"):
    return [s for s in hc.split_command(text, shell)]


def lines(text: str, shell: str = "bash") -> list[str]:
    return [" ".join(s.words) for s in segs(text, shell)]


class SplitCommandTests(unittest.TestCase):
    def test_01_four_segments(self):
        self.assertEqual(lines("a && b; c | d"), ["a", "b", "c", "d"])

    def test_02_quoted_separator(self):
        self.assertEqual(len(segs("echo 'a;b'")), 1)
        self.assertEqual(len(segs('echo "a && b | c"')), 1)

    def test_03_bash_c_nested(self):
        s = segs('bash -c "git tag v1; ls"')
        texts = [" ".join(x.words) for x in s]
        self.assertIn("git tag v1", texts)
        self.assertIn("ls", texts)
        self.assertTrue(s[0].nested)

    def test_04_powershell_command(self):
        texts = lines('powershell -Command "git tag v1"')
        self.assertIn("git tag v1", texts)
        self.assertIn("git tag v1", lines("pwsh -c 'git tag v1'"))
        self.assertIn("git tag v1", lines('cmd /c "git tag v1"'))
        self.assertIn("git tag v1", lines("eval 'git tag v1'"))

    def test_05_env_assignment_git_dir(self):
        s = segs("FOO=1 git -C sub tag v1")[0]
        self.assertEqual((s.program, s.git_dir, s.git_sub), ("git", "sub", "tag"))
        self.assertEqual(s.git_args, ["v1"])
        s = segs("sudo env X=1 git status")[0]
        self.assertEqual((s.program, s.git_sub), ("git", "status"))

    def test_06_git_config_and_quoted_arg(self):
        s = segs('git -c core.x=1 commit -m "a b"')[0]
        self.assertEqual(s.git_sub, "commit")
        self.assertEqual(s.git_config, ["core.x=1"])
        self.assertIn("a b", s.git_args)

    def test_07_powershell_quotes_and_backtick(self):
        s = segs('Write-Output "a`"b; c"; git status', "powershell")
        self.assertEqual(len(s), 2)
        self.assertEqual(s[0].args, ['a"b; c'])
        self.assertEqual(s[1].program, "git")
        s = segs("Write-Output 'it''s; ok'; ls", "powershell")
        self.assertEqual(s[0].args, ["it's; ok"])
        s = segs("& git tag v1", "powershell")
        self.assertEqual((s[0].program, s[0].git_sub), ("git", "tag"))

    def test_redirects_and_windows_backslash(self):
        s = segs('echo "status: approved" >> docs/x.md')[0]
        self.assertEqual(s.redirects, ["docs/x.md"])
        self.assertEqual(s.args, ["status: approved"])
        s = segs("echo hi 2>&1 > out.txt")[0]
        self.assertEqual(s.redirects, ["out.txt"])
        self.assertEqual(segs("git add raw\\kunden.csv")[0].args, ["add", "raw\\kunden.csv"])
        self.assertEqual(segs('git add "raw\\kunden.csv"')[0].args, ["add", "raw\\kunden.csv"])

    def test_command_substitution_and_subshell(self):
        self.assertIn("git tag v1", lines("echo $(git tag v1)"))
        self.assertIn("git tag v1", lines('echo "$(git tag v1)"'))
        self.assertIn("git tag v1", lines("(git tag v1)"))
        self.assertIn("git tag v1", lines("ForEach-Object { git tag v1 }", "powershell"))

    def test_pipeline_groups(self):
        s = segs("echo a | tee b; echo c")
        self.assertEqual(s[0].group, s[1].group)
        self.assertNotEqual(s[1].group, s[2].group)

    def test_newline_and_comment(self):
        self.assertEqual(lines("a\nb # c\nd"), ["a", "b", "d"])


class PathTests(TempCase):
    def setUp(self):
        super().setUp()
        self.root = self.tmp / "p"
        write(self.root / "apptrellis.yaml", "class: H\n")
        (self.root / "src").mkdir()

    def test_08_variants_same_path(self):
        for p in ("SRC\\App\\..\\x.py", "./src//x.py", "src/x.py", "SRC/X.PY", "docs/../src/x.py"):
            n = hc.normalize_path(p, self.root, case_insensitive=True)
            self.assertEqual(n.relative, "src/x.py", p)

    def test_case_sensitive_keeps_case(self):
        n = hc.normalize_path("Neu/X.py", self.root, case_insensitive=False)
        self.assertEqual(n.relative, "Neu/X.py")

    def test_09_symlink(self):
        link = self.root / "alias"
        if not make_dir_link(link, self.root / "src"):
            self.skipTest("Verknüpfungen nicht verfügbar")
        n = hc.normalize_path("alias/x.py", self.root, case_insensitive=False)
        self.assertEqual(n.relative, "src/x.py")

    def test_10_outside_root(self):
        n = hc.normalize_path(self.tmp / "other" / "x.py", self.root)
        self.assertIsNone(n.relative)
        self.assertEqual(hc.normalize_path(self.root, self.root).relative, "")

    def test_relative_to_cwd(self):
        (self.root / "sub").mkdir()
        n = hc.normalize_path("../src/x.py", self.root, cwd=self.root / "sub", case_insensitive=False)
        self.assertEqual(n.relative, "src/x.py")

    def test_12_find_project_root(self):
        sub = self.root / "a" / "b"
        sub.mkdir(parents=True)
        self.assertEqual(hc.find_project_root(sub), self.root)
        self.assertIsNone(hc.find_project_root(self.tmp))

    def test_git_root(self):
        (self.root / ".git").mkdir()
        self.assertEqual(hc.find_git_root(self.root / "src"), self.root)

    @unittest.skipUnless(os.name == "nt", "nur Windows")
    def test_git_bash_drive_path(self):
        drive = self.root.drive[0].lower()
        posix = "/" + drive + "/" + self.root.as_posix().split(":", 1)[1].lstrip("/") + "/src/x.py"
        self.assertEqual(hc.normalize_path(posix, self.root).relative, "src/x.py")


class PluginCallTests(TempCase):
    def test_13_plugin_tool_call(self):
        plugin = self.tmp / "plugin dir"
        (plugin / "tools").mkdir(parents=True)
        good = f'python "{plugin}/tools/set_status.py" docs/x.md approved'
        s = segs(good)[0]
        self.assertTrue(hc.is_plugin_tool_call(s, plugin, "set_status.py", cwd=self.tmp))
        for interp in ("python3", "py -3", "python.exe"):
            s = segs(f'{interp} "{plugin}/tools/set_status.py" x')[0]
            self.assertTrue(hc.is_plugin_tool_call(s, plugin, "set_status.py", cwd=self.tmp), interp)
        s = segs("python ./set_status.py docs/x.md approved")[0]
        self.assertFalse(hc.is_plugin_tool_call(s, plugin, "set_status.py", cwd=self.tmp))
        s = segs(f'python "{plugin}/tools/other.py" x')[0]
        self.assertFalse(hc.is_plugin_tool_call(s, plugin, "set_status.py", cwd=self.tmp))
        s = segs(f'python -c "x" "{plugin}/tools/set_status.py"')[0]
        self.assertFalse(hc.is_plugin_tool_call(s, plugin, "set_status.py", cwd=self.tmp))
        s = segs(f'cat "{plugin}/tools/set_status.py"')[0]
        self.assertFalse(hc.is_plugin_tool_call(s, plugin, "set_status.py", cwd=self.tmp))

    def test_relative_script_resolved_against_cwd(self):
        plugin = self.tmp / "pl"
        (plugin / "tools").mkdir(parents=True)
        s = segs("python tools/set_status.py x")[0]
        self.assertTrue(hc.is_plugin_tool_call(s, plugin, "set_status.py", cwd=plugin))
        self.assertFalse(hc.is_plugin_tool_call(s, plugin, "set_status.py", cwd=self.tmp))


class SecretPatternTests(unittest.TestCase):
    def test_patterns(self):
        for name in (".env", "config/.ENV.local", "a/b/key.pem", "id_rsa", "id_ed25519.bak", "secrets.yaml",
                     "prod.tfvars", ".npmrc", "x/.kube/config", ".aws/credentials", "service-account-prod.json",
                     "Server.KEY", "credentials", "kubeconfig"):
            self.assertTrue(hc.is_secret_file(name), name)
        for name in (".env.example", "id_rsa.pub", "a.env.sample", "x.template", "config.dist", "readme.md",
                     "credentials.md", "src/environment.py"):
            self.assertFalse(hc.is_secret_file(name), name)
        patterns, exceptions = hc.secret_file_patterns()
        self.assertIn(".env", patterns)
        self.assertIn("*.example", exceptions)


class GitTests(TempCase):
    def test_14_errors_become_giterror(self):
        with self.assertRaises(hc.GitError):
            hc.git(["status"], self.tmp / "gibtsnicht")

    def test_timeout(self):
        import subprocess
        from unittest import mock

        with mock.patch.object(subprocess, "run", side_effect=subprocess.TimeoutExpired("git", 5)):
            with self.assertRaises(hc.GitError):
                hc.git(["status"], self.tmp)

    def test_missing_git(self):
        import subprocess
        from unittest import mock

        with mock.patch.object(subprocess, "run", side_effect=FileNotFoundError()):
            with self.assertRaises(hc.GitError):
                hc.git(["status"], self.tmp)


class AdapterTests(TempCase):
    def run_evaluate(self, evaluate, payload, fail_kind=hc.BLOCK):
        out, err = io.StringIO(), io.StringIO()
        code = hc.run(evaluate, fail_kind=fail_kind, argv=[], stdin=io.StringIO(payload), stdout=out, stderr=err)
        return code, out.getvalue(), err.getvalue()

    def event_json(self, **kw):
        base = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "ls"}, "cwd": str(self.tmp)}
        base.update(kw)
        return json.dumps(base)

    def test_15_block_ask_notice_allow(self):
        code, out, err = self.run_evaluate(lambda e: hc.block("Grund"), self.event_json())
        self.assertEqual((code, out, err.strip()), (2, "", "Grund"))
        code, out, err = self.run_evaluate(lambda e: hc.ask("Frage"), self.event_json())
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["hookSpecificOutput"]["permissionDecision"], "ask")
        code, out, err = self.run_evaluate(lambda e: hc.notice("Hinweis"), self.event_json())
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["hookSpecificOutput"]["additionalContext"], "Hinweis")
        self.assertEqual(self.run_evaluate(lambda e: hc.allow(), self.event_json()), (0, "", ""))

    def test_session_notice_is_plain_text(self):
        payload = json.dumps({"hook_event_name": "SessionStart", "cwd": str(self.tmp)})
        code, out, err = self.run_evaluate(lambda e: hc.notice("Hallo"), payload)
        self.assertEqual((code, out.strip()), (0, "Hallo"))

    def test_11_unreadable_input_fails_safe(self):
        code, out, err = self.run_evaluate(lambda e: hc.allow(), "kein json")
        self.assertEqual(code, 2)
        self.assertIn("JSONDecodeError", err)
        code, out, err = self.run_evaluate(lambda e: hc.allow(), "kein json", fail_kind=hc.NOTICE)
        self.assertEqual(code, 0)
        self.assertIn("nicht gepr", out)

    def test_evaluate_exception_fails_safe(self):
        def boom(event):
            raise RuntimeError("kaputt")

        code, out, err = self.run_evaluate(boom, self.event_json())
        self.assertEqual(code, 2)
        self.assertIn("kaputt", err)
        code, out, err = self.run_evaluate(boom, self.event_json(), fail_kind=hc.NOTICE)
        self.assertEqual(code, 0)

    def test_parse_event_tools(self):
        e = hc.parse_event({"tool_name": "Edit", "cwd": "/x", "tool_input": {"file_path": "a", "old_string": "o", "new_string": "n", "replace_all": True}})
        self.assertEqual((e.kind, e.paths, e.old_text, e.new_text, e.replace_all), ("write", ["a"], "o", "n", True))
        e = hc.parse_event({"tool_name": "MultiEdit", "cwd": "/x", "tool_input": {"file_path": "a", "edits": [{"old_string": "1", "new_string": "2"}, {"old_string": "3", "new_string": "4"}]}})
        self.assertEqual(len(e.edits), 2)
        self.assertEqual(hc.apply_edits("1 3", e), "2 4")
        self.assertIsNone(hc.apply_edits("nichts", e))
        e = hc.parse_event({"tool_name": "PowerShell", "cwd": "/x", "tool_input": {"command": "ls"}})
        self.assertEqual((e.kind, e.shell, e.command), ("shell", "powershell", "ls"))
        e = hc.parse_event({"tool_name": "Read", "cwd": "/x", "tool_input": {"file_path": "a"}})
        self.assertEqual((e.kind, e.paths), ("read", ["a"]))
        e = hc.parse_event({"tool_name": "Glob", "cwd": "/x", "tool_input": {}})
        self.assertEqual(e.kind, "other")
        with self.assertRaises(ValueError):
            hc.parse_event({}, platform="codex")

    def test_output_is_utf8_via_subprocess(self):
        write(self.tmp / "apptrellis.yaml", "class: H\n")
        r = run_hook("hook_config_guard.py", "Write", {"file_path": str(self.tmp / "apptrellis.yaml"), "content": "x"}, self.tmp)
        self.assertEqual(r.code, 2)
        self.assertIn("`/apptrellis:configure`", r.err)
        self.assertIn("Änderungen", r.err)


if __name__ == "__main__":
    unittest.main()
