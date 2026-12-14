# spec: TOL-07
"""Tests für plugin/tools/anonymize_data.py (Abnahmefaelle 1 bis 20 aus TOL-07).

Lauf: ``python -m unittest discover -s tests``
"""

from __future__ import annotations

import contextlib
import csv
import io
import json
import random
import re
import sqlite3
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

TOOLS = Path(__file__).resolve().parents[2] / "plugin" / "tools"
sys.path.insert(0, str(TOOLS))

import anonymize_data  # noqa: E402

try:
    import openpyxl  # noqa: E402
except ImportError:  # pragma: no cover
    openpyxl = None

needs_openpyxl = unittest.skipUnless(openpyxl is not None, "openpyxl nicht installiert")

KUNDEN = (
    "KdNr;Vorname;Nachname;Email;Geburtsdatum;Ort;Notiz;Status;Intern\n"
    "1001;Zora;Quendel;Zora.Quendel@Beispiel.invalid;12.03.1985;Musterhausen;Rief zweimal an;aktiv;x1\n"
    "1002;Brunhild;Faxel;brunhild.faxel@beispiel.invalid;01.11.1972;Teststadt;;aktiv;x2\n"
    "1001;Zora;Quendel;zora.quendel@beispiel.invalid;12.03.1985;Musterhausen;Zweite Zeile;ruhend;x3\n"
)
KUNDEN_MAPPING = {
    "KdNr": "id", "Vorname": "first-name", "Nachname": "last-name", "Email": "email",
    "Geburtsdatum": "date-of-birth", "Ort": "city", "Notiz": "free-text", "Status": "keep", "Intern": "drop",
}
BESTELLUNGEN = "BestNr;KdNr;Betrag\n9001;1001;\"12,50\"\n9002;1002;\"7,25\"\n9003;1001;\"99,00\"\n"
BESTELLUNGEN_MAPPING = {"BestNr": "id", "KdNr": "id", "Betrag": "number"}
ORIGINALS = ["Zora", "Quendel", "Brunhild", "Faxel", "Musterhausen", "Teststadt", "Beispiel.invalid",
             "12.03.1985", "01.11.1972", "Rief zweimal an", "Zweite Zeile"]


class Project:
    def __init__(self, name: str = "projekt") -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / name
        (self.root / "raw").mkdir(parents=True)
        self.attachments = self.root / "docs" / "01-functional" / "attachments"
        self.attachments.mkdir(parents=True)
        (self.root / "apptrellis.yaml").write_text("class: A\n", encoding="utf-8")
        self.pseudonyms = self.root / "raw" / "pseudonyms.json"

    def close(self) -> None:
        self._tmp.cleanup()

    def raw(self, name: str, content: str | bytes, encoding: str = "utf-8") -> Path:
        p = self.root / "raw" / name
        if isinstance(content, str):
            p.write_text(content, encoding=encoding, newline="")
        else:
            p.write_bytes(content)
        return p

    def mapping(self, tables: dict[str, dict[str, str]], name: str = "m.mapping.json") -> Path:
        p = self.attachments / name
        p.write_text(json.dumps({"tables": tables}), encoding="utf-8")
        return p

    def out(self, name: str) -> Path:
        return self.attachments / name

    def table(self) -> dict:
        return json.loads(self.pseudonyms.read_text(encoding="utf-8"))


def run(*args: object, rng: random.Random | None = None) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = anonymize_data.main([str(a) for a in args], rng=rng)
    return code, out.getvalue(), err.getvalue()


def read_csv(path: Path, delimiter: str = ";", encoding: str = "utf-8") -> list[list[str]]:
    with path.open("r", encoding=encoding, newline="") as fh:
        return list(csv.reader(fh, delimiter=delimiter))


