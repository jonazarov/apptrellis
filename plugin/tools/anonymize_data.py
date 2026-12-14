#!/usr/bin/env python3
# spec: TOL-07
"""anonymize_data.py - Daten anonymisieren (TOL-07).

Ersetzt in CSV-, Excel- und SQLite-Dateien aus ``raw/`` die Werte durch erfundene,
behält dabei die Beziehungen (gleiches Original, gleiches Pseudonym) und legt nur die
anonymisierte Fassung unter ``docs/01-functional/attachments/`` ab. Die
Pseudonymtabelle bleibt in ``raw/``.

Aufruf::

    python anonymize_data.py <Quelldatei> --mapping <Spaltenzuordnung> [--out <Zieldatei>]
                             [--pseudonyms raw/pseudonyms.json] [--force] [--dry-run]

Spaltenzuordnung (JSON, nur Namen aus der Struktur, keine Werte)::

    {"tables": {"<Tabelle oder Blatt>": {"<Spalte>": "<Art>"}}}

Bei CSV heißt die Tabelle wie die Datei ohne Endung.

Arten: first-name, last-name, full-name, email, phone, street, postal-code, city, iban,
date-of-birth, id, number, free-text, keep, drop.

Exitcodes: 0 Erfolg; 1 Spaltenzuordnung unvollständig oder Selbstprüfung hat ein
Original gefunden; 2 Aufruf- oder Lesefehler (u.a. Zusatzpaket fehlt); 3 Pfadregel
verletzt; 4 Ausgabedatei existiert (ohne --force).
"""
from __future__ import annotations

import argparse
import codecs
import csv
import datetime as dt
import decimal
import io
import json
import os
import random
import re
import sqlite3
import sys
import unicodedata
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Sequence

KINDS = (
    "first-name", "last-name", "full-name", "email", "phone", "street", "postal-code",
    "city", "iban", "date-of-birth", "id", "number", "free-text", "keep", "drop",
)
CASE_INSENSITIVE = {"email", "first-name", "last-name", "full-name", "city", "street"}
NOT_REGISTERED = {"free-text", "keep", "drop"}  # nicht in der Pseudonymtabelle
NOT_UNIQUE = {"date-of-birth", "number", "free-text"}  # Doppelungen sind hier natürlich
CSV_SUFFIXES = {".csv", ".tsv", ".txt"}
EXCEL_SUFFIXES = {".xlsx", ".xlsm"}
SQLITE_SUFFIXES = {".db", ".sqlite", ".sqlite3"}
ATTACHMENTS = Path("docs") / "01-functional" / "attachments"
HINT_SETUP = "Bitte /apptrellis:setup ausführen."

