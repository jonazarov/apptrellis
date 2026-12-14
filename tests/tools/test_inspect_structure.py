# spec: TOL-06
"""Tests für plugin/tools/inspect_structure.py (Abnahmefaelle 1 bis 12 aus TOL-06).

Lauf: ``python -m unittest discover -s tests``
"""

from __future__ import annotations

import contextlib
import io
import json
import sqlite3
import sys
import tempfile
import tracemalloc
import unittest
from pathlib import Path
from unittest import mock

TOOLS = Path(__file__).resolve().parents[2] / "plugin" / "tools"
sys.path.insert(0, str(TOOLS))

import inspect_structure  # noqa: E402

try:
    import openpyxl  # noqa: E402
except ImportError:  # pragma: no cover
    openpyxl = None

needs_openpyxl = unittest.skipUnless(openpyxl is not None, "openpyxl nicht installiert")

PEOPLE_CSV = (
    "Name,E-Mail,Geburtsdatum,Betrag\n"
    "Zora Quendel,zora.quendel@beispiel.invalid,12.03.1985,\"1.234,50\"\n"
    "Brunhild Faxel,brunhild.faxel@beispiel.invalid,01.11.1972,\"99,90\"\n"
    "Kolja Dribbel,kolja.dribbel@beispiel.invalid,30.07.1999,\"5,00\"\n"
)
PEOPLE_VALUES = [
    "Zora Quendel", "zora.quendel@beispiel.invalid", "12.03.1985", "1.234,50",
    "Brunhild Faxel", "brunhild.faxel@beispiel.invalid", "01.11.1972", "99,90",
    "Kolja Dribbel", "kolja.dribbel@beispiel.invalid", "30.07.1999",
]


class Project:
    def __init__(self, name: str = "projekt") -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / name
        (self.root / "raw").mkdir(parents=True)
        (self.root / "apptrellis.yaml").write_text("class: A\n", encoding="utf-8")

    def close(self) -> None:
        self._tmp.cleanup()

    def raw(self, name: str, content: str | bytes, encoding: str = "utf-8") -> Path:
        p = self.root / "raw" / name
        if isinstance(content, str):
            p.write_text(content, encoding=encoding, newline="")
        else:
            p.write_bytes(content)
        return p