class AnonymizeCsvTests(unittest.TestCase):
    def setUp(self) -> None:
        self.p = Project()
        self.addCleanup(self.p.close)
        self.src = self.p.raw("kunden.csv", KUNDEN)
        self.map = self.p.mapping({"kunden": KUNDEN_MAPPING})

    def anonymize(self, *extra: object) -> tuple[int, str, str]:
        return run(self.src, "--mapping", self.map, *extra)

    def test_01_csv_basic(self) -> None:
        code, out, err = self.anonymize()
        self.assertEqual(code, 0, err)
        target = self.p.out("kunden-anon.csv")
        self.assertTrue(target.is_file())
        rows = read_csv(target)
        self.assertEqual(len(rows), 4)  # Kopf plus drei Zeilen
        self.assertIn("Selbstprüfung: bestanden", out)
        self.assertNotIn("Intern", rows[0])  # drop
        text = target.read_text(encoding="utf-8")
        for original in ORIGINALS:
            self.assertNotIn(original.lower(), text.lower())
        self.assertTrue(self.p.pseudonyms.is_file())
        self.assertFalse(list(self.p.root.rglob("*.anon-tmp*")))

    def test_01b_formats_of_pseudonyms(self) -> None:
        self.anonymize()
        rows = read_csv(self.p.out("kunden-anon.csv"))
        head = rows[0]
        row = dict(zip(head, rows[1]))
        self.assertTrue(row["Email"].endswith("@example.invalid"))
        self.assertRegex(row["Geburtsdatum"], r"^\d{2}\.\d{2}\.\d{4}$")
        self.assertLessEqual(abs(int(row["Geburtsdatum"][-4:]) - 1985), 2)
        self.assertRegex(row["KdNr"], r"^\d{4}$")
        self.assertNotEqual(row["KdNr"], "1001")

    def test_02_same_person_same_pseudonym(self) -> None:
        self.anonymize()
        rows = read_csv(self.p.out("kunden-anon.csv"))
        head = rows[0]
        r1, r3 = dict(zip(head, rows[1])), dict(zip(head, rows[3]))
        for col in ("KdNr", "Vorname", "Nachname", "Email", "Geburtsdatum", "Ort"):
            self.assertEqual(r1[col], r3[col], col)
        self.assertNotEqual(r1["Notiz"], r3["Notiz"])  # Fuelltext je Zelle
        self.assertEqual(r3["Status"], "ruhend")

    def test_03_same_person_in_two_files(self) -> None:
        self.anonymize()
        other = self.p.raw("kunden2.csv", "Vorname;Nachname\nZora;Quendel\nKolja;Dribbel\n")
        m2 = self.p.mapping({"kunden2": {"Vorname": "first-name", "Nachname": "last-name"}}, "m2.json")
        code, _, err = run(other, "--mapping", m2)
        self.assertEqual(code, 0, err)
        a = read_csv(self.p.out("kunden-anon.csv"))
        b = read_csv(self.p.out("kunden2-anon.csv"))
        self.assertEqual(b[1], [a[1][1], a[1][2]])

    def test_04_different_persons_different_pseudonyms(self) -> None:
        self.anonymize()
        rows = read_csv(self.p.out("kunden-anon.csv"))
        self.assertNotEqual(rows[1][1], rows[2][1])
        self.assertNotEqual(rows[1][3], rows[2][3])

    def test_05_relation_across_tables(self) -> None:
        self.anonymize()
        b = self.p.raw("bestellungen.csv", BESTELLUNGEN)
        m = self.p.mapping({"bestellungen": BESTELLUNGEN_MAPPING}, "mb.json")
        code, _, err = run(b, "--mapping", m)
        self.assertEqual(code, 0, err)
        kunden = read_csv(self.p.out("kunden-anon.csv"))
        best = read_csv(self.p.out("bestellungen-anon.csv"))
        self.assertEqual(best[1][1], kunden[1][0])
        self.assertEqual(best[2][1], kunden[2][0])
        self.assertEqual(best[3][1], kunden[1][0])
        self.assertRegex(best[1][2], r"^\d{2},\d{2}$")  # gleiche Stellenzahl und Trenner

    def test_06_email_case_insensitive(self) -> None:
        self.anonymize()
        rows = read_csv(self.p.out("kunden-anon.csv"))
        self.assertEqual(rows[1][3], rows[3][3])  # Zora.Quendel@Beispiel vs zora.quendel@beispiel

    def test_07_self_check_catches_original(self) -> None:
        # "Nachname" Quendel steht auch in der Spalte Intern, die per keep unverändert bleibt
        src = self.p.raw("leck.csv", "Nachname;Bemerkung\nQuendel;Quendel\nFaxel;ok\n")
        m = self.p.mapping({"leck": {"Nachname": "last-name", "Bemerkung": "keep"}}, "ml.json")
        code, out, err = run(src, "--mapping", m)
        self.assertEqual(code, 1)
        self.assertFalse(self.p.out("leck-anon.csv").exists())
        self.assertFalse(list(self.p.attachments.glob("*tmp*")))
        self.assertNotIn("Quendel", out + err)
        self.assertFalse(self.p.pseudonyms.exists())  # nicht gespeichert

    def test_08_column_without_mapping_aborts(self) -> None:
        bad = dict(KUNDEN_MAPPING)
        del bad["Ort"]
        m = self.p.mapping({"kunden": bad}, "bad.json")
        code, out, err = run(self.src, "--mapping", m)
        self.assertEqual(code, 1)
        self.assertIn("Ort", err)
        self.assertFalse(self.p.out("kunden-anon.csv").exists())
        self.assertFalse(self.p.pseudonyms.exists())

    def test_08b_table_without_mapping_aborts(self) -> None:
        m = self.p.mapping({"anderes": {"A": "keep"}, "weiteres": {"B": "keep"}}, "bad2.json")
        code, _, _ = run(self.src, "--mapping", m)
        self.assertEqual(code, 1)

    def test_09_drop_column(self) -> None:
        self.anonymize()
        rows = read_csv(self.p.out("kunden-anon.csv"))
        self.assertEqual(len(rows[0]), 8)
        self.assertNotIn("Intern", rows[0])
        self.assertNotIn("x1", "".join("".join(r) for r in rows))

    def test_10_keep_column(self) -> None:
        self.anonymize()
        rows = read_csv(self.p.out("kunden-anon.csv"))
        self.assertEqual([r[rows[0].index("Status")] for r in rows[1:]], ["aktiv", "aktiv", "ruhend"])

    def test_13_path_rules(self) -> None:
        outside = self.p.root / "daten"
        outside.mkdir()
        f = outside / "kunden.csv"
        f.write_text(KUNDEN, encoding="utf-8")
        self.assertEqual(run(f, "--mapping", self.map)[0], 3)
        self.assertEqual(self.anonymize("--out", self.p.root / "raw" / "kunden-anon.csv")[0], 3)
        self.assertEqual(self.anonymize("--out", self.p.root / "irgendwo.csv")[0], 3)
        self.assertEqual(self.anonymize("--pseudonyms", self.p.root / "pseudonyms.json")[0], 3)
        self.assertFalse(self.p.out("kunden-anon.csv").exists())

    def test_14_output_exists(self) -> None:
        self.assertEqual(self.anonymize()[0], 0)
        first = self.p.out("kunden-anon.csv").read_bytes()
        code, _, err = self.anonymize()
        self.assertEqual(code, 4)
        self.assertEqual(self.p.out("kunden-anon.csv").read_bytes(), first)
        code, _, _ = self.anonymize("--force")
        self.assertEqual(code, 0)

    def test_15_console_has_no_values(self) -> None:
        code, out, err = self.anonymize()
        self.assertEqual(code, 0)
        table = self.p.table()
        values: set[str] = set()
        for kind, entries in table.items():
            for k, v in entries.items():
                values.update((k, v))
        outputs = read_csv(self.p.out("kunden-anon.csv"))
        for row in outputs[1:]:
            values.update(row)
        values -= {"Status", "Notiz", "Ort"}
        for v in values:
            if len(v) >= 3 and v not in ("aktiv", "ruhend"):
                self.assertNotIn(v, out + err)

    def test_16_pseudonym_never_equals_other_original(self) -> None:
        names = anonymize_data.FIRST_NAMES[:]
        src = self.p.raw("namen.csv", "Vorname\n" + "\n".join(names) + "\n")
        m = self.p.mapping({"namen": {"Vorname": "first-name"}}, "mn.json")
        code, _, err = run(src, "--mapping", m, rng=random.Random(1))
        self.assertEqual(code, 0, err)
        out = [r[0] for r in read_csv(self.p.out("namen-anon.csv"))[1:]]
        self.assertEqual(len(set(out)), len(names))  # alle verschieden
        self.assertFalse(set(out) & set(names))

    def test_17_umlauts_and_windows_encoding(self) -> None:
        text = "Name;Kommentar;Ort\nZora Quendel;Grüße aus München – für Ärger;Musterhäusen\r\n"
        text = text.replace("–", "-")
        src = self.p.raw("umlaut.csv", text.replace("\n", "\r\n", 1).replace("\r\r", "\r"), encoding="cp1252")
        m = self.p.mapping({"umlaut": {"Name": "full-name", "Kommentar": "keep", "Ort": "city"}}, "mu.json")
        code, _, err = run(src, "--mapping", m)
        self.assertEqual(code, 0, err)
        raw_out = self.p.out("umlaut-anon.csv").read_bytes()
        self.assertIn("Grüße aus München".encode("cp1252"), raw_out)
        self.assertIn(b"\r\n", raw_out)
        self.assertEqual(read_csv(self.p.out("umlaut-anon.csv"), encoding="cp1252")[0], ["Name", "Kommentar", "Ort"])

    def test_17b_utf8_bom_is_kept(self) -> None:
        src = self.p.raw("bom.csv", "Ort;Name\nMusterhausen;Zora Quendel\n", encoding="utf-8-sig")
        m = self.p.mapping({"bom": {"Ort": "city", "Name": "full-name"}}, "mbom.json")
        self.assertEqual(run(src, "--mapping", m)[0], 0)
        self.assertTrue(self.p.out("bom-anon.csv").read_bytes().startswith(b"\xef\xbb\xbf"))

    def test_18_empty_cells_stay_empty(self) -> None:
        self.anonymize()
        rows = read_csv(self.p.out("kunden-anon.csv"))
        self.assertEqual(rows[2][rows[0].index("Notiz")], "")

    def test_19_dry_run_writes_nothing(self) -> None:
        code, out, _ = self.anonymize("--dry-run")
        self.assertEqual(code, 0)
        self.assertIn("Trockenlauf", out)
        self.assertFalse(self.p.out("kunden-anon.csv").exists())
        self.assertFalse(self.p.pseudonyms.exists())
        self.assertIn("Selbstprüfung", out)

    def test_19b_dry_run_still_self_checks(self) -> None:
        src = self.p.raw("leck.csv", "Nachname;Bemerkung\nQuendel;Quendel\n")
        m = self.p.mapping({"leck": {"Nachname": "last-name", "Bemerkung": "keep"}}, "ml.json")
        self.assertEqual(run(src, "--mapping", m, "--dry-run")[0], 1)

    def test_20_invalid_mapping(self) -> None:
        m = self.p.attachments / "kaputt.json"
        m.write_text("{nicht json", encoding="utf-8")
        self.assertEqual(run(self.src, "--mapping", m)[0], 2)
        m2 = self.p.mapping({"kunden": {"Vorname": "klingonisch"}}, "m3.json")
        self.assertEqual(run(self.src, "--mapping", m2)[0], 2)
        self.assertEqual(run(self.src, "--mapping", self.p.attachments / "fehlt.json")[0], 2)

    def test_unknown_extension_and_missing_source(self) -> None:
        f = self.p.raw("x.dat", "a\n1\n")
        self.assertEqual(run(f, "--mapping", self.map)[0], 2)
        self.assertEqual(run(self.p.root / "raw" / "gibtsnicht.csv", "--mapping", self.map)[0], 2)

    def test_pseudonym_table_lives_in_raw_and_grows(self) -> None:
        self.anonymize()
        t1 = self.p.table()
        self.assertIn("zora quendel@beispiel.invalid".replace(" ", "."), t1["email"])  # normalisiert (klein)
        other = self.p.raw("k2.csv", "Vorname\nZora\nNeuling\n")
        m = self.p.mapping({"k2": {"Vorname": "first-name"}}, "mk2.json")
        run(other, "--mapping", m)
        t2 = self.p.table()
        self.assertEqual(t2["first-name"]["zora"], t1["first-name"]["zora"])
        self.assertIn("neuling", t2["first-name"])

    def test_iban_phone_street_postal(self) -> None:
        src = self.p.raw("fin.csv", "Konto;Tel;Strasse;PLZ\nDE89 3704 0044 0532 0130 00;+49 170 1234567;Hauptweg 5;12345\n")
        m = self.p.mapping({"fin": {"Konto": "iban", "Tel": "phone", "Strasse": "street", "PLZ": "postal-code"}}, "mf.json")
        code, _, err = run(src, "--mapping", m)
        self.assertEqual(code, 0, err)
        row = read_csv(self.p.out("fin-anon.csv"))[1]
        self.assertRegex(row[0], r"^DE\d{2}( \d{4}){4} \d{2}$")
        digits = row[0].replace(" ", "")
        self.assertEqual(int(digits[4:] + digits[:4].replace("DE", "1314")) % 97, 1)  # gueltige Pruefsumme
        self.assertRegex(row[1], r"^\+49 \d+ \d{7}$")
        self.assertRegex(row[2], r"^.+ \d+$")
        self.assertRegex(row[3], r"^\d{5}$")
        self.assertNotEqual(row[3], "12345")

    def test_free_text_similar_length(self) -> None:
        text = "Das ist ein langer Freitext mit Details."
        src = self.p.raw("ft.csv", f"Notiz\n{text}\n")
        m = self.p.mapping({"ft": {"Notiz": "free-text"}}, "mft.json")
        self.assertEqual(run(src, "--mapping", m)[0], 0)
        out = read_csv(self.p.out("ft-anon.csv"))[1][0]
        self.assertLessEqual(abs(len(out) - len(text)), 2)
        self.assertNotEqual(out, text)
        self.assertNotIn("free-text", self.p.table())

    def test_paths_with_spaces_and_umlauts(self) -> None:
        q = Project("Projekt Müller äöü")
        self.addCleanup(q.close)
        src = q.raw("Kunden Liste.csv", KUNDEN)
        m = q.mapping({"Kunden Liste": KUNDEN_MAPPING})
        code, _, err = run(src, "--mapping", m)
        self.assertEqual(code, 0, err)
        self.assertTrue(q.out("Kunden Liste-anon.csv").is_file())


