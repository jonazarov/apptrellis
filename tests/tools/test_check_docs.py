"""Abnahmefaelle TOL-10 (check_docs.py)."""
from __future__ import annotations

import unittest

from apptrellis_testlib import TempCase, run_tool, write

import check_docs

LOG = "\n## 2. Änderungsprotokoll\n\n| Version | Datum | Änderung |\n|---|---|---|\n| 0.1.0 | 2026-12-14 | Angelegt |\n"
BODY = "# Titel\n\nÜberblick.\n\n## Inhalt\n\n1. [Eins](#1-eins)\n\n## 1. Eins\n\nText\n"


def doc(status: str = "draft", version: str = "0.1.0", date: str = "2026-12-14", body: str = BODY, log: str = LOG) -> str:
    return f"---\nstatus: {status}\nversion: {version}\ndate: {date}\n---\n\n{body}{log}"


def codes(text: str, rel: str = "docs/01-functional/requirements.md") -> list[str]:
    return [code for code, _ in check_docs.check_text(rel, text)]


class CheckText(unittest.TestCase):
    def test_valid_document(self) -> None:
        self.assertEqual(codes(doc()), [])

    def test_head(self) -> None:
        self.assertIn("HEAD", codes(BODY + LOG))
        found = codes(doc(status="final", version="1.0", date="14.12.2026"))
        for code in ("STATUS", "VERSION", "DATE"):
            self.assertIn(code, found)

    def test_status_optional(self) -> None:
        text = "---\nversion: 0.1.0\ndate: 2026-12-14\n---\n\n" + BODY + LOG
        self.assertEqual(codes(text), [])
        self.assertEqual(codes(text.replace("version: 0.1.0\n", "")), ["VERSION"])

    def test_structure(self) -> None:
        found = codes(doc(body="Nur Text\n", log=""))
        for code in ("TITLE", "TOC", "CHANGELOG"):
            self.assertIn(code, found)

    def test_changelog_version(self) -> None:
        self.assertEqual(codes(doc(version="0.1.1")), ["CHANGELOG_VERSION"])

    def test_placeholder(self) -> None:
        body = BODY + "\n{{PURPOSE}}\n"
        self.assertEqual(codes(doc(body=body)), ["HINWEIS"])
        self.assertEqual(codes(doc(status="approved", body=body)), ["PLACEHOLDER"])
        self.assertEqual(codes(doc(status="submitted", body=BODY + "\n<!-- Hinweis -->\n")), ["COMMENT"])

    def test_placeholder_in_presented_step(self) -> None:
        text = "---\nversion: 0.1.0\ndate: 2026-12-14\n---\n\n" + BODY + "\n{{PURPOSE}}\n" + LOG
        self.assertEqual(codes(text), ["HINWEIS"])
        found = [c for c, _ in check_docs.check_text("docs/01-functional/requirements.md", text, True)]
        self.assertEqual(found, ["PLACEHOLDER"])

    def test_code_block_ignored(self) -> None:
        body = BODY + "\n```\n# Kein Titel\n## Kein Abschnitt\n{{DATE}}\n```\n"
        self.assertEqual(codes(doc(status="approved", body=body)), [])

    def test_ids(self) -> None:
        table = "\n| ID | Anforderung |\n|---|---|\n| REQ-001 | a |\n| REQ-001 | b |\n| REQ2 | c |\n| K-1 | d |\n"
        self.assertEqual(codes(doc(body=BODY + table)), ["ID_DUPLICATE", "ID_FORMAT"])

    def test_review_name(self) -> None:
        self.assertEqual(codes(doc(), "docs/03-review/2026-12-14-review-requirements.md"), [])
        self.assertEqual(codes(doc(), "docs/03-review/2026-12-14-re-review.md"), [])
        self.assertEqual(codes(doc(), "docs/03-review/maturity-decision.md"), [])
        self.assertEqual(codes(doc(), "docs/03-review/Bericht.md"), ["REVIEW_NAME"])
        self.assertEqual(codes(doc(), "docs/03-review/2026-12-14-pruefung.md"), ["REVIEW_NAME"])


class CommandLine(TempCase):
    def test_default_folder_and_exit_codes(self) -> None:
        write(self.tmp / "apptrellis.yaml", "class: H\nprotection: low\n")
        write(self.tmp / "docs/01-functional/requirements.md", doc())
        res = run_tool("check_docs.py", "--root", str(self.tmp))
        self.assertEqual(res.code, 0, res.out + res.err)
        self.assertIn("Geprüft: 1 Dokumente. Befunde: 0", res.out)
        write(self.tmp / "docs/02-technical/data-model.md", "ohne Kopf\n")
        res = run_tool("check_docs.py", "--root", str(self.tmp))
        self.assertEqual(res.code, 1)
        self.assertIn("docs/02-technical/data-model.md: HEAD", res.out)
        res = run_tool("check_docs.py", "docs/01-functional", "--root", str(self.tmp))
        self.assertEqual(res.code, 0)
        res = run_tool("check_docs.py", "docs/fehlt.md", "--root", str(self.tmp))
        self.assertEqual(res.code, 2)


if __name__ == "__main__":
    unittest.main()