FIRST_NAMES = [
    "Alwin", "Brida", "Corvin", "Dagny", "Elmar", "Fenja", "Garwin", "Helja", "Ilmar", "Jorina",
    "Kasimir", "Linnea", "Merten", "Nerea", "Osmund", "Peronja", "Quirin", "Rolva", "Sunniva", "Torben",
    "Ulrika", "Valdis", "Wendeline", "Xaver", "Yrsa", "Zelko", "Arnika", "Bertram", "Cosima", "Dietmar",
    "Edda", "Falko", "Gesa", "Hjalmar", "Imke", "Jarno", "Kathinka", "Lorenz", "Malwine", "Norwin",
    "Odette", "Pelle", "Radmila", "Sigrun", "Tilbert", "Uda", "Vinzenz", "Wiebke", "Yannik", "Zita",
]
LAST_NAMES = [
    "Amselfeld", "Birkenhain", "Dornbusch", "Eichwald", "Felsner", "Gaensler", "Hagedorn", "Immergruen",
    "Jostenrath", "Kieselbach", "Lindhorst", "Moosbrugger", "Nebelung", "Obermoor", "Pfeilstein",
    "Quellmalz", "Rotenfels", "Schilfner", "Tannenzapf", "Unterholz", "Vogelsang", "Weidenmoor",
    "Ahornthal", "Buchenstein", "Distelhof", "Erlenbruch", "Fichtner", "Grauwacke", "Heidelfeld",
    "Ilsenburg", "Juckelfeld", "Kastanienau", "Lerchenmoor", "Mispelhain", "Nussbaumer", "Oleanderhof",
    "Pappelgrund", "Quitterode", "Rosenfels", "Salbeiner", "Thymianer", "Ulmenrath", "Veilchenau",
    "Wacholderer", "Zypressner", "Brombeerer", "Holunderfeld", "Kiefernau", "Mohnfeld", "Wiesenrand",
]
CITIES = [
    "Musterstadt", "Beispielburg", "Nordhafen", "Lindental", "Rabenfurt", "Eulenbach", "Silberau",
    "Kupferstein", "Nebelheim", "Sonnenfeld", "Wolkenstadt", "Mondscheinau", "Birkenfurt", "Kornhausen",
    "Eschenbruck", "Felsenburg", "Glasbach", "Hirschau", "Inselberg", "Jagdfeld", "Kiesstadt",
    "Lavendelau", "Mohnbach", "Nixenstein", "Oberwiesel", "Pilzdorf", "Quellenau", "Rosenthal-Neu",
    "Sandkrug", "Tulpenau",
]
STREETS = [
    "Lindenweg", "Am Muehlbach", "Beispielstrasse", "Rosengasse", "Kastanienallee", "Schulplatz",
    "Gartenring", "Bahnhofsweg", "Birkenstieg", "Eichenpfad", "Fliederweg", "Gaensemarkt", "Hohlweg",
    "Im Wiesengrund", "Jasminstrasse", "Kirchsteig", "Lerchenweg", "Marktgasse", "Nussbaumallee",
    "Obstgartenweg", "Pappelring", "Quellenstrasse", "Ringelblumenweg", "Sonnenhang", "Tannenweg",
    "Ulmenstrasse", "Veilchenpfad", "Waldblick", "Zeisigweg", "Auf dem Huegel",
]
FILLER = [
    "lorem", "ipsum", "dolor", "sitamet", "nulla", "vitae", "morbi", "tempor", "fringilla", "magna",
    "aliqua", "veniam", "nostrud", "ullamco", "laboris", "commodo", "duis", "aute", "irure", "velit",
    "esse", "cillum", "fugiat", "pariatur", "sunt", "culpa", "officia", "deserunt", "mollit", "anim",
]
_TRANSLIT = {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"}


class ToolError(Exception):
    """Aufruf- oder Lesefehler (Exitcode 2)."""


class IncompleteMapping(Exception):
    """Spaltenzuordnung unvollständig (Exitcode 1)."""


class LeakError(Exception):
    """Selbstprüfung hat ein Original in der Ausgabe gefunden (Exitcode 1)."""


# ---------------------------------------------------------------------------
# Pfade
# ---------------------------------------------------------------------------


def find_project_root(start: Path) -> Path:
    for d in [start, *start.parents]:
        if (d / "apptrellis.yaml").is_file():
            return d
    return Path.cwd()


def is_under(path: Path, base: Path) -> bool:
    p = os.path.normcase(str(path.resolve()))
    b = os.path.normcase(str(base.resolve()))
    return p == b or p.startswith(b.rstrip("\\/") + os.sep)


# ---------------------------------------------------------------------------
# Normalisierung und Textform
# ---------------------------------------------------------------------------


def to_text(v: Any) -> str | None:
    """Textform einer Zelle für Vergleiche; None bei Leerem oder nicht textlichem Inhalt."""
    if v is None:
        return None
    if isinstance(v, str):
        return v
    if isinstance(v, (bytes, bytearray)):
        return None
    if isinstance(v, (dt.datetime, dt.date)):
        return v.isoformat()
    return str(v)


def is_empty(v: Any) -> bool:
    return v is None or (isinstance(v, str) and not v.strip())


def norm_key(kind: str, text: str) -> str:
    t = unicodedata.normalize("NFC", text.strip())
    return t.casefold() if kind in CASE_INSENSITIVE else t


def _norm_cell(text: str) -> str:
    return unicodedata.normalize("NFC", text.strip()).casefold()


_TOKEN = re.compile(r"\w+", re.UNICODE)


def _token_key(text: str) -> str:
    return " ".join(_TOKEN.findall(_norm_cell(text)))


class LeakIndex:
    """Menge der Originale (ab drei Zeichen) und Suche in Zellen der Ausgabe."""

    MAX_RUN = 8

    def __init__(self) -> None:
        self.full: set[str] = set()
        self.tokens: set[str] = set()
        self.max_run = 1

    def add(self, text: str) -> None:
        n = _norm_cell(text)
        if len(n) < 3:
            return
        self.full.add(n)
        tk = _token_key(text)
        if len(tk) >= 3 and any(ch.isalpha() for ch in tk):
            self.tokens.add(tk)
            self.max_run = max(self.max_run, min(self.MAX_RUN, tk.count(" ") + 1))

    def leaks(self, text: str) -> bool:
        n = _norm_cell(text)
        if len(n) >= 3 and n in self.full:
            return True
        if not self.tokens:
            return False
        toks = _TOKEN.findall(n)
        for i in range(len(toks)):
            for length in range(1, min(self.max_run, len(toks) - i) + 1):
                run = " ".join(toks[i:i + length])
                if len(run) >= 3 and run in self.tokens:
                    return True
        return False


# ---------------------------------------------------------------------------
# Pseudonymtabelle und Erzeugung erfundener Werte
# ---------------------------------------------------------------------------


def _ascii(s: str) -> str:
    out = "".join(_TRANSLIT.get(c, c) for c in s.lower())
    return "".join(c for c in unicodedata.normalize("NFKD", out) if c.isascii() and (c.isalnum() or c in ".-"))


_DOB_PATTERNS = (
    (re.compile(r"^(\d{1,2})([./-])(\d{1,2})\2(\d{4})(\D.*)?$", re.S), "dmy"),
    (re.compile(r"^(\d{4})([./-])(\d{1,2})\2(\d{1,2})(\D.*)?$", re.S), "ymd"),
    (re.compile(r"^(\d{1,2})\.(\d{1,2})\.(\d{2})(\D.*)?$", re.S), "dmy2"),
)


class Pseudonymizer:
    """Hält die Pseudonymtabelle (Art -> Original -> Pseudonym) und erzeugt neue Werte."""

    def __init__(self, table: dict[str, dict[str, str]], rng: random.Random | None = None) -> None:
        self.table = table
        self.rng = rng or random.Random()
        self.new_count = 0
        self.index = LeakIndex()
        self.used: dict[str, set[str]] = {}
        for kind, entries in table.items():
            self.used.setdefault(kind, set()).update(entries.values())
            for original in entries:
                self.index.add(original)
        self.generators: dict[str, Callable[[str], str]] = {
            "first-name": lambda o: self.rng.choice(FIRST_NAMES),
            "last-name": lambda o: self.rng.choice(LAST_NAMES),
            "full-name": self._full_name,
            "email": self._email,
            "phone": self._phone,
            "street": lambda o: f"{self.rng.choice(STREETS)} {self.rng.randint(1, 150)}",
            "postal-code": lambda o: str(self.rng.randint(10000, 99999)),
            "city": lambda o: self.rng.choice(CITIES),
            "iban": self._iban,
            "date-of-birth": self._date_of_birth,
            "id": self._pattern,
            "number": self._pattern,
            "free-text": self._free_text,
        }

    # -- Erzeugung ---------------------------------------------------------

    def _full_name(self, original: str) -> str:
        first, last = self.rng.choice(FIRST_NAMES), self.rng.choice(LAST_NAMES)
        return f"{last}, {first}" if "," in original else f"{first} {last}"

    def _email(self, original: str) -> str:
        first, last = self.rng.choice(FIRST_NAMES), self.rng.choice(LAST_NAMES)
        return f"{_ascii(first)}.{_ascii(last)}@example.invalid"

    def _phone(self, original: str) -> str:
        area = self.rng.choice(["30", "40", "69", "89", "221", "711"])
        return f"+49 {area} {self.rng.randint(1000000, 9999999)}"

    def _iban(self, original: str) -> str:
        bban = "".join(str(self.rng.randint(0, 9)) for _ in range(18))
        iban = f"DE{98 - int(bban + '131400') % 97:02d}{bban}"
        if " " in original:
            iban = " ".join(iban[i:i + 4] for i in range(0, len(iban), 4))
        return iban

    def _pattern(self, original: str) -> str:
        """Gleiche Stellenzahl: Ziffern und Buchstaben einzeln ersetzen, Trenner bleiben."""
        s = original.strip()
        out: list[str] = []
        first_digit = True
        for ch in s:
            if ch.isdigit():
                lo = 1 if (first_digit and ch != "0") else 0
                out.append(str(self.rng.randint(lo, 9)))
                first_digit = False
            elif ch.isalpha() and ch.isascii():
                c = chr(self.rng.randint(97, 122))
                out.append(c.upper() if ch.isupper() else c)
                first_digit = False
            else:
                out.append(ch)
        return "".join(out)

    def _date_of_birth(self, original: str) -> str:
        s = original.strip()
        for rx, kind in _DOB_PATTERNS:
            m = rx.match(s)
            if not m:
                continue
            g = m.groups()
            delta = self.rng.randint(-2, 2)
            if kind == "dmy":
                d, sep, mo, y, rest = g
                nd = self.rng.randint(1, 12 if sep == "/" else 28)
                nm = self.rng.randint(1, 12)
                return (f"{nd:02d}" if len(d) == 2 else str(nd)) + sep + \
                    (f"{nm:02d}" if len(mo) == 2 else str(nm)) + sep + str(max(1, int(y) + delta)) + (rest or "")
            if kind == "ymd":
                y, sep, mo, d, rest = g
                nd = self.rng.randint(1, 12 if sep == "/" else 28)
                nm = self.rng.randint(1, 12)
                return str(max(1, int(y) + delta)) + sep + \
                    (f"{nm:02d}" if len(mo) == 2 else str(nm)) + sep + \
                    (f"{nd:02d}" if len(d) == 2 else str(nd)) + (rest or "")
            d, mo, y, rest = g
            return f"{self.rng.randint(1, 28):02d}.{self.rng.randint(1, 12):02d}.{(int(y) + delta) % 100:02d}" + (rest or "")
        return f"{self.rng.randint(1, 28):02d}.{self.rng.randint(1, 12):02d}.{self.rng.randint(1950, 2005)}"

    def _free_text(self, original: str) -> str:
        n = len(original.strip())
        text = ""
        while len(text) < n:
            text += self.rng.choice(FILLER) + " "
        return text[:n].rstrip() or "x"

    # -- Zuordnung ---------------------------------------------------------

    def _acceptable(self, kind: str, cand: str, norm: str) -> bool:
        if norm_key(kind, cand) == norm:
            return False
        if kind not in NOT_UNIQUE and cand in self.used.setdefault(kind, set()):
            return False
        return not self.index.leaks(cand)

    def _fallback(self, kind: str, cand: str, n: int) -> str:
        if kind == "email":
            local, _, domain = cand.partition("@")
            return f"{local}{n}@{domain}"
        return f"{cand}{n}"

    def pseudonym(self, kind: str, original: str) -> str:
        norm = norm_key(kind, original)
        entries = self.table.setdefault(kind, {})
        known = entries.get(norm)
        if known is not None:
            return known
        gen = self.generators[kind]
        cand = gen(original)
        for _ in range(60):
            if self._acceptable(kind, cand, norm):
                break
            cand = gen(original)
        else:
            if kind in NOT_UNIQUE and kind != "number":
                raise LeakError(f"Kein unkritischer Ersatzwert für Art {kind} gefunden.")
            n = 2
            while not self._acceptable(kind, self._fallback(kind, cand, n), norm):
                n += 1
                if n > 100000:
                    raise LeakError(f"Kein unkritischer Ersatzwert für Art {kind} gefunden.")
            cand = self._fallback(kind, cand, n)
        entries[norm] = cand
        self.used.setdefault(kind, set()).add(cand)
        self.new_count += 1
        return cand

    def transform(self, kind: str, value: Any) -> Any:
        """Ersetzt einen nicht leeren Wert nach Art; Typ der Zelle bleibt erhalten, soweit möglich."""
        if kind == "keep":
            return value
        if isinstance(value, bool):
            return value
        if isinstance(value, (bytes, bytearray)):
            return None
        if kind == "free-text":
            return self._free_text(to_text(value) or "")
        text = to_text(value) or ""
        if kind == "date-of-birth" and isinstance(value, (dt.date, dt.datetime)):
            return self._fake_date(value)
        pseudo = self.pseudonym(kind, text)
        if isinstance(value, int):
            try:
                return int(pseudo)
            except ValueError:
                return pseudo
        if isinstance(value, (float, decimal.Decimal)):
            try:
                return float(pseudo)
            except ValueError:
                return pseudo
        return pseudo

    def _fake_date(self, value: dt.date) -> dt.date:
        iso = self.pseudonym("date-of-birth", value.isoformat())
        if isinstance(value, dt.datetime):
            fake = dt.date.fromisoformat(iso[:10])
            return dt.datetime.combine(fake, value.time())
        return dt.date.fromisoformat(iso[:10])


# ---------------------------------------------------------------------------
# Quellen (wie TOL-06)
# ---------------------------------------------------------------------------


class TableSource:
    def __init__(self, name: str, header: list[str], rows: Iterable[Sequence[Any]],
                 create_sql: Callable[[set[str]], str] | None = None) -> None:
        self.name = name
        self.header = header
        self.rows = rows
        self.create_sql = create_sql


class CsvFormat:
    def __init__(self, encoding: str, delimiter: str, newline: str, notes: list[str]) -> None:
        self.encoding = encoding
        self.delimiter = delimiter
        self.newline = newline
        self.notes = notes


def detect_encoding(path: Path) -> str:
    with path.open("rb") as fh:
        head = fh.read(4)
    if head.startswith(codecs.BOM_UTF8):
        return "utf-8-sig"
    if head.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        return "utf-16"
    for enc in ("utf-8", "cp1252"):
        decoder = codecs.getincrementaldecoder(enc)()
        try:
            with path.open("rb") as fh:
                while True:
                    chunk = fh.read(1 << 20)
                    if not chunk:
                        decoder.decode(b"", final=True)
                        break
                    decoder.decode(chunk)
            return enc
        except UnicodeDecodeError:
            continue
    return "latin-1"


def detect_delimiter(path: Path, encoding: str) -> str:
    with path.open("r", encoding=encoding, errors="replace", newline="") as fh:
        sample = fh.read(65536)
    if len(sample) == 65536 and "\n" in sample:
        sample = sample[: sample.rindex("\n")]
    best: tuple[float, int, str] | None = None
    for d in (";", ",", "\t", "|"):
        rows = [r for r in csv.reader(io.StringIO(sample), delimiter=d) if r][:20]
        if not rows or len(rows[0]) < 2:
            continue
        counts = [len(r) for r in rows]
        cand = (counts.count(counts[0]) / len(counts), counts[0], d)
        if best is None or (cand[0], cand[1]) > (best[0], best[1]):
            best = cand
    return best[2] if best else ","


def detect_csv_format(path: Path) -> CsvFormat:
    enc = detect_encoding(path)
    with path.open("rb") as fh:
        head = fh.read(8192)
    newline = "\r\n" if b"\r\n" in head else "\n"
    return CsvFormat(enc, detect_delimiter(path, enc), newline, [])


def csv_sources(path: Path, fmt: CsvFormat) -> Iterator[TableSource]:
    csv.field_size_limit(2**31 - 1)

    def rows() -> Iterator[list[str]]:
        with path.open("r", encoding=fmt.encoding, newline="") as fh:
            for row in csv.reader(fh, delimiter=fmt.delimiter):
                if row:
                    yield row

    it = rows()
    header = next(it, None)
    yield TableSource(path.stem, [h.strip() for h in header] if header else [], it)


def _require_openpyxl() -> Any:
    try:
        import openpyxl  # type: ignore[import-not-found]
    except ImportError as exc:
        raise ToolError("Zusatzpaket openpyxl fehlt (für Excel-Dateien nötig). " + HINT_SETUP) from exc
    return openpyxl


def excel_sources(path: Path) -> Iterator[TableSource]:
    openpyxl = _require_openpyxl()
    try:
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)  # data_only: keine Formeln
    except Exception as exc:  # noqa: BLE001
        raise ToolError(f"Excel-Datei nicht lesbar: {type(exc).__name__}") from exc
    try:
        for ws in wb.worksheets:
            raw = ws.iter_rows(values_only=True)
            head = next(raw, None)
            if head is None:
                yield TableSource(ws.title, [], iter(()))
                continue
            width = max((i + 1 for i, h in enumerate(head) if h not in (None, "")), default=0)
            header = [(str(h).strip() if h is not None else "") or f"column-{i + 1}" for i, h in enumerate(head[:width])]
            yield TableSource(ws.title, header, _excel_rows(raw, width))
    finally:
        wb.close()