@needs_openpyxl
class AnonymizeExcelTests(unittest.TestCase):
    def setUp(self) -> None:
        self.p = Project()
        self.addCleanup(self.p.close)

    def make_workbook(self) -> Path:
        from openpyxl.comments import Comment
        from openpyxl.workbook.defined_name import DefinedName
        wb = openpyxl.Workbook()
        wb.properties.creator = "Erika Musterfrau"
        wb.properties.title = "Geheimliste Quendel"
        ws = wb.active
        ws.title = "Kunden"
        ws.append(["Nachname", "Summe", "Betrag"])
        ws.append(["Quendel", 100, "=B2*2"])
        ws.append(["Faxel", 250, None])
        ws["A2"].comment = Comment("Vorsicht Dribbelmann", "Erika Musterfrau")
        ws2 = wb.create_sheet("Orte")
        ws2.append(["Ort"])
        ws2.append(["Musterhausen"])
        ws2.sheet_state = "hidden"
        wb.defined_names["GeheimerName"] = DefinedName("GeheimerName", attr_text="Kunden!$A$1")
        path = self.p.root / "raw" / "quelle.xlsx"
        wb.save(path)
        return path

    def test_11_excel_no_metadata_no_formulas(self) -> None:
        src = self.make_workbook()
        m = self.p.mapping({"Kunden": {"Nachname": "last-name", "Summe": "number", "Betrag": "number"},
                            "Orte": {"Ort": "city"}})
        code, out, err = run(src, "--mapping", m)
        self.assertEqual(code, 0, err)
        target = self.p.out("quelle-anon.xlsx")
        self.assertTrue(target.is_file())
        wb = openpyxl.load_workbook(target)
        self.assertEqual(wb.sheetnames, ["Kunden", "Orte"])
        self.assertNotEqual(wb.properties.creator, "Erika Musterfrau")
        self.assertNotIn("Quendel", str(wb.properties.title))
        self.assertEqual(list(wb.defined_names), [])
        for ws in wb.worksheets:
            self.assertEqual(ws.sheet_state, "visible")
            for row in ws.iter_rows():
                for c in row:
                    self.assertIsNone(c.comment)
                    self.assertNotEqual(c.data_type, "f")
        self.assertEqual(wb["Kunden"].max_row, 3)
        with zipfile.ZipFile(target) as z:
            blob = b"".join(z.read(n) for n in z.namelist())
        for original in (b"Erika", b"Musterfrau", b"Quendel", b"Faxel", b"Dribbelmann", b"Musterhausen",
                         b"GeheimerName", b"B2*2"):
            self.assertNotIn(original, blob)
        n = wb["Kunden"]["B2"].value
        self.assertIsInstance(n, int)
        self.assertNotEqual(n, 100)
        self.assertEqual(len(str(n)), 3)

    def test_11b_excel_dates_are_replaced_as_dates(self) -> None:
        import datetime
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "P"
        ws.append(["Geburt"])
        ws.append([datetime.date(1980, 5, 17)])
        wb.save(self.p.root / "raw" / "d.xlsx")
        m = self.p.mapping({"P": {"Geburt": "date-of-birth"}})
        self.assertEqual(run(self.p.root / "raw" / "d.xlsx", "--mapping", m)[0], 0)
        v = openpyxl.load_workbook(self.p.out("d-anon.xlsx"))["P"]["A2"].value
        self.assertIsInstance(v, datetime.datetime)
        self.assertLessEqual(abs(v.year - 1980), 2)

    def test_20_excel_without_openpyxl(self) -> None:
        src = self.p.raw("x.xlsx", b"PK\x03\x04 kein Excel")
        m = self.p.mapping({"A": {"B": "keep"}})
        with mock.patch.dict(sys.modules, {"openpyxl": None}):
            code, out, err = run(src, "--mapping", m)
        self.assertEqual(code, 2)
        self.assertIn("openpyxl", err)
        self.assertIn("setup", err)
        self.assertFalse(self.p.out("x-anon.xlsx").exists())


