"""Abnahmefaelle HOK-08: Startaufruf hooks/run-hook.sh (Bash), Wiring in hooks.json, Sitzungspruefung."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

from apptrellis_testlib import HOOKS_DIR, PLUGIN, REPO, ProjectCase, TempCase, write

BASH = shutil.which("bash")
REAL_PY = Path(sys.executable).as_posix()


def _is_wsl_launcher(path: str | None) -> bool:
    return bool(path) and "system32" in path.lower()


@unittest.skipIf(BASH is None or _is_wsl_launcher(BASH), "bash (Git Bash o.ä.) nicht verfügbar")
class RunHookTests(TempCase):
    def setUp(self):
        super().setUp()
        self.plug = self.tmp / "plugin dir"
        (self.plug / "hooks").mkdir(parents=True)
        (self.plug / "tools").mkdir()
        data = (HOOKS_DIR / "run-hook.sh").read_bytes()
        self.assertNotIn(b"\r", data, "run-hook.sh muss LF-Zeilenenden haben")
        (self.plug / "hooks" / "run-hook.sh").write_bytes(data)
        write(self.plug / "tools" / "ok.py", "import sys\nsys.exit(0)\n")
        write(self.plug / "tools" / "block.py", "import sys\nsys.stderr.write('Begründung des Hooks\\n')\nsys.exit(2)\n")
        write(self.plug / "tools" / "three.py", "import sys\nsys.exit(3)\n")
        write(self.plug / "tools" / "echo.py",
              "import sys\ndata = sys.stdin.buffer.read()\nsys.stdout.buffer.write(b'>' + data)\n"
              "sys.stderr.write('fehlerkanal\\n')\nsys.exit(0)\n")
        write(self.plug / "tools" / "hook_session_check.py", "print('session-skript')\n")
        self.fake = self.tmp / "fakebin"
        self.fake.mkdir()
        self.empty = self.tmp / "leer"
        self.empty.mkdir()

    def fake_cmd(self, name: str, body: str) -> None:
        p = self.fake / name
        p.write_bytes(("#!/bin/sh\n" + body + "\n").encode("utf-8"))
        os.chmod(p, 0o755)

    def run_sh(self, script: str, stdin: str = "", path: str | None = None, posix_path: bool = False, args=()):
        env = dict(os.environ)
        env["PYTHONUTF8"] = "1"
        if path is not None:
            env["PATH"] = path
        hook = self.plug / "hooks" / "run-hook.sh"
        arg0 = hook.as_posix() if posix_path else str(hook)
        p = subprocess.run([BASH, arg0, script, *args], input=stdin.encode("utf-8"), capture_output=True, env=env, timeout=60)
        return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")

    def real_wrapper(self, name: str, extra: str = "") -> None:
        self.fake_cmd(name, f'{extra}exec "{REAL_PY}" "$@"')

    # Fall 1: python3 startet, Exitcode wird durchgereicht
    def test_01_exit_codes_passed_through(self):
        self.real_wrapper("python3")
        for script, code in (("ok.py", 0), ("block.py", 2), ("three.py", 3)):
            rc, out, err = self.run_sh(script, path=str(self.fake))
            self.assertEqual(rc, code, script)
        self.assertIn("Begründung des Hooks", self.run_sh("block.py", path=str(self.fake))[2])

    def test_stdin_stdout_stderr_passed_through(self):
        self.real_wrapper("python3")
        rc, out, err = self.run_sh("echo.py", stdin='{"a": "ä"}', path=str(self.fake))
        self.assertEqual((rc, out, err.strip()), (0, '>{"a": "ä"}', "fehlerkanal"))

    def test_windows_and_posix_script_path(self):
        self.real_wrapper("python3")
        for posix in (False, True):
            self.assertEqual(self.run_sh("block.py", path=str(self.fake), posix_path=posix)[0], 2, posix)

    # Fall 2: nur py -3
    def test_02_only_py_launcher(self):
        self.fake_cmd("py", f'[ "$1" = "-3" ] || exit 7\nshift\nexec "{REAL_PY}" "$@"')
        rc, out, err = self.run_sh("block.py", path=str(self.fake))
        self.assertEqual(rc, 2)
        self.assertIn("Begründung des Hooks", err)
        self.assertEqual(self.run_sh("ok.py", path=str(self.fake))[0], 0)

    # Fall 3: Store-Platzhalter
    def test_03_store_placeholder_is_skipped(self):
        stub = 'echo "Python was not found; run without arguments to install from the Microsoft Store" >&2\nexit 49'
        self.fake_cmd("python3", stub)
        self.fake_cmd("python", stub)
        self.fake_cmd("py", f'shift\nexec "{REAL_PY}" "$@"')
        rc, out, err = self.run_sh("three.py", path=str(self.fake))
        self.assertEqual(rc, 3)

    def test_03b_next_candidate_after_failed_python3(self):
        self.fake_cmd("python3", "exit 49")
        self.real_wrapper("python")
        self.assertEqual(self.run_sh("three.py", path=str(self.fake))[0], 3)

    # Fall 4: nur Python 3.8
    def test_04_too_old_python_blocks(self):
        old = 'case "$1" in -c) exit 1;; esac\necho "lief mit altem Python" >&2\nexit 0'
        self.fake_cmd("python3", old)
        rc, out, err = self.run_sh("block.py", path=str(self.fake))
        self.assertEqual(rc, 2)
        self.assertIn("Python ab 3.10", err)
        self.assertNotIn("lief mit altem Python", err)
        self.assertIn("/apptrellis:setup", err)

    # Fall 5: kein Interpreter
    def test_05_no_interpreter_blocks(self):
        rc, out, err = self.run_sh("block.py", path=str(self.empty))
        self.assertEqual(rc, 2)
        self.assertIn("Python ab 3.10", err)
        self.assertIn("/apptrellis:setup", err)
        self.assertEqual(out, "")

    def test_05b_no_interpreter_session_start_is_notice(self):
        rc, out, err = self.run_sh("hook_session_check.py", path=str(self.empty))
        self.assertEqual(rc, 0)
        self.assertIn("Python ab 3.10", out)
        self.assertEqual(err, "")

    def test_05c_missing_argument(self):
        p = subprocess.run([BASH, str(self.plug / "hooks" / "run-hook.sh")], capture_output=True, timeout=30)
        self.assertEqual(p.returncode, 2)

    # Fall 6: Hook blockiert selbst, kein weiterer Interpreter
    def test_06_script_block_does_not_try_next_interpreter(self):
        marker = self.tmp / "marker"
        self.real_wrapper("python3")
        self.fake_cmd("python", f'case "$1" in -c) ;; *) echo x > "{marker.as_posix()}";; esac\nexec "{REAL_PY}" "$@"')
        self.assertEqual(self.run_sh("block.py", path=str(self.fake))[0], 2)
        self.assertFalse(marker.exists())

    def test_real_environment_end_to_end(self):
        """Mit dem tatsaechlichen PATH und einem echten Hook-Skript."""
        proj = self.tmp / "proj"
        write(proj / "apptrellis.yaml", "class: H\n")
        shutil.copytree(PLUGIN / "tools", self.plug / "tools", dirs_exist_ok=True)
        payload = json.dumps({"hook_event_name": "PreToolUse", "tool_name": "Write", "cwd": str(proj),
                              "tool_input": {"file_path": str(proj / "apptrellis.yaml"), "content": "x"}})
        hook = self.plug / "hooks" / "run-hook.sh"
        p = subprocess.run([BASH, str(hook), "hook_config_guard.py"], input=payload.encode("utf-8"),
                           capture_output=True, cwd=str(proj), timeout=60)
        self.assertEqual(p.returncode, 2, p.stderr.decode("utf-8", "replace"))
        self.assertIn("project_config.py", p.stderr.decode("utf-8", "replace"))


class HooksJsonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = json.loads((HOOKS_DIR / "hooks.json").read_text(encoding="utf-8"))

    def commands(self, event: str, matcher: str | None) -> list[str]:
        out = []
        for entry in self.cfg["hooks"][event]:
            if entry.get("matcher") == matcher:
                out += [h["command"] for h in entry["hooks"]]
        return out

    def scripts(self, cmds: list[str]) -> list[str]:
        pat = re.compile(r'^bash "\$\{CLAUDE_PLUGIN_ROOT\}/hooks/run-hook\.sh" (hook_[a-z_]+\.py)$')
        result = []
        for c in cmds:
            m = pat.match(c)
            self.assertIsNotNone(m, c)
            result.append(m.group(1))
        return result

    def test_top_level_key(self):
        self.assertEqual(list(self.cfg), ["hooks"])
        self.assertEqual(set(self.cfg["hooks"]), {"PreToolUse", "SessionStart"})

    def test_write_matcher(self):
        s = self.scripts(self.commands("PreToolUse", "Write|Edit|MultiEdit|NotebookEdit"))
        self.assertEqual(set(s), {"hook_design_gate.py", "hook_status_guard.py", "hook_config_guard.py",
                                  "hook_dependency_notice.py", "hook_block_rules.py"})

    def test_shell_matcher(self):
        s = self.scripts(self.commands("PreToolUse", "Bash|PowerShell"))
        self.assertEqual(set(s), {"hook_status_guard.py", "hook_config_guard.py", "hook_secret_scan.py",
                                  "hook_raw_guard.py", "hook_dependency_notice.py", "hook_block_rules.py"})

    def test_read_matcher(self):
        self.assertEqual(self.scripts(self.commands("PreToolUse", "Read")), ["hook_block_rules.py"])

    def test_session_start(self):
        entry = self.cfg["hooks"]["SessionStart"][0]
        self.assertEqual(self.scripts([h["command"] for h in entry["hooks"]]), ["hook_session_check.py"])

    def test_scripts_exist_with_backreference(self):
        names = set()
        for event in self.cfg["hooks"].values():
            for entry in event:
                names |= set(self.scripts([h["command"] for h in entry["hooks"]]))
        self.assertEqual(len(names), 8)
        for n in names:
            f = PLUGIN / "tools" / n
            self.assertTrue(f.is_file(), n)
            head = "\n".join(f.read_text(encoding="utf-8").splitlines()[:10])
            self.assertRegex(head, r"# spec: HOK-0[1-8]")

    def test_all_python_files_have_backreference(self):
        for n in ("hook_common.py", "document_status.py", "project_config.py", "approval.py"):
            head = "\n".join((PLUGIN / "tools" / n).read_text(encoding="utf-8").splitlines()[:10])
            self.assertRegex(head, r"# spec: TOL-(0[2-5]|11)")
        head = "\n".join((HOOKS_DIR / "run-hook.sh").read_text(encoding="utf-8").splitlines()[:10])
        self.assertIn("# spec: HOK-08", head)


class SessionCheckTests(ProjectCase):
    def test_session_start_silent_or_notice_exit_zero(self):
        from apptrellis_testlib import run_hook

        r = run_hook("hook_session_check.py", "", {}, self.root, event_name="SessionStart",
                     raw_stdin=json.dumps({"hook_event_name": "SessionStart", "cwd": str(self.root), "source": "startup"}))
        self.assertEqual(r.code, 0)
        self.assertEqual(r.err, "")

    def test_07_pyyaml_missing_reported_not_blocking(self):
        import hook_session_check as hsc

        with mock.patch("importlib.util.find_spec", return_value=None):
            probs = hsc.problems()
        self.assertEqual(len(probs), 1)
        self.assertIn("PyYAML", probs[0])
        with mock.patch("importlib.util.find_spec", return_value=None):
            reaction = hsc.evaluate(None)  # type: ignore[arg-type]
        self.assertEqual(reaction.kind, "notice")
        self.assertIn("pip install pyyaml", reaction.message)

    def test_old_python_reported(self):
        import hook_session_check as hsc

        with mock.patch.object(sys, "version_info", (3, 8, 0, "final", 0)):
            probs = hsc.problems()
        self.assertTrue(any("Python 3.8" in p and "3.10" in p for p in probs))

    def test_session_start_output_plain_text(self):
        import hook_common as hc
        import io

        import hook_session_check as hsc

        out = io.StringIO()
        payload = json.dumps({"hook_event_name": "SessionStart", "cwd": str(self.root)})
        with mock.patch("importlib.util.find_spec", return_value=None):
            code = hc.run(hsc.evaluate, fail_kind=hc.NOTICE, argv=[], stdin=io.StringIO(payload), stdout=out, stderr=io.StringIO())
        self.assertEqual(code, 0)
        self.assertTrue(out.getvalue().startswith("AppTrellis"))
        self.assertNotIn("{", out.getvalue())

    def test_lenient_without_event_data(self):
        from apptrellis_testlib import run_hook

        r = run_hook("hook_session_check.py", "", {}, self.root, raw_stdin="")
        self.assertEqual(r.code, 0)


if __name__ == "__main__":
    unittest.main()