def _excel_rows(raw: Iterable[Sequence[Any]], width: int) -> Iterator[tuple[Any, ...]]:
    pending = 0
    for row in raw:
        if all(is_empty(c) for c in row):
            pending += 1
            continue
        cells = tuple(row[:width]) + (None,) * max(0, width - len(row))
        for _ in range(pending):
            yield (None,) * width
        pending = 0
        yield cells


def _q(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def _sqlite_create_sql(con: sqlite3.Connection, table: str) -> Callable[[set[str]], str]:
    def build(dropped: set[str]) -> str:
        if not dropped:
            row = con.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()
            if row and row[0]:
                return str(row[0])
        info = con.execute(f"PRAGMA table_info({_q(table)})").fetchall()
        defs: list[str] = []
        pk = sorted((r[5], r[1]) for r in info if r[5] > 0 and r[1] not in dropped)
        for _cid, name, typ, notnull, _dflt, pkpos in info:
            if name in dropped:
                continue
            col = f"{_q(name)} {typ}".rstrip()
            if notnull:
                col += " NOT NULL"
            if len(pk) == 1 and pkpos > 0 and name == pk[0][1]:
                col += " PRIMARY KEY"
            defs.append(col)
        if len(pk) > 1:
            defs.append("PRIMARY KEY (" + ", ".join(_q(n) for _p, n in pk) + ")")
        fks: dict[int, list[tuple[Any, ...]]] = {}
        for r in con.execute(f"PRAGMA foreign_key_list({_q(table)})"):
            fks.setdefault(r[0], []).append(r)
        for group in fks.values():
            if any(r[3] in dropped for r in group):
                continue
            group.sort(key=lambda r: r[1])
            defs.append(
                "FOREIGN KEY (" + ", ".join(_q(r[3]) for r in group) + ") REFERENCES "
                + _q(group[0][2]) + (" (" + ", ".join(_q(r[4]) for r in group if r[4]) + ")" if group[0][4] else "")
            )
        return f"CREATE TABLE {_q(table)} (" + ", ".join(defs) + ")"

    return build


def sqlite_sources(path: Path) -> Iterator[TableSource]:
    try:
        con = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
        tables = [r[0] for r in con.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    except sqlite3.Error as exc:
        raise ToolError(f"SQLite-Datei nicht lesbar: {exc}") from exc
    try:
        for t in tables:
            header = [r[1] for r in con.execute(f"PRAGMA table_info({_q(t)})")]
            yield TableSource(t, header, con.execute(f"SELECT * FROM {_q(t)}"), _sqlite_create_sql(con, t))
    finally:
        con.close()


def sqlite_extras(path: Path) -> tuple[list[str], int]:
    """Indexe mit SQL-Text und Zahl der nicht übernommenen Sichten und Trigger."""
    con = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        idx = [r[0] for r in con.execute("SELECT sql FROM sqlite_master WHERE type='index' AND sql IS NOT NULL")]
        skipped = con.execute("SELECT count(*) FROM sqlite_master WHERE type IN ('view','trigger')").fetchone()[0]
    finally:
        con.close()
    return idx, int(skipped)


# ---------------------------------------------------------------------------
# Schreiber
# ---------------------------------------------------------------------------


class NullWriter:
    def begin_table(self, src: TableSource, header: list[str], dropped: set[str]) -> None: ...
    def write_row(self, row: list[Any]) -> None: ...
    def end_table(self) -> None: ...
    def close(self) -> None: ...


class CsvWriter(NullWriter):
    def __init__(self, tmp: Path, fmt: CsvFormat) -> None:
        self._fh = tmp.open("w", encoding=fmt.encoding, newline="")
        self._w = csv.writer(self._fh, delimiter=fmt.delimiter, lineterminator=fmt.newline)

    def begin_table(self, src: TableSource, header: list[str], dropped: set[str]) -> None:
        self._w.writerow(header)

    def write_row(self, row: list[Any]) -> None:
        self._w.writerow(["" if v is None else v for v in row])

    def close(self) -> None:
        self._fh.close()


class ExcelWriter(NullWriter):
    def __init__(self, tmp: Path) -> None:
        openpyxl = _require_openpyxl()
        from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE  # type: ignore[import-not-found]
        from openpyxl.cell import WriteOnlyCell  # type: ignore[import-not-found]
        self._tmp = tmp
        self._illegal = ILLEGAL_CHARACTERS_RE
        self._cell = WriteOnlyCell
        self._wb = openpyxl.Workbook(write_only=True)
        self._wb.properties.creator = "AppTrellis"
        self._wb.properties.lastModifiedBy = "AppTrellis"
        self._ws: Any = None

    def begin_table(self, src: TableSource, header: list[str], dropped: set[str]) -> None:
        self._ws = self._wb.create_sheet(title=src.name)
        self._ws.append(header)

    def write_row(self, row: list[Any]) -> None:
        out: list[Any] = []
        for v in row:
            if isinstance(v, str):
                v = self._illegal.sub("", v)
                if v.startswith("="):  # Text, keine Formel
                    c = self._cell(self._ws, value=v)
                    c.data_type = "s"
                    v = c
            elif isinstance(v, dt.datetime):
                c = self._cell(self._ws, value=v)
                c.number_format = "DD.MM.YYYY HH:MM:SS"
                v = c
            elif isinstance(v, dt.date):
                c = self._cell(self._ws, value=v)
                c.number_format = "DD.MM.YYYY"
                v = c
            out.append(v)
        self._ws.append(out)

    def close(self) -> None:
        self._wb.save(self._tmp)


class SqliteWriter(NullWriter):
    def __init__(self, tmp: Path) -> None:
        self._con = sqlite3.connect(tmp)
        self._insert = ""
        self._buffer: list[list[Any]] = []

    def begin_table(self, src: TableSource, header: list[str], dropped: set[str]) -> None:
        assert src.create_sql is not None
        self._con.execute(src.create_sql(dropped))
        self._insert = f"INSERT INTO {_q(src.name)} ({', '.join(_q(h) for h in header)}) VALUES ({', '.join('?' * len(header))})"
        self._buffer = []

    def write_row(self, row: list[Any]) -> None:
        self._buffer.append(row)
        if len(self._buffer) >= 1000:
            self._flush()

    def _flush(self) -> None:
        if self._buffer:
            self._con.executemany(self._insert, self._buffer)
            self._buffer = []

    def end_table(self) -> None:
        self._flush()

    def add_indexes(self, statements: list[str], notes: list[str]) -> None:
        for sql in statements:
            try:
                self._con.execute(sql)
            except sqlite3.Error:
                notes.append("Ein Index wurde nicht übernommen (betrifft entfallene Spalte).")

    def foreign_key_violations(self) -> int:
        return len(self._con.execute("PRAGMA foreign_key_check").fetchall())

    def close(self) -> None:
        self._con.commit()
        self._con.close()


# ---------------------------------------------------------------------------
# Ablauf
# ---------------------------------------------------------------------------


def load_mapping(path: Path) -> dict[str, dict[str, str]]:
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except OSError as exc:
        raise ToolError(f"Spaltenzuordnung nicht lesbar: {exc.strerror or exc}") from exc
    except ValueError as exc:
        raise ToolError("Spaltenzuordnung ist kein gültiges JSON.") from exc
    tables = data.get("tables") if isinstance(data, dict) else None
    if not isinstance(tables, dict):
        raise ToolError('Spaltenzuordnung braucht den Aufbau {"tables": {"<Tabelle>": {"<Spalte>": "<Art>"}}}.')
    result: dict[str, dict[str, str]] = {}
    for tname, cols in tables.items():
        if not isinstance(cols, dict):
            raise ToolError(f"Spaltenzuordnung: Tabelle {tname!r} muss eine Zuordnung Spalte -> Art sein.")
        for cname, kind in cols.items():
            if kind not in KINDS:
                raise ToolError(f"Spaltenzuordnung: Art {kind!r} (Tabelle {tname!r}, Spalte {cname!r}) ist unbekannt.")
        result[tname] = dict(cols)
    return result


def load_pseudonyms(path: Path) -> dict[str, dict[str, str]]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ToolError("Pseudonymtabelle nicht lesbar.") from exc
    if not isinstance(data, dict) or not all(isinstance(v, dict) for v in data.values()):
        raise ToolError("Pseudonymtabelle hat ein unerwartetes Format.")
    return {k: {str(a): str(b) for a, b in v.items()} for k, v in data.items()}


def save_pseudonyms(path: Path, table: dict[str, dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(table, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    os.replace(tmp, path)


def open_tables(path: Path, fmt: CsvFormat | None) -> Iterator[TableSource]:
    suffix = path.suffix.lower()
    if suffix in CSV_SUFFIXES:
        assert fmt is not None
        yield from csv_sources(path, fmt)
    elif suffix in EXCEL_SUFFIXES:
        yield from excel_sources(path)
    else:
        yield from sqlite_sources(path)


def resolve_columns(src: TableSource, mapping: dict[str, dict[str, str]], single_csv: bool) -> dict[str, str] | None:
    cols = mapping.get(src.name)
    if cols is None and single_csv and len(mapping) == 1:
        cols = next(iter(mapping.values()))
    return cols


def check_mapping(path: Path, fmt: CsvFormat | None, mapping: dict[str, dict[str, str]],
                  notes: list[str]) -> None:
    """Jede Spalte der Quelle braucht eine Art (sonst Abbruch)."""
    single_csv = path.suffix.lower() in CSV_SUFFIXES
    missing: list[str] = []
    seen_tables: set[str] = set()
    for src in open_tables(path, fmt):
        cols = resolve_columns(src, mapping, single_csv)
        if cols is None:
            missing.append(f"Tabelle {src.name!r} fehlt in der Spaltenzuordnung")
            continue
        seen_tables.add(src.name)
        for h in src.header:
            if h not in cols:
                missing.append(f"Tabelle {src.name!r}, Spalte {h!r}")
        for extra in cols:
            if extra not in src.header:
                notes.append(f"Spalte {extra!r} der Tabelle {src.name!r} steht in der Zuordnung, aber nicht in der Quelle.")
    if missing:
        raise IncompleteMapping("Spaltenzuordnung unvollständig: " + "; ".join(missing))


class ColumnReport:
    def __init__(self, kind: str) -> None:
        self.kind = kind
        self.replaced = 0
        self.empty = 0
        self.dropped = 0
        self.kept = 0


def run_pipeline(path: Path, fmt: CsvFormat | None, mapping: dict[str, dict[str, str]],
                 pseud: Pseudonymizer, writer: NullWriter, notes: list[str]) -> dict[str, tuple[int, dict[str, ColumnReport]]]:
    single_csv = path.suffix.lower() in CSV_SUFFIXES
    # Durchlauf 1: alle Originale sammeln, damit kein Pseudonym einem Original gleicht
    for src in open_tables(path, fmt):
        cols = resolve_columns(src, mapping, single_csv) or {}
        kinds = [cols.get(h, "drop") for h in src.header]
        watch = [i for i, k in enumerate(kinds) if k not in NOT_REGISTERED]
        for row in src.rows:
            for i in watch:
                if i < len(row):
                    text = to_text(row[i])
                    if text is not None and text.strip() and not isinstance(row[i], bool):
                        pseud.index.add(text)
    # Durchlauf 2: ersetzen, schreiben, Selbstprüfung je Zelle
    report: dict[str, tuple[int, dict[str, ColumnReport]]] = {}
    for src in open_tables(path, fmt):
        cols = resolve_columns(src, mapping, single_csv) or {}
        kinds = [cols[h] for h in src.header]
        keep_idx = [i for i, k in enumerate(kinds) if k != "drop"]
        dropped = {src.header[i] for i, k in enumerate(kinds) if k == "drop"}
        out_header = [src.header[i] for i in keep_idx]
        stats = {h: ColumnReport(k) for h, k in zip(src.header, kinds)}
        writer.begin_table(src, out_header, dropped)
        rows = 0
        for row in src.rows:
            rows += 1
            out: list[Any] = []
            for i, h in enumerate(src.header):
                value = row[i] if i < len(row) else None
                kind = kinds[i]
                st = stats[h]
                if kind == "drop":
                    st.dropped += 1
                    continue
                if is_empty(value):
                    st.empty += 1
                    out.append(value if value is None else "")
                    continue
                new = pseud.transform(kind, value)
                if kind == "keep":
                    st.kept += 1
                else:
                    st.replaced += 1
                text = to_text(new)
                if text is not None and pseud.index.leaks(text):
                    raise LeakError(f"Tabelle {src.name!r}, Spalte {h!r}: Die Ausgabe enthält einen Originalwert.")
                out.append(new)
            writer.write_row(out)
        writer.end_table()
        report[src.name] = (rows, stats)
    return report


def format_report(report: dict[str, tuple[int, dict[str, ColumnReport]]], new_pseudonyms: int,
                  notes: list[str], dry_run: bool, out_rel: str | None) -> str:
    lines: list[str] = []
    for tname, (rows, stats) in report.items():
        lines.append(f"Tabelle {tname}: {rows} Zeilen")
        for cname, st in stats.items():
            if st.kind == "drop":
                lines.append(f"  {cname}: drop, entfallen {st.dropped}")
            elif st.kind == "keep":
                lines.append(f"  {cname}: keep, unverändert {st.kept}, leer {st.empty}")
            else:
                lines.append(f"  {cname}: {st.kind}, ersetzt {st.replaced}, leer {st.empty}")
    lines.append(f"Neue Pseudonyme: {new_pseudonyms}")
    lines.append("Selbstprüfung: bestanden")
    for n in notes:
        lines.append(f"Hinweis: {n}")
    if dry_run:
        lines.append("Trockenlauf: es wurde nichts geschrieben (weder Ausgabe noch Pseudonymtabelle).")
    elif out_rel:
        lines.append(f"Ausgabe: {out_rel}")
    return "\n".join(lines)


def _rel(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def _use_utf8() -> None:
    """Ausgabe auf UTF-8 umstellen (Windows-Konsolen), nur wenn möglich."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass


def main(argv: list[str] | None = None, rng: random.Random | None = None) -> int:
    _use_utf8()
    parser = argparse.ArgumentParser(prog="anonymize_data.py", description="Daten anonymisieren.")
    parser.add_argument("source")
    parser.add_argument("--mapping", required=True)
    parser.add_argument("--out")
    parser.add_argument("--pseudonyms")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0

    source = Path(args.source)
    root = find_project_root(source.resolve().parent)
    raw = root / "raw"
    attachments = root / ATTACHMENTS
    pseud_path = Path(args.pseudonyms) if args.pseudonyms else raw / "pseudonyms.json"
    suffix = source.suffix.lower()
    default_out = attachments / f"{source.stem}-anon{source.suffix}"
    out_path = Path(args.out) if args.out else default_out

    # 1. Pfadregeln
    problems = []
    if not is_under(source, raw):
        problems.append("Die Quelldatei liegt nicht unter raw/.")
    if not is_under(pseud_path, raw):
        problems.append("Die Pseudonymtabelle liegt nicht unter raw/.")
    if is_under(out_path, raw):
        problems.append("Die Ausgabe darf nicht unter raw/ liegen.")
    elif not is_under(out_path, attachments):
        problems.append("Die Ausgabe muss unter docs/01-functional/attachments/ liegen.")
    if problems:
        print("Fehler: " + " ".join(problems), file=sys.stderr)
        return 3

    try:
        if not source.is_file():
            raise ToolError(f"Quelldatei nicht gefunden: {source}")
        if suffix not in CSV_SUFFIXES | EXCEL_SUFFIXES | SQLITE_SUFFIXES:
            raise ToolError(f"Unbekannte Dateiendung: {source.suffix or '(keine)'}")
        if suffix in EXCEL_SUFFIXES:
            _require_openpyxl()
        mapping = load_mapping(Path(args.mapping))
        table = load_pseudonyms(pseud_path)
    except ToolError as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return 2

    if out_path.exists() and not args.force and not args.dry_run:
        print(f"Fehler: Die Ausgabedatei existiert bereits ({_rel(out_path, root)}). Mit --force überschreiben.",
              file=sys.stderr)
        return 4

    notes: list[str] = []
    tmp_out = out_path.with_name(out_path.stem + ".anon-tmp" + out_path.suffix)
    writer: NullWriter = NullWriter()
    try:
        fmt = detect_csv_format(source) if suffix in CSV_SUFFIXES else None
        try:
            check_mapping(source, fmt, mapping, notes)
        except IncompleteMapping as exc:
            print(f"Fehler: {exc}", file=sys.stderr)
            return 1
        pseud = Pseudonymizer(table, rng)
        if not args.dry_run:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            if tmp_out.exists():
                tmp_out.unlink()
            if suffix in CSV_SUFFIXES:
                assert fmt is not None
                writer = CsvWriter(tmp_out, fmt)
            elif suffix in EXCEL_SUFFIXES:
                writer = ExcelWriter(tmp_out)
                notes.append("Excel: Zellen rechts der letzten Kopfzelle werden nicht übernommen; "
                             "Formeln, Namen, Kommentare und Dokumenteigenschaften der Quelle entfallen.")
            else:
                writer = SqliteWriter(tmp_out)
        report = run_pipeline(source, fmt, mapping, pseud, writer, notes)
        if isinstance(writer, SqliteWriter):
            indexes, skipped = sqlite_extras(source)
            writer.add_indexes(indexes, notes)
            if skipped:
                notes.append(f"{skipped} Sicht(en) oder Trigger der Quelle wurden nicht übernommen.")
            notes.append(f"Fremdschlüsselprüfung der Ausgabe: {writer.foreign_key_violations()} Verstöße.")
        writer.close()
        if not args.dry_run:
            os.replace(tmp_out, out_path)
            save_pseudonyms(pseud_path, table)
    except LeakError as exc:
        _discard(writer, tmp_out)
        print(f"Fehler: Selbstprüfung nicht bestanden. {exc} Es wurde keine Ausgabe geschrieben.", file=sys.stderr)
        return 1
    except ToolError as exc:
        _discard(writer, tmp_out)
        print(f"Fehler: {exc}", file=sys.stderr)
        return 2
    except (OSError, UnicodeError, csv.Error, sqlite3.Error) as exc:
        _discard(writer, tmp_out)
        print(f"Fehler: Datei nicht les- oder schreibbar ({type(exc).__name__}).", file=sys.stderr)
        return 2
    print(format_report(report, pseud.new_count, notes, args.dry_run,
                        None if args.dry_run else _rel(out_path, root)))
    return 0


def _discard(writer: NullWriter, tmp: Path) -> None:
    try:
        writer.close()
    except Exception:  # noqa: BLE001 - Aufräumen darf nicht scheitern
        pass
    try:
        if tmp.exists():
            tmp.unlink()
    except OSError:
        pass


if __name__ == "__main__":
    sys.exit(main())
