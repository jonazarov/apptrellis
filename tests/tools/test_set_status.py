"""Abnahmefaelle TOL-03 (set_status.py)."""
from __future__ import annotations

import os
import stat
import unittest

from apptrellis_testlib import TempCase, doc_text, run_tool, write


class SetStatusTests(TempCase):
    def run_set(self, path, status, *extra):
        return run_tool("set_status.py", str(path), status, *extra)

    def test_01_draft_to_submitted_only_status_line_changes(self):
        f = write(self.tmp / "a.md", doc_text("draft", body="# T\n\nstatus: draft\n"))
        before = f.read_bytes()
        r = self.run_set(f, "submitted")
        self.assertEqual(r.code, 0, r.err)
        self.assertIn("draft -> submitted", r.out)
        after = f.read_bytes()
        self.assertEqual(after, before.replace(b"status: draft\nversion", b"status: submitted\nversion", 1))

    def test_02_submitted_to_approved(self):
        f = write(self.tmp / "a.md", doc_text("submitted"))
        self.assertEqual(self.run_set(f, "approved").code, 0)
        self.assertIn(b"status: approved", f.read_bytes())

    def test_03_draft_to_approved_rejected(self):
        f = write(self.tmp / "a.md", doc_text("draft"))
        before = f.read_bytes()
        self.assertEqual(self.run_set(f, "approved").code, 1)
        self.assertEqual(f.read_bytes(), before)

    def test_04_approved_to_draft(self):
        f = write(self.tmp / "a.md", doc_text("approved"))
        self.assertEqual(self.run_set(f, "draft").code, 0)
        self.assertIn(b"status: draft", f.read_bytes())

    def test_submitted_unchanged_and_approved_to_approved(self):
        f = write(self.tmp / "a.md", doc_text("submitted"))
        before = f.read_bytes()
        self.assertEqual(self.run_set(f, "submitted").code, 0)
        self.assertEqual(f.read_bytes(), before)
        g = write(self.tmp / "b.md", doc_text("approved"))
        self.assertEqual(self.run_set(g, "approved").code, 1)

    def test_05_crlf_bom_preserved(self):
        f = write(self.tmp / "a.md", doc_text("draft", eol="\r\n", bom=True))
        before = f.read_bytes()
        self.assertEqual(self.run_set(f, "submitted").code, 0)
        after = f.read_bytes()
        self.assertTrue(after.startswith(b"\xef\xbb\xbf"))
        self.assertEqual(after, before.replace(b"status: draft\r\n", b"status: submitted\r\n", 1))

    def test_06_no_header(self):
        f = write(self.tmp / "a.md", b"# Titel\n")
        before = f.read_bytes()
        self.assertEqual(self.run_set(f, "draft").code, 3)
        self.assertEqual(f.read_bytes(), before)
        g = write(self.tmp / "b.md", b"---\nstatus: kaputt\n---\n")
        self.assertEqual(self.run_set(g, "draft").code, 3)

    def test_07_only_header_line_changes(self):
        body = "# T\n\n```\nstatus: draft\n```\n"
        f = write(self.tmp / "a.md", doc_text("draft", body=body))
        self.assertEqual(self.run_set(f, "submitted").code, 0)
        text = f.read_text(encoding="utf-8")
        self.assertEqual(text.count("status: submitted"), 1)
        self.assertEqual(text.count("status: draft"), 1)
        self.assertTrue(text.index("status: submitted") < text.index("status: draft"))

    def test_08_dry_run(self):
        f = write(self.tmp / "a.md", doc_text("draft"))
        before = f.read_bytes()
        r = self.run_set(f, "submitted", "--dry-run")
        self.assertEqual(r.code, 0)
        self.assertIn("draft -> submitted", r.out)
        self.assertEqual(f.read_bytes(), before)

    def test_09_read_only(self):
        f = write(self.tmp / "a.md", doc_text("draft"))
        before = f.read_bytes()
        os.chmod(f, stat.S_IREAD)
        self.addCleanup(os.chmod, f, stat.S_IWRITE | stat.S_IREAD)
        if os.access(f, os.W_OK):
            self.skipTest("Dateisystem erzwingt keinen Schreibschutz (z.B. root)")
        self.assertEqual(self.run_set(f, "submitted").code, 2)
        self.assertEqual(f.read_bytes(), before)

    def test_10_umlaut_space_path(self):
        f = write(self.tmp / "Prüfung Ä" / "Entwurf Übersicht.md", doc_text("draft"))
        r = self.run_set(f, "submitted")
        self.assertEqual(r.code, 0, r.err)
        self.assertIn(b"status: submitted", f.read_bytes())

    def test_missing_file_and_bad_status(self):
        self.assertEqual(self.run_set(self.tmp / "nope.md", "draft").code, 2)
        f = write(self.tmp / "a.md", doc_text("draft"))
        self.assertEqual(self.run_set(f, "done").code, 2)

    def test_quotes_preserved(self):
        f = write(self.tmp / "a.md", b'---\nstatus: "draft"\nversion: 1\n---\n')
        self.assertEqual(self.run_set(f, "submitted").code, 0)
        self.assertIn(b'status: "submitted"', f.read_bytes())


if __name__ == "__main__":
    unittest.main()
