"""Abnahmefaelle TOL-02 (document_status.py)."""
from __future__ import annotations

import json
import unittest

from apptrellis_testlib import ALL_DOCS, TempCase, doc_text, run_tool, write

import document_status as ds


class StatusTests(TempCase):
    def status(self, data: bytes | None) -> tuple[str, int]:
        f = self.tmp / "d.md"
        if data is not None:
            write(f, data)
        r = run_tool("document_status.py", "status", str(f))
        return r.out.strip(), r.code

    def test_01_approved_lf(self):
        self.assertEqual(self.status(doc_text("approved")), ("approved", 0))

    def test_02_crlf_bom(self):
        self.assertEqual(self.status(doc_text("approved", eol="\r\n", bom=True)), ("approved", 0))

    def test_03_quotes(self):
        self.assertEqual(self.status(b'---\nstatus: "approved"\nversion: 1\ndate: x\n---\n'), ("approved", 0))
        self.assertEqual(self.status(b"---\nstatus: 'draft'\n---\n"), ("draft", 0))

    def test_04_values(self):
        self.assertEqual(self.status(b"---\nstatus: Approved\n---\n"), ("invalid", 3))
        self.assertEqual(self.status(b"---\nstatus: freigegeben\n---\n"), ("invalid", 3))
        self.assertEqual(self.status(b"---\nstatus: approved \n---\n"), ("approved", 0))

    def test_05_no_header(self):
        self.assertEqual(self.status(b"# Titel\n\nText\n"), ("invalid", 3))

    def test_06_header_not_at_start(self):
        self.assertEqual(self.status(b"\n---\nstatus: approved\n---\n"), ("invalid", 3))
        self.assertEqual(self.status(b"Text\n---\nstatus: approved\n---\n"), ("invalid", 3))

    def test_07_status_in_body(self):
        self.assertEqual(self.status(doc_text("draft", body="status: approved\n")), ("draft", 0))

    def test_08_missing(self):
        self.assertEqual(self.status(None), ("missing", 3))

    def test_09_two_status_lines(self):
        self.assertEqual(self.status(b"---\nstatus: draft\nstatus: approved\n---\n"), ("invalid", 3))

    def test_missing_field_and_unclosed(self):
        self.assertEqual(self.status(b"---\nversion: 1\n---\n"), ("none", 0))  # Kopf ohne status ist zulässig
        self.assertEqual(self.status(b"---\nstatus: approved\n"), ("invalid", 3))

    def test_16_umlaut_and_space_path(self):
        d = self.tmp / "Prüfung Ä"
        f = write(d / "Entwurf Übersicht.md", doc_text("submitted"))
        r = run_tool("document_status.py", "status", str(f))
        self.assertEqual((r.out.strip(), r.code), ("submitted", 0))


class RequiredTests(TempCase):
    def setUp(self):
        super().setUp()
        self.root = self.tmp / "p"
        write(self.root / "apptrellis.yaml", "class: H\n")

    def required(self, path: str) -> list[str]:
        r = run_tool("document_status.py", "required", path, "--root", str(self.root))
        self.assertEqual(r.code, 0, r.err)
        return r.out.split()

    def test_10_module(self):
        write(self.root / "docs/02-technical/modules/persons.md", doc_text())
        got = self.required("src/persons/list.py")
        self.assertEqual(got[:5], list(ALL_DOCS))
        self.assertIn("docs/02-technical/modules/persons.md", got)
        self.assertNotIn("docs/02-technical/access-model.md", got)

    def test_10_module_via_config_and_access_model(self):
        write(self.root / "config/modules/persons.yaml", "x: 1\n")
        write(self.root / "config/permissions.yaml", "x: 1\n")
        got = self.required("src/persons/list.py")
        self.assertIn("docs/02-technical/modules/persons.md", got)
        self.assertIn("docs/02-technical/access-model.md", got)

    def test_11_no_module(self):
        self.assertEqual(self.required("src/shared/x.py"), list(ALL_DOCS))

    def test_12_prototype(self):
        write(self.root / "docs/02-technical/modules/a.md", doc_text())
        self.assertEqual(self.required("prototype/a.html"), list(ALL_DOCS))

    def test_13_tests_empty(self):
        self.assertEqual(self.required("tests/a.py"), [])

    def test_absolute_path_and_no_root(self):
        self.assertEqual(self.required(str(self.root / "src" / "shared" / "x.py")), list(ALL_DOCS))
        r = run_tool("document_status.py", "required", "src/a.py", "--root", str(self.tmp))
        self.assertEqual(r.code, 2)


class GateListTests(TempCase):
    def setUp(self):
        super().setUp()
        self.root = self.tmp / "Projekt Ä"
        write(self.root / "apptrellis.yaml", "class: H\n")
        for rel in ALL_DOCS:
            write(self.root / rel, doc_text("approved"))

    def gate(self, fmt: str = "text"):
        return run_tool("document_status.py", "gate", "src/shared/x.py", "--root", str(self.root), "--format", fmt)

    def test_14_gate(self):
        self.assertEqual(self.gate().code, 0)
        write(self.root / ALL_DOCS[1], doc_text("draft"))
        r = self.gate()
        self.assertEqual(r.code, 1)
        self.assertIn("draft", r.out)
        (self.root / ALL_DOCS[1]).unlink()
        r = self.gate("json")
        self.assertEqual(r.code, 1)
        items = json.loads(r.out)
        self.assertEqual({i["path"]: i["status"] for i in items}[ALL_DOCS[1]], "missing")
        self.assertEqual(set(items[0]), {"path", "status", "version", "date", "required", "ok"})

    def test_15_list_stable_order(self):
        write(self.root / "docs/00-project/a.md", doc_text("submitted"))
        write(self.root / "docs/00-project/b.md", b"# ohne Kopf\n")
        r = run_tool("document_status.py", "list", "--root", str(self.root), "--format", "json")
        self.assertEqual(r.code, 0)
        paths = [i["path"] for i in json.loads(r.out)]
        self.assertEqual(paths, sorted(paths))
        self.assertIn("docs/00-project/a.md", paths)
        self.assertNotIn("docs/00-project/b.md", paths)
        text = run_tool("document_status.py", "list", "--root", str(self.root))
        self.assertIn("submitted", text.out)

    def test_never_writes(self):
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.gate()
        run_tool("document_status.py", "list", "--root", str(self.root))
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()})


if __name__ == "__main__":
    unittest.main()