class AnonymizeSqliteTests(unittest.TestCase):
    def setUp(self) -> None:
        self.p = Project()
        self.addCleanup(self.p.close)

    def test_12_sqlite_schema_and_foreign_keys(self) -> None:
        src = self.p.root / "raw" / "shop.sqlite"
        con = sqlite3.connect(src)
        con.executescript(
            "CREATE TABLE kunde (id INTEGER PRIMARY KEY, name TEXT NOT NULL, geheim TEXT);"
            "CREATE TABLE bestellung (nr INTEGER PRIMARY KEY, kunde_id INTEGER NOT NULL REFERENCES kunde(id), betrag REAL);"
            "CREATE INDEX ix_best ON bestellung(kunde_id);"
        )
        con.executemany("INSERT INTO kunde VALUES (?,?,?)", [(100 + i, f"Person Nummer{i}x", "Passwort1") for i in range(5)])
        con.executemany("INSERT INTO bestellung VALUES (?,?,?)", [(7000 + i, 100 + (i % 5), 1.5 + i) for i in range(12)])
        con.commit()
        con.close()
        m = self.p.mapping({
            "kunde": {"id": "id", "name": "full-name", "geheim": "keep"},
            "bestellung": {"nr": "id", "kunde_id": "id", "betrag": "number"},
        })
        code, out, err = run(src, "--mapping", m)
        self.assertEqual(code, 0, err)
        target = self.p.out("shop-anon.sqlite")
        a, b = sqlite3.connect(src), sqlite3.connect(target)
        try:
            for t in ("kunde", "bestellung"):
                self.assertEqual(a.execute(f"PRAGMA table_info({t})").fetchall(),
                                 b.execute(f"PRAGMA table_info({t})").fetchall())
                self.assertEqual(a.execute(f"PRAGMA foreign_key_list({t})").fetchall(),
                                 b.execute(f"PRAGMA foreign_key_list({t})").fetchall())
            self.assertEqual(b.execute("PRAGMA foreign_key_check").fetchall(), [])
            self.assertEqual(b.execute("SELECT count(*) FROM bestellung").fetchone()[0], 12)
            joined = b.execute("SELECT count(*) FROM bestellung JOIN kunde ON kunde.id = bestellung.kunde_id").fetchone()[0]
            self.assertEqual(joined, 12)
            ids = {r[0] for r in b.execute("SELECT id FROM kunde")}
            self.assertFalse(ids & {100, 101, 102, 103, 104})
            names = [r[0] for r in b.execute("SELECT name FROM kunde")]
            self.assertFalse(any("Nummer" in n for n in names))
            self.assertEqual(b.execute("SELECT count(*) FROM sqlite_master WHERE type='index' AND name='ix_best'").fetchone()[0], 1)
        finally:
            a.close()
            b.close()
        self.assertIn("0 Verstöße", out)

    def test_12b_sqlite_drop_column(self) -> None:
        src = self.p.root / "raw" / "d.sqlite"
        con = sqlite3.connect(src)
        con.executescript("CREATE TABLE t (id INTEGER PRIMARY KEY, a TEXT, b TEXT);")
        con.executemany("INSERT INTO t VALUES (?,?,?)", [(1, "Anton Geheim", "xx"), (2, "Berta Geheim", "yy")])
        con.commit()
        con.close()
        m = self.p.mapping({"t": {"id": "id", "a": "full-name", "b": "drop"}})
        self.assertEqual(run(src, "--mapping", m)[0], 0)
        b = sqlite3.connect(self.p.out("d-anon.sqlite"))
        try:
            self.assertEqual([r[1] for r in b.execute("PRAGMA table_info(t)")], ["id", "a"])
        finally:
            b.close()


if __name__ == "__main__":
    unittest.main()
