"""Abnahmefaelle TOL-11 (approval.py)."""
from __future__ import annotations

import datetime
import json
import unittest

from apptrellis_testlib import ALL_DOCS, ProjectCase, doc_text, run_tool, write

import approval

TODAY = datetime.date.today().isoformat()
REQ = "docs/01-functional/requirements.md"
MOCKUPS = "docs/02-technical/mockups"


def plain(title: str = "T") -> str:
    return f"---\nversion: 1.0.0\ndate: 2026-12-16\n---\n# {title}\n"


class ApprovalCase(ProjectCase):
    def setUp(self):
        super().setUp()
        for rel in ALL_DOCS:
            write(self.root / rel, plain(rel))

    def tool(self, *args: str):
        return run_tool("approval.py", *args, "--root", str(self.root))

    def entries(self) -> dict:
        return approval.load(self.root)


class StepsAndFormat(ApprovalCase):
    def test_01_steps_table(self):
        ids = [s.id for s in approval.STEPS]
        self.assertEqual(ids, ["functional-basis", "functional-mockups", "functional-spec", "technology",
                               "design-foundation", "component-mockups", "modules", "surface-mockups", "design"])
        self.assertEqual(approval.GATES, ("functional-spec", "design"))
        self.assertEqual(approval.STEP_BY_ID["surface-mockups"].scope, (f"{MOCKUPS}/surfaces/**", f"{MOCKUPS}/index.html"))
        r = run_tool("approval.py", "steps")
        self.assertEqual(r.code, 0)
        self.assertIn("design  Phase 2  Technischer Entwurf gesamt [Tor]", r.out)

    def test_02_hash_ignores_bom_and_crlf(self):
        a = write(self.tmp / "a.md", b"x\ny\n")
        b = write(self.tmp / "b.md", b"\xef\xbb\xbfx\r\ny\r\n")
        self.assertEqual(approval.file_hash(a), approval.file_hash(b))
        write(b, b"x\ny\n\n")
        self.assertNotEqual(approval.file_hash(a), approval.file_hash(b))

    def test_03_roundtrip_with_special_paths(self):
        steps = {"design": {"status": "approved", "date": "2026-12-16", "ref": "CHG-012", "files": {
            "docs/a.md": "ab" * 32, "docs/b: c.md": "1" * 64, "docs/#x.md": "cd" * 32, ' docs/"q".md': "ef" * 32,
            "docs/Übersicht Plan.md": "12e4" + "0" * 60}},
            "functional-spec": {"status": "submitted", "date": "2026-12-15", "files": {REQ: "aa" * 32}}}
        text = approval.render(steps)
        self.assertTrue(text.startswith("# Freigabestand je Phasenschritt."))
        self.assertLess(text.index("functional-spec:"), text.index("design:"))
        self.assertIn('"docs/b: c.md"', text)
        self.assertIn("    date: 2026-12-16\n", text)
        self.assertIn("docs/Übersicht Plan.md:", text)
        self.assertEqual(approval._validate(approval.parse_approvals(text)), steps)

    def test_04_yaml_compatible(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("PyYAML fehlt")
        steps = {"design": {"status": "approved", "date": "2026-12-16", "ref": "CHG-012",
                            "files": {"docs/b: c.md": "1" * 64, "docs/a.md": "ab" * 32}}}
        data = yaml.safe_load(approval.render(steps))
        self.assertEqual(data["schema"], 1)
        self.assertEqual(data["steps"]["design"]["files"], steps["design"]["files"])

    def test_05_comment_after_value_and_unreadable(self):
        text = "schema: 1\nsteps:\n  design:\n    status: approved\n    date: 2026-12-16\n    ref: CHG-012   # optional\n" \
               "    files:\n      docs/a.md: abc\n"
        self.assertEqual(approval._validate(approval.parse_approvals(text))["design"]["ref"], "CHG-012")
        for bad in ("schema: 2\nsteps: {}\n", "schema: 1\nsteps:\n  design:\n    status: ok\n    date: x\n",
                    "schema: 1\nsteps:\n  design:\n      status: approved\n    date: x\n",
                    "schema: 1\nsteps:\n  design:\n    status: approved\n    date: \"x\n"):
            write(self.root / approval.APPROVALS, bad)
            with self.assertRaises(approval.ApprovalsError, msg=bad):
                approval.load(self.root)
            self.assertEqual(self.tool("status").code, 2)

    def test_06_missing_file_means_open(self):
        self.assertEqual(self.entries(), {})
        states = {s.id: s.state for s in approval.all_states(self.root)}
        self.assertEqual(states["technology"], "open")


class SubmitApprove(ApprovalCase):
    def test_07_submit_then_approve(self):
        r = self.tool("submit", "functional-spec", "--ref", "CHG-001")
        self.assertEqual(r.code, 0, r.err)
        e = self.entries()["functional-spec"]
        self.assertEqual((e["status"], e["date"], e["ref"]), ("submitted", TODAY, "CHG-001"))
        self.assertEqual(list(e["files"]), [REQ])
        self.assertEqual(self.tool("approve", "functional-spec").code, 0)
        e = self.entries()["functional-spec"]
        self.assertEqual((e["status"], e["ref"]), ("approved", "CHG-001"))
        self.assertEqual(e["files"][REQ], approval.file_hash(self.root / REQ))

    def test_08_approve_after_change_since_submit_refused(self):
        self.tool("submit", "functional-spec")
        write(self.root / REQ, plain("neu"))
        r = self.tool("approve", "functional-spec")
        self.assertEqual(r.code, 1)
        self.assertIn("seit der Vorlage geändert; erneut vorlegen", r.err)
        self.assertIn(REQ, r.err)
        write(self.root / "docs/01-functional/features-roles-lifecycles.md", plain())
        self.tool("submit", "functional-spec")
        write(self.root / "docs/01-functional/features-roles-lifecycles.md", plain("x"))
        self.assertEqual(self.tool("approve", "functional-spec").code, 1)

    def test_09_new_file_since_submit_refused(self):
        self.tool("submit", "functional-spec")
        write(self.root / "docs/01-functional/features-roles-lifecycles.md", plain())
        r = self.tool("approve", "functional-spec")
        self.assertEqual(r.code, 1)
        self.assertIn("neu: docs/01-functional/features-roles-lifecycles.md", r.err)

    def test_10_approve_without_submit(self):
        self.assertEqual(self.tool("approve", "technology").code, 1)  # Umfang leer
        write(self.root / "docs/02-technical/technology-recommendation.md", plain())
        r = self.tool("approve", "technology", "--ref", "legacy")
        self.assertEqual(r.code, 0, r.err)
        self.assertEqual(self.entries()["technology"]["status"], "approved")

    def test_11_required_files(self):
        (self.root / REQ).unlink()
        write(self.root / "docs/01-functional/features-roles-lifecycles.md", plain())
        r = self.tool("submit", "functional-spec")
        self.assertEqual(r.code, 1)
        self.assertIn("Pflichtdateien fehlen", r.err)
        (self.root / "docs/02-technical/security.md").unlink()
        self.assertEqual(self.tool("approve", "design").code, 1)
        write(self.root / "docs/02-technical/security.md", plain())
        write(self.root / "config/permissions.yaml", "roles: []\n")
        r = self.tool("approve", "design")
        self.assertEqual(r.code, 1)
        self.assertIn("access-model.md", r.err)

    def test_12_mockup_steps_by_folder(self):
        write(self.root / f"{MOCKUPS}/components/table.html", "<p>t</p>")
        write(self.root / f"{MOCKUPS}/components/form.html", "<p>f</p>")
        write(self.root / f"{MOCKUPS}/surfaces/persons.html", "<p>p</p>")
        write(self.root / f"{MOCKUPS}/index.html", "<p>i</p>")
        write(self.root / f"{MOCKUPS}/old.html", "<p>o</p>")
        write(self.root / f"{MOCKUPS}/.gitkeep", "")
        r = self.tool("submit", "surface-mockups")
        self.assertEqual(r.code, 0, r.err)
        self.assertEqual(sorted(self.entries()["surface-mockups"]["files"]),
                         [f"{MOCKUPS}/index.html", f"{MOCKUPS}/surfaces/persons.html"])
        r = self.tool("approve", "component-mockups")
        self.assertEqual(r.code, 0, r.err)
        self.assertEqual(sorted(self.entries()["component-mockups"]["files"]),
                         [f"{MOCKUPS}/components/form.html", f"{MOCKUPS}/components/table.html"])
        self.assertEqual(self.tool("approve", "surface-mockups").code, 0)
        self.assertEqual(approval.unassigned_mockups(self.root), [f"{MOCKUPS}/old.html"])
        r = self.tool("status")
        self.assertIn("Mockups ohne Schritt", r.out)
        self.assertIn(f"{MOCKUPS}/old.html", r.out)
        self.assertEqual(self.tool("submit", "design", "--files", REQ).code, 2)

    def test_13_unknown_step_and_root(self):
        self.assertEqual(self.tool("approve", "gibtsnicht").code, 2)
        r = run_tool("approval.py", "status", "--root", str(self.tmp))
        self.assertEqual(r.code, 2)


class States(ApprovalCase):
    def test_14_changed_new_missing(self):
        write(self.root / "config/components/table.yaml", "a: 1\n")
        write(self.root / "config/modules/persons.yaml", "a: 1\n")
        self.assertEqual(self.tool("approve", "design").code, 0)
        st = approval.step_state(self.root, "design", self.entries())
        self.assertEqual(st.state, "approved")
        write(self.root / "docs/02-technical/data-model.md", plain("x"))
        write(self.root / "config/components/form.yaml", "a: 1\n")
        (self.root / "config/modules/persons.yaml").unlink()
        st = approval.step_state(self.root, "design", self.entries())
        self.assertEqual(st.state, "changed")
        self.assertEqual(st.changed, ["docs/02-technical/data-model.md"])
        self.assertEqual(st.new, ["config/components/form.yaml"])
        self.assertEqual(st.missing, ["config/modules/persons.yaml"])

    def test_15_crlf_change_is_no_change(self):
        self.tool("approve", "functional-spec")
        write(self.root / REQ, plain(REQ).replace("\n", "\r\n").encode("utf-8"))
        self.assertEqual(approval.step_state(self.root, "functional-spec", self.entries()).state, "approved")

    def test_16_new_mockup_changes_step(self):
        write(self.root / f"{MOCKUPS}/surfaces/a.html", "a")
        self.tool("approve", "surface-mockups")
        write(self.root / f"{MOCKUPS}/surfaces/b.html", "b")
        st = approval.step_state(self.root, "surface-mockups", self.entries())
        self.assertEqual((st.state, st.new), ("changed", [f"{MOCKUPS}/surfaces/b.html"]))

    def test_17_legacy_and_status_output(self):
        write(self.root / REQ, doc_text("approved"))
        write(self.root / "config/app.yaml", "# status: draft\n# version: 0.1.0\na: 1\n")
        write(self.root / f"{MOCKUPS}/surfaces/a.html", "<!DOCTYPE html>\n<!--\nstatus: submitted\nversion: 0.1.0\n-->\n<p/>")
        states = {s.id: s for s in approval.all_states(self.root)}
        self.assertEqual(states["functional-spec"].state, "legacy")
        self.assertEqual(states["functional-spec"].legacy, {REQ: "approved"})
        self.assertEqual(states["design-foundation"].legacy, {"config/app.yaml": "draft"})
        self.assertEqual(states["surface-mockups"].legacy, {f"{MOCKUPS}/surfaces/a.html": "submitted"})
        self.assertEqual(states["technology"].state, "open")
        r = self.tool("status")
        self.assertIn("functional-spec: Kopfstatus (Legacy) (1 approved)", r.out)
        data = json.loads(self.tool("status", "--format", "json").out)
        self.assertEqual({d["step"]: d["state"] for d in data}["design"], "legacy")


class Gate(ApprovalCase):
    def test_18_gate_cli(self):
        r = self.tool("gate", "--path", "src/a/x.py")
        self.assertEqual(r.code, 1)
        self.assertIn("kein Freigabestand", r.out)
        self.tool("approve", "functional-spec")
        self.tool("approve", "design")
        self.assertEqual(self.tool("gate", "--path", "src/a/x.py").code, 0)
        self.assertEqual(self.tool("gate", "--path", "tests/x.py").code, 0)
        write(self.root / "docs/02-technical/security.md", plain("x"))
        r = self.tool("gate", "--path", "prototype/x.html")
        self.assertEqual(r.code, 1)
        self.assertIn("geändert: docs/02-technical/security.md", r.out)

    def test_19_message_limited(self):
        for i in range(20):
            write(self.root / f"config/components/c{i:02}.yaml", "a: 1\n")
        self.tool("approve", "functional-spec")
        self.tool("approve", "design")
        for i in range(20):
            write(self.root / f"config/components/c{i:02}.yaml", "a: 2\n")
        result = approval.gate_check(self.root, "src/x/a.py")
        self.assertFalse(result.ok)
        msg = approval.gate_message("src/x/a.py", result)
        self.assertLessEqual(len(msg.splitlines()), 10)
        self.assertIn("weitere Dateien", msg)


class ImportLegacy(ApprovalCase):
    def test_20_import(self):
        for rel in ALL_DOCS:
            write(self.root / rel, doc_text("approved"))
        write(self.root / "docs/02-technical/technology-recommendation.md", doc_text("draft"))
        write(self.root / "config/app.yaml", "a: 1\n")
        r = self.tool("import-legacy")
        self.assertEqual(r.code, 0)
        self.assertIn("VORSCHLAG functional-spec", r.out)
        self.assertIn("VORSCHLAG design:", r.out)
        self.assertIn("AUSGELASSEN technology: nicht freigegeben", r.out)
        self.assertIn("AUSGELASSEN surface-mockups: keine Datei mit Kopfstatus", r.out)
        self.assertIn("AUSGELASSEN modules: keine Datei mit Kopfstatus", r.out)
        self.assertFalse((self.root / approval.APPROVALS).exists())
        r = self.tool("import-legacy", "--write")
        self.assertIn("GESCHRIEBEN design", r.out)
        e = self.entries()
        self.assertEqual((e["design"]["status"], e["design"]["ref"]), ("approved", "legacy"))
        self.assertIn("config/app.yaml", e["design"]["files"])
        self.assertNotIn("technology", e)
        self.assertEqual(approval.step_state(self.root, "design", e).state, "approved")
        r = self.tool("import-legacy")
        self.assertNotIn("design", r.out)


if __name__ == "__main__":
    unittest.main()