def run(*args: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = inspect_structure.main([str(a) for a in args])
    return code, out.getvalue(), err.getvalue()


def cols(table: dict) -> dict[str, dict]:
    return {c["name"]: c for c in table["columns"]}


class InspectStructureTests(unittest.TestCase):
    def setUp(self) -> None:
        self.p = Project()
        self.addCleanup(self.p.close)

    def test_01_csv_four_columns(self) -> None:
        f = self.p.raw("kunden.csv", PEOPLE_CSV)
        code, out, _ = run(f)
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(len(data["tables"]), 1)
        t = data["tables"][0]
        self.assertEqual(t["name"], "kunden")
        self.assertEqual(t["rows"], 3)
        c = cols(t)
        self.assertEqual(list(c), ["Name", "E-Mail", "Geburtsdatum", "Betrag"])
        self.assertEqual(c["Name"]["type"], "text")
        self.assertEqual(c["E-Mail"]["type"], "text")
        self.assertEqual(c["E-Mail"]["looks-like"], "email")
        self.assertEqual(c["Geburtsdatum"]["type"], "date")
        self.assertEqual(c["Geburtsdatum"]["format"], "TT.MM.JJJJ")
        self.assertEqual(c["Betrag"]["type"], "decimal")
        for key in ("name", "type", "max-length", "empty-percent", "unique", "distinct", "format", "looks-like"):
            self.assertIn(key, c["Name"])

    def test_02_no_cell_value_in_output(self) -> None:
        f = self.p.raw("kunden.csv", PEOPLE_CSV)
        for fmt in ("json", "text"):
            code, out, err = run(f, "--format", fmt)
            self.assertEqual(code, 0)
            for value in PEOPLE_VALUES:
                self.assertNotIn(value, out + err)
                for part in value.replace("@", " ").replace(",", " ").split():
                    if len(part) >= 3 and part.lower() not in ("name", "mail"):
                        self.assertNotIn(part, out + err, part)

    def test_03_status_column_distinct_without_values(self) -> None:
        f = self.p.raw("s.csv", "Status\nschwebend\nerledigt\nverworfen\nschwebend\n")
        _, out, _ = run(f)
        c = cols(json.loads(out)["tables"][0])["Status"]
        self.assertEqual(c["distinct"], 3)
        self.assertFalse(c["unique"])
        for value in ("schwebend", "erledigt", "verworfen"):
            self.assertNotIn(value, out)

    def test_04_all_empty_column(self) -> None:
        f = self.p.raw("e.csv", "A,B\n1,\n2,\n3,\n")
        _, out, _ = run(f)
        c = cols(json.loads(out)["tables"][0])
        self.assertEqual(c["B"]["type"], "empty")
        self.assertEqual(c["B"]["empty-percent"], 100.0)
        self.assertEqual(c["A"]["type"], "integer")
        self.assertTrue(c["A"]["unique"])

    def test_05_mixed_types(self) -> None:
        f = self.p.raw("m.csv", "A\n12\nabc\n3,5\n")
        _, out, _ = run(f)
        self.assertEqual(cols(json.loads(out)["tables"][0])["A"]["type"], "mixed")

    @needs_openpyxl
    def test_06_excel_two_sheets(self) -> None:
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Kunden"
        ws.append(["Name", "Ort"])
        ws.append(["Zora Quendel", "Musterstadt"])
        ws2 = wb.create_sheet("Bestellungen")
        ws2.append(["Nr", "Betrag", "Datum"])
        ws2.append([1, 12.5, None])
        ws2.append([2, 7.25, None])
        path = self.p.root / "raw" / "daten.xlsx"
        wb.save(path)
        code, out, _ = run(path)
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual([t["name"] for t in data["tables"]], ["Kunden", "Bestellungen"])
        self.assertEqual(data["tables"][1]["rows"], 2)
        c = cols(data["tables"][1])
        self.assertEqual(c["Nr"]["type"], "integer")
        self.assertEqual(c["Betrag"]["type"], "decimal")
        self.assertEqual(c["Datum"]["type"], "empty")
        self.assertNotIn("Zora", out)
        self.assertNotIn("Musterstadt", out)

    @needs_openpyxl
    def test_06b_excel_header_row_and_typed_dates(self) -> None:
        import datetime
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["Titelzeile Bericht"])
        ws.append(["Id", "Stichtag"])
        ws.append([1, datetime.date(2020, 5, 17)])
        ws.append([2, datetime.date(2021, 1, 3)])
        path = self.p.root / "raw" / "t.xlsx"
        wb.save(path)
        _, out, _ = run(path, "--header-row", "2")
        t = json.loads(out)["tables"][0]
        self.assertEqual(list(cols(t)), ["Id", "Stichtag"])
        self.assertEqual(cols(t)["Stichtag"]["type"], "date")

    def test_06c_excel_without_openpyxl(self) -> None:
        path = self.p.raw("x.xlsx", b"PK\x03\x04 kein echtes Excel")
        with mock.patch.dict(sys.modules, {"openpyxl": None}):
            code, out, err = run(path)
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("openpyxl", err)
        self.assertIn("setup", err)

    def test_07_sqlite_foreign_key_relation(self) -> None:
        path = self.p.root / "raw" / "shop.sqlite"
        con = sqlite3.connect(path)
        con.executescript(
            "CREATE TABLE kunde (id INTEGER PRIMARY KEY, name TEXT);"
            "CREATE TABLE bestellung (nr INTEGER PRIMARY KEY, kunde_id INTEGER REFERENCES kunde(id), betrag REAL);"
        )
        con.executemany("INSERT INTO kunde VALUES (?, ?)", [(10 + i, f"Gesine Wuppke{i}") for i in range(6)])
        con.executemany("INSERT INTO bestellung VALUES (?, ?, ?)",
                        [(500 + i, 10 + (i % 4), 1.5 * i) for i in range(12)])
        con.commit()
        con.close()
        code, out, _ = run(path)
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(sorted(t["name"] for t in data["tables"]), ["bestellung", "kunde"])
        rel = [r for r in data["relations"] if r["from"] == "bestellung.kunde_id" and r["to"] == "kunde.id"]
        self.assertEqual(len(rel), 1)
        self.assertEqual(rel[0]["overlap-percent"], 100.0)
        self.assertNotIn("Wuppke", out)
        tb = {t["name"]: t for t in data["tables"]}["bestellung"]
        self.assertEqual(cols(tb)["betrag"]["type"], "decimal")

    def test_08_semicolon_and_windows_encoding(self) -> None:
        text = "Straße;Größe;Preis\nMusterweg;Mäßig;1,5\nHügelgasse;Übergroß;2,25\n"
        f = self.p.raw("w.csv", text, encoding="cp1252")
        code, out, _ = run(f)
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(list(cols(data["tables"][0])), ["Straße", "Größe", "Preis"])
        self.assertEqual(cols(data["tables"][0])["Preis"]["type"], "decimal")
        self.assertTrue(any("cp1252" in n for n in data["notes"]))
        self.assertNotIn("Musterweg", out)

    def test_08b_explicit_delimiter_and_encoding(self) -> None:
        f = self.p.raw("t.csv", "A|B\n1|x\n", encoding="utf-16")
        code, out, _ = run(f, "--delimiter", "|", "--encoding", "utf-16")
        self.assertEqual(code, 0)
        self.assertEqual(list(cols(json.loads(out)["tables"][0])), ["A", "B"])

    def test_09_first_row_contains_emails(self) -> None:
        f = self.p.raw("k.csv", "zora@beispiel.invalid,+49 170 1234567\nbrunhild@beispiel.invalid,+49 171 7654321\n")
        code, out, _ = run(f)
        self.assertEqual(code, 1)
        data = json.loads(out)
        self.assertTrue(data["warnings"])
        self.assertNotIn("beispiel.invalid", out)
        self.assertNotIn("1234567", out)
        self.assertEqual(list(cols(data["tables"][0])), ["column-1", "column-2"])

    def test_10_file_outside_raw(self) -> None:
        other = self.p.root / "daten"
        other.mkdir()
        f = other / "k.csv"
        f.write_text(PEOPLE_CSV, encoding="utf-8")
        code, out, err = run(f)
        self.assertEqual(code, 3)
        self.assertEqual(out, "")
        self.assertIn("raw/", err)

    def test_10b_file_in_raw_subfolder_is_fine(self) -> None:
        sub = self.p.root / "raw" / "unter"
        sub.mkdir()
        f = sub / "k.csv"
        f.write_text(PEOPLE_CSV, encoding="utf-8")
        self.assertEqual(run(f)[0], 0)

    def test_11_large_csv_streams(self) -> None:
        n = 60_000
        path = self.p.root / "raw" / "gross.csv"
        with path.open("w", encoding="utf-8", newline="") as fh:
            fh.write("Status;Gruppe;Zahl\n")
            for i in range(n):
                fh.write(f"s{i % 3};g{i % 50};{i % 997}\n")
        tracemalloc.start()
        try:
            code, out, _ = run(path)
            _, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(data["tables"][0]["rows"], n)
        self.assertEqual(cols(data["tables"][0])["Gruppe"]["distinct"], 50)
        # Die Datei hat etwa 0,8 MB; eine komplett geladene Zeilenliste braeuchte deutlich mehr.
        self.assertLess(peak, 4_000_000, f"Spitzenverbrauch {peak} Bytes")

    def test_12_unknown_extension(self) -> None:
        f = self.p.raw("x.dat", "a,b\n1,2\n")
        code, _, err = run(f)
        self.assertEqual(code, 2)
        self.assertIn("Dateiendung", err)

    def test_missing_file(self) -> None:
        code, _, _ = run(self.p.root / "raw" / "gibtsnicht.csv")
        self.assertEqual(code, 2)

    def test_text_format_lists_columns(self) -> None:
        f = self.p.raw("kunden.csv", PEOPLE_CSV)
        code, out, _ = run(f, "--format", "text")
        self.assertEqual(code, 0)
        self.assertIn("Geburtsdatum", out)
        self.assertIn("TT.MM.JJJJ", out)

    def test_writes_no_files(self) -> None:
        f = self.p.raw("kunden.csv", PEOPLE_CSV)
        before = sorted(str(x) for x in self.p.root.rglob("*"))
        run(f)
        self.assertEqual(before, sorted(str(x) for x in self.p.root.rglob("*")))

    def test_paths_with_spaces_and_umlauts(self) -> None:
        q = Project("Projekt Müller äöü")
        self.addCleanup(q.close)
        f = q.raw("Übersicht Kunden.csv", PEOPLE_CSV)
        code, out, _ = run(f)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["tables"][0]["name"], "Übersicht Kunden")


if __name__ == "__main__":
    unittest.main()
