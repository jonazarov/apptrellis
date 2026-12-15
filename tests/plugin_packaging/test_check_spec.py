# spec: PKG-03
"""Tests fuer scripts/check_spec.py (Abnahmefaelle 1 bis 22 aus PKG-03).

Lauf: ``python -m unittest discover -s tests``
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "check_spec.py"
_spec = importlib.util.spec_from_file_location("check_spec", SCRIPT)
assert _spec and _spec.loader
check_spec = importlib.util.module_from_spec(_spec)
sys.modules["check_spec"] = check_spec
_spec.loader.exec_module(check_spec)

GIT = shutil.which("git")

HEAD = "---\nstatus: approved\nversion: 1.0.0\ndate: 2026-12-14\n---\n\n# {id}\n"

CHANGELOG = """<!-- spec: PKG-04 -->
# Changelog

## Unveröffentlicht

* Nichts.

## 0.1.0 – 2026-12-14

### Änderungen

* Erste Version.

### Nachholen in bestehenden Projekten

* Nichts.
"""

TRACE_HEAD = (
    "# Rückverfolgung\n\n"
    "| Konzept-Abschnitt | Bestandteil | Datei in `plugin/` | Eval |\n"
    "|---|---|---|---|\n"
)


def row(spec_id: str, files: str, evals: str | None = None) -> str:
    ev = f"`evals/{spec_id}/**`" if evals is None else evals
    return f"| (nur KI-Umsetzung) | {spec_id} | {files} | {ev} |\n"


class Sample:
    """Kleines Beispielrepo in einem temporaeren Ordner (mit Leerzeichen im Namen)."""

    def __init__(self, newline: str = "\n") -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="check spec ")
        self.root = Path(self._tmp.name)
        self.newline = newline
        self.rows: list[str] = []
        self.write_spec("tools", "TOL-01", "a")
        self.write_spec("commands", "CMD-01", "x")
        self.write_spec("packaging", "PKG-01", "plugin-manifest")
        self.write_spec("packaging", "PKG-04", "versioning-changelog")
        self.rows += [
            row("TOL-01", "`tools/a.py`"),
            row("CMD-01", "`skills/x/SKILL.md`"),
            row("PKG-01", "`.claude-plugin/plugin.json`"),
            row("PKG-04", "`CHANGELOG.md, .claude-plugin/plugin.json (version)`"),
        ]
        for spec_id in ("TOL-01", "CMD-01", "PKG-01", "PKG-04"):
            self.write(f"plugin/evals/{spec_id}/case.md", "Fall\n")
        self.write("plugin/tools/a.py", "#!/usr/bin/env python3\n# spec: TOL-01\nprint('a')\n")
        self.write("plugin/skills/x/SKILL.md", "---\nname: x\ndescription: x\n---\n<!-- spec: CMD-01 -->\n# x\n")
        self.write("plugin/.claude-plugin/plugin.json", json.dumps({"name": "apptrellis", "version": "0.1.0"}))
        self.write("plugin/CHANGELOG.md", CHANGELOG)
        self.write(
            ".claude-plugin/marketplace.json",
            json.dumps({"name": "apptrellis", "owner": {"name": "o"}, "plugins": [{"name": "apptrellis", "source": "./plugin"}]}),
        )
        self.write_trace()

    def close(self) -> None:
        self._tmp.cleanup()

    def write(self, rel: str, text: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.replace("\n", self.newline).encode("utf-8"))

    def write_spec(self, folder: str, spec_id: str, name: str, head: str | None = None) -> None:
        self.write(f"spec/components/{folder}/{spec_id}-{name}.md", (head or HEAD).format(id=spec_id))

    def write_trace(self) -> None:
        self.write("spec/traceability.md", TRACE_HEAD + "".join(self.rows))

    def replace_row(self, spec_id: str, new_row: str) -> None:
        self.rows = [new_row if f"| {spec_id} |" in r else r for r in self.rows]
        self.write_trace()

    def run(self, *args: str) -> tuple[int, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = check_spec.main(["--root", str(self.root), *args])
            except SystemExit as exc:  # argparse
                code = int(exc.code or 0)
        return code, out.getvalue()

    def codes(self, *args: str) -> tuple[int, set[str], dict]:
        code, text = self.run("--format", "json", *args)
        data = json.loads(text) if text.strip() else {"findings": [], "warnings": []}
        found = {f["code"] for f in data["findings"]} | {w["code"] for w in data["warnings"]}
        return code, found, data

    def git(self, *args: str) -> None:
        subprocess.run(
            ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *args],
            cwd=self.root, check=True, capture_output=True,
        )


class CheckSpecTest(unittest.TestCase):
    def setUp(self) -> None:
        self.s = Sample()
        self.addCleanup(self.s.close)

    # 1
    def test_01_consistent_repo(self) -> None:
        code, codes, data = self.s.codes()
        self.assertEqual((code, codes), (0, set()), data)

    # 2
    def test_02_spec_unmapped(self) -> None:
        self.s.write_spec("tools", "TOL-09", "extra")
        self.s.write("plugin/evals/TOL-09/c.md", "x\n")
        code, codes, _ = self.s.codes()
        self.assertEqual(code, 1)
        self.assertIn("SPEC_UNMAPPED", codes)

    # 3
    def test_03_target_missing(self) -> None:
        self.s.replace_row("TOL-01", row("TOL-01", "`tools/x.py`"))
        code, codes, _ = self.s.codes()
        self.assertEqual(code, 1)
        self.assertIn("TARGET_MISSING", codes)

    # 4
    def test_04_plugin_orphan(self) -> None:
        self.s.write("plugin/tools/extra.py", "# spec: TOL-01\n")
        _, codes, _ = self.s.codes()
        self.assertIn("PLUGIN_ORPHAN", codes)

    # 5
    def test_05_plugin_ambiguous(self) -> None:
        self.s.write_spec("tools", "TOL-02", "b")
        self.s.write("plugin/evals/TOL-02/c.md", "x\n")
        self.s.rows.append(row("TOL-02", "`tools/*.py`"))
        self.s.write_trace()
        _, codes, data = self.s.codes()
        self.assertIn("PLUGIN_AMBIGUOUS", codes)
        self.assertTrue(any(f["file"] == "plugin/tools/a.py" for f in data["findings"] if f["code"] == "PLUGIN_AMBIGUOUS"))

    # 6
    def test_06_backref_missing(self) -> None:
        self.s.write("plugin/tools/a.py", "print('a')\n")
        _, codes, _ = self.s.codes()
        self.assertIn("BACKREF_MISSING", codes)

    def test_06b_backref_beyond_ten_lines_is_missing(self) -> None:
        self.s.write("plugin/tools/a.py", "\n" * 10 + "# spec: TOL-01\n")
        _, codes, _ = self.s.codes()
        self.assertIn("BACKREF_MISSING", codes)

    # 7
    def test_07_backref_mismatch(self) -> None:
        self.s.write("plugin/tools/a.py", "# spec: TOL-02\n")
        _, codes, _ = self.s.codes()
        self.assertIn("BACKREF_MISMATCH", codes)

    # 8
    def test_08_markdown_backref_after_frontmatter(self) -> None:
        code, codes, _ = self.s.codes()
        self.assertEqual((code, codes), (0, set()))
        self.s.write("plugin/skills/x/SKILL.md", "---\nname: x\n---\n\n<!-- spec: CMD-01 -->\n# x\n")
        self.assertEqual(self.s.codes()[0], 0)
        # ohne Frontmatter am Dateianfang
        self.s.write("plugin/skills/x/SKILL.md", "<!-- spec: CMD-01 -->\n# x\n")
        self.assertEqual(self.s.codes()[0], 0)

    def test_08b_markdown_backref_missing(self) -> None:
        self.s.write("plugin/skills/x/SKILL.md", "---\nname: x\n---\n# x\n")
        _, codes, _ = self.s.codes()
        self.assertIn("BACKREF_MISSING", codes)

    def _with_hook(self, hooks: dict | None) -> None:
        self.s.write_spec("hooks", "HOK-03", "config-guard")
        self.s.write("plugin/evals/HOK-03/c.md", "x\n")
        self.s.rows.append(row("HOK-03", "`tools/hook_config_guard.py, hooks/hooks.json`"))
        self.s.write_trace()
        self.s.write("plugin/tools/hook_config_guard.py", "# spec: HOK-03\n")
        if hooks is not None:
            self.s.write("plugin/hooks/hooks.json", json.dumps(hooks))

    # 9
    def test_09_hook_not_wired(self) -> None:
        self._with_hook({"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "bash run-hook.sh hook_other"}]}]}})
        code, codes, _ = self.s.codes()
        self.assertEqual(code, 1)
        self.assertIn("HOOK_NOT_WIRED", codes)

    def test_09b_hook_wired(self) -> None:
        self._with_hook({"hooks": {"PreToolUse": [{"matcher": "Write", "hooks": [{"type": "command", "command": 'bash "${CLAUDE_PLUGIN_ROOT}/hooks/run-hook.sh" hook_config_guard'}]}]}})
        code, codes, data = self.s.codes()
        self.assertEqual((code, codes), (0, set()), data)

    def test_09c_hooks_json_missing(self) -> None:
        self._with_hook(None)
        _, codes, _ = self.s.codes()
        self.assertIn("HOOK_NOT_WIRED", codes)

    # 10
    def test_10_learnings_inbox_exempt(self) -> None:
        self.s.write("plugin/learnings/inbox/2026-12-14-note.md", "Erkenntnis\n")
        self.s.write("plugin/tools/__pycache__/a.cpython-314.pyc", "x")
        self.s.write("plugin/.DS_Store", "x")
        code, codes, _ = self.s.codes()
        self.assertEqual((code, codes), (0, set()))

    # 11
    def test_11_template_without_backref(self) -> None:
        self.s.write_spec("templates", "TPL-03", "project-documents")
        self.s.write("plugin/evals/TPL-03/c.md", "x\n")
        self.s.rows.append(row("TPL-03", "`templates/project/*`"))
        self.s.write_trace()
        self.s.write("plugin/templates/project/doc.md", "# Vorlage ohne Rückverweis\n")
        code, codes, _ = self.s.codes()
        self.assertEqual((code, codes), (0, set()))

    # 12
    def test_12_trace_dangling(self) -> None:
        self.s.rows.append(row("TOL-77", "`tools/ghost.py`"))
        self.s.write_trace()
        code, codes, _ = self.s.codes()
        self.assertEqual(code, 1)
        self.assertIn("TRACE_DANGLING", codes)

    # 13
    def test_13_version_mismatch(self) -> None:
        self.s.write("plugin/.claude-plugin/plugin.json", json.dumps({"name": "apptrellis", "version": "0.2.0"}))
        _, codes, _ = self.s.codes()
        self.assertIn("VERSION_MISMATCH", codes)

    def test_13b_unreleased_is_not_top_version(self) -> None:
        # "Unveröffentlicht" steht oben, maßgeblich ist der oberste Versionsabschnitt: Beispiel ist konsistent.
        self.assertEqual(self.s.codes()[0], 0)

    def test_13c_version_not_semver(self) -> None:
        self.s.write("plugin/.claude-plugin/plugin.json", json.dumps({"name": "apptrellis", "version": "0.1"}))
        _, codes, _ = self.s.codes()
        self.assertIn("VERSION_MISMATCH", codes)

    # 14
    def test_14_marketplace_version_differs(self) -> None:
        self.s.write(".claude-plugin/marketplace.json", json.dumps({"name": "m", "owner": {}, "plugins": [{"name": "apptrellis", "source": "./plugin", "version": "9.9.9"}]}))
        _, codes, _ = self.s.codes()
        self.assertIn("MARKETPLACE_MISMATCH", codes)

    def test_14b_marketplace_same_version_ok(self) -> None:
        self.s.write(".claude-plugin/marketplace.json", json.dumps({"name": "m", "owner": {}, "plugins": [{"name": "apptrellis", "source": "./plugin", "version": "0.1.0"}]}))
        self.assertEqual(self.s.codes()[0], 0)

    def test_14c_marketplace_source_missing(self) -> None:
        self.s.write(".claude-plugin/marketplace.json", json.dumps({"name": "m", "owner": {}, "plugins": [{"name": "apptrellis", "source": "./nowhere"}]}))
        _, codes, _ = self.s.codes()
        self.assertIn("MARKETPLACE_MISMATCH", codes)

    # 15, 16
    @unittest.skipUnless(GIT, "git nicht verfügbar")
    def test_15_version_not_raised(self) -> None:
        self.s.git("init", "-q")
        self.s.git("add", "-A")
        self.s.git("commit", "-q", "-m", "base")
        self.s.git("tag", "v0.1.0")
        self.s.write("plugin/tools/a.py", "# spec: TOL-01\nprint('geändert')\n")
        code, codes, _ = self.s.codes("--base", "v0.1.0")
        self.assertEqual(code, 1)
        self.assertIn("VERSION_NOT_RAISED", codes)
        # mit erhöhter Version (Manifest und Changelog) kein Befund
        self.s.write("plugin/.claude-plugin/plugin.json", json.dumps({"name": "apptrellis", "version": "0.1.1"}))
        self.s.write("plugin/CHANGELOG.md", CHANGELOG.replace("## 0.1.0", "## 0.1.1 – 2026-12-15\n\n### Änderungen\n\n* Korrektur.\n\n### Nachholen in bestehenden Projekten\n\n* Nichts.\n\n## 0.1.0"))
        code, codes, data = self.s.codes("--base", "v0.1.0")
        self.assertEqual((code, codes), (0, set()), data)

    @unittest.skipUnless(GIT, "git nicht verfügbar")
    def test_16_only_spec_changed(self) -> None:
        self.s.git("init", "-q")
        self.s.git("add", "-A")
        self.s.git("commit", "-q", "-m", "base")
        self.s.git("tag", "v0.1.0")
        self.s.write("spec/components/tools/TOL-01-a.md", HEAD.format(id="TOL-01") + "\nÄnderung\n")
        code, codes, _ = self.s.codes("--base", "v0.1.0")
        self.assertEqual((code, codes), (0, set()))

    @unittest.skipUnless(GIT, "git nicht verfügbar")
    def test_16b_unknown_base_is_error(self) -> None:
        self.s.git("init", "-q")
        self.s.git("add", "-A")
        self.s.git("commit", "-q", "-m", "base")
        code, _ = self.s.run("--base", "gibt-es-nicht")
        self.assertEqual(code, 2)

    @unittest.skipUnless(GIT, "git nicht verfügbar")
    def test_16c_latest_tag_is_default_base(self) -> None:
        self.s.git("init", "-q")
        self.s.git("add", "-A")
        self.s.git("commit", "-q", "-m", "base")
        self.s.git("tag", "v0.1.0")
        self.s.write("plugin/tools/a.py", "# spec: TOL-01\nprint('geändert')\n")
        code, codes, _ = self.s.codes()
        self.assertEqual(code, 1)
        self.assertIn("VERSION_NOT_RAISED", codes)
        # --no-base schaltet die Prüfung ab
        code, codes, _ = self.s.codes("--no-base")
        self.assertEqual((code, codes), (0, set()))

    @unittest.skipUnless(GIT, "git nicht verfügbar")
    def test_16d_no_release_tag_warns(self) -> None:
        self.s.git("init", "-q")
        self.s.git("add", "-A")
        self.s.git("commit", "-q", "-m", "base")
        code, codes, _ = self.s.codes()
        self.assertEqual((code, codes), (0, {"NO_RELEASE_TAG"}))
        code, _ = self.s.run("--strict")
        self.assertEqual(code, 1)

    # 17
    def test_17_changelog_format(self) -> None:
        self.s.write("plugin/CHANGELOG.md", CHANGELOG.replace("### Nachholen in bestehenden Projekten\n\n* Nichts.\n", ""))
        code, codes, _ = self.s.codes()
        self.assertEqual(code, 1)
        self.assertIn("CHANGELOG_FORMAT", codes)

    # 18 (DEC-002): Bestandteile ohne Unit-Test-Pflicht dürfen ohne Fall bleiben
    def test_18_0_behaviour_component_needs_no_case(self) -> None:
        self.s.replace_row("CMD-01", row("CMD-01", "`skills/x/SKILL.md`", evals="–"))
        code, codes, data = self.s.codes()
        self.assertEqual((code, data["warnings"], data["findings"]), (0, [], []))

    # 18
    def test_18_eval_undefined_is_warning(self) -> None:
        self.s.replace_row("TOL-01", row("TOL-01", "`tools/a.py`", evals="–"))
        code, codes, data = self.s.codes()
        self.assertEqual(code, 0)
        self.assertIn("EVAL_UNDEFINED", {w["code"] for w in data["warnings"]})
        self.assertEqual(data["findings"], [])
        code, _ = self.s.run("--strict")
        self.assertEqual(code, 1)

    def test_18b_eval_missing_is_warning(self) -> None:
        (self.s.root / "plugin" / "evals" / "TOL-01" / "case.md").unlink()
        code, codes, data = self.s.codes()
        self.assertEqual(code, 0)
        self.assertIn("EVAL_MISSING", {w["code"] for w in data["warnings"]})
        self.assertEqual(self.s.run("--strict")[0], 1)

    def test_18c_eval_as_repo_test(self) -> None:
        self.s.replace_row("TOL-01", row("TOL-01", "`tools/a.py`", evals="`../tests/test_a.py`"))
        _, _, data = self.s.codes()
        self.assertIn("EVAL_MISSING", {w["code"] for w in data["warnings"]})
        self.s.write("tests/test_a.py", "x\n")
        _, _, data = self.s.codes()
        self.assertNotIn("EVAL_MISSING", {w["code"] for w in data["warnings"]})

    def test_18d_eval_files_need_no_backref(self) -> None:
        self.s.write("plugin/evals/TOL-01/extra/prompt.md", "ohne Verweis\n")
        code, codes, _ = self.s.codes()
        self.assertEqual(code, 0)
        self.assertNotIn("BACKREF_MISSING", codes)

    # 19
    def test_19_duplicate_id(self) -> None:
        self.s.write_spec("tools", "TOL-01", "again")
        code, codes, _ = self.s.codes()
        self.assertEqual(code, 1)
        self.assertIn("SPEC_FORMAT", codes)

    def test_19b_header_without_status(self) -> None:
        self.s.write_spec("tools", "TOL-01", "a", head="---\nversion: 1.0.0\ndate: 2026-12-14\n---\n# {id}\n")
        _, codes, _ = self.s.codes()
        self.assertIn("SPEC_FORMAT", codes)

    def test_19c_file_in_wrong_folder(self) -> None:
        self.s.write_spec("rules", "TOL-05", "misplaced")
        _, codes, _ = self.s.codes()
        self.assertIn("SPEC_FORMAT", codes)

    # 20
    def test_20_traceability_missing(self) -> None:
        (self.s.root / "spec" / "traceability.md").unlink()
        code, _ = self.s.run()
        self.assertEqual(code, 2)

    # 21
    def test_21_windows_paths_and_crlf(self) -> None:
        crlf = Sample(newline="\r\n")
        self.addCleanup(crlf.close)
        self.assertIn(" ", str(crlf.root))
        self.assertEqual(crlf.codes()[:2], (0, set()))
        # Backslashes in der Zuordnung
        crlf.replace_row("TOL-01", row("TOL-01", "`tools\\a.py`"))
        crlf.replace_row("CMD-01", row("CMD-01", "`skills\\x\\SKILL.md`"))
        self.assertEqual(crlf.codes()[:2], (0, set()))
        # Befund mit CRLF: gleiches Ergebnis wie mit LF
        for sample in (self.s, crlf):
            sample.write("plugin/tools/extra.py", "# spec: TOL-01\n")
        self.assertEqual(self.s.codes()[1], crlf.codes()[1])

    # 22
    def test_22_json_output(self) -> None:
        self.s.write("plugin/tools/extra.py", "# spec: TOL-01\n")
        code, text = self.s.run("--format", "json")
        data = json.loads(text)
        self.assertEqual(code, 1)
        self.assertEqual(set(data), {"findings", "warnings", "summary"})
        self.assertEqual([f["code"] for f in data["findings"]], ["PLUGIN_ORPHAN"])
        self.assertEqual(data["summary"]["findings"], 1)
        _, text_out = self.s.run()
        self.assertIn("PLUGIN_ORPHAN", text_out)
        self.assertIn("Befunde: 1", text_out)

    # Zusaetzliche Randfaelle
    def test_shared_json_same_kind_not_ambiguous(self) -> None:
        # plugin.json gehoert PKG-01 und PKG-04 (gleiche Art): kein PLUGIN_AMBIGUOUS
        self.assertEqual(self.s.codes()[:2], (0, set()))

    def test_brace_patterns_and_double_star(self) -> None:
        self.assertEqual(check_spec.expand_braces("t/{a,b}.md"), ["t/a.md", "t/b.md"])
        self.assertEqual(check_spec.split_top_level("a, b{c,d}, e (x, y)"), ["a", "b{c,d}", "e (x, y)"])
        rx = check_spec.glob_to_regex("skills/tech-x/**")
        self.assertTrue(rx.match("skills/tech-x/SKILL.md") and rx.match("skills/tech-x/ref/a.md"))
        self.assertFalse(check_spec.glob_to_regex("templates/project/*").match("templates/project/a/b.md"))
        self.assertTrue(check_spec.glob_to_regex("**/__pycache__/**").match("tools/__pycache__/a.pyc"))

    def test_root_pattern_with_annotation(self) -> None:
        self.s.write_spec("packaging", "PKG-03", "spec-sync-check")
        self.s.write("plugin/evals/PKG-03/c.md", "x\n")
        self.s.rows.append(row("PKG-03", "`../scripts/check_spec.py (Repo-Wurzel, nicht in plugin/)`"))
        self.s.write_trace()
        _, codes, _ = self.s.codes()
        self.assertIn("TARGET_MISSING", codes)
        self.s.write("scripts/check_spec.py", "# spec: PKG-03\n")
        self.assertEqual(self.s.codes()[:2], (0, set()))

    def test_cli_exit_codes_via_subprocess(self) -> None:
        proc = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.s.root)], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        proc = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.s.root / "gibt-es-nicht")], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(proc.returncode, 2)


if __name__ == "__main__":
    unittest.main()
