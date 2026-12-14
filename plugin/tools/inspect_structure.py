#!/usr/bin/env python3
# spec: TOL-06
"""inspect_structure.py - Struktur von Daten auslesen (TOL-06).

Liest aus CSV-, Excel- und SQLite-Dateien in ``raw/`` nur die Struktur (Tabellen,
Spaltenköpfe, Datentypen, Kennzahlen), niemals Werte.

Aufruf::

    python inspect_structure.py <Datei> [--header-row N] [--delimiter ;]
                                [--encoding utf-8] [--format json|text]

Exitcodes: 0 Erfolg; 1 Warnung (Kopfzeile enthält Daten); 2 Aufruf- oder
Lesefehler (u.a. Zusatzpaket fehlt); 3 Datei liegt nicht unter ``raw/``.
Das Werkzeug schreibt keine Dateien.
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
import re
import sqlite3
import sys
from pathlib import Path
from typing import Any, Iterable, Iterator, Sequence

CSV_SUFFIXES = {".csv", ".tsv", ".txt"}
EXCEL_SUFFIXES = {".xlsx", ".xlsm"}
SQLITE_SUFFIXES = {".db", ".sqlite", ".sqlite3"}

DISTINCT_CAP = 2_000_000  # je Spalte gemerkte Hashwerte (Speichergrenze)
RELATION_MIN_OVERLAP = 50.0  # Prozent
HINT_SETUP = "Bitte /apptrellis:setup ausführen."


class ToolError(Exception):
    """Aufruf- oder Lesefehler (Exitcode 2)."""


# ---------------------------------------------------------------------------
# Pfade
# ---------------------------------------------------------------------------


def find_project_root(start: Path) -> Path:
    """Projektwurzel: nächster Ordner mit apptrellis.yaml oberhalb von start, sonst Arbeitsverzeichnis."""
    for d in [start, *start.parents]:
        if (d / "apptrellis.yaml").is_file():
            return d
    return Path.cwd()


def is_under(path: Path, base: Path) -> bool:
    p = os.path.normcase(str(path.resolve()))
    b = os.path.normcase(str(base.resolve()))
    return p == b or p.startswith(b.rstrip("\\/") + os.sep)


# ---------------------------------------------------------------------------
# Zellen klassifizieren (nur Muster, keine Werte)
# ---------------------------------------------------------------------------

_BOOL_WORDS = {"true", "false", "ja", "nein", "yes", "no", "wahr", "falsch"}
_INT = re.compile(r"^[+-]?\d+$")
_DEC = re.compile(r"^[+-]?(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d+)$|^[+-]?\d+\.\d+$|^[+-]?\d{1,3}(?:,\d{3})+\.\d+$")
_DATE_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"^(\d{1,2})\.(\d{1,2})\.(\d{4})$"), "TT.MM.JJJJ"),
    (re.compile(r"^(\d{1,2})\.(\d{1,2})\.(\d{2})$"), "TT.MM.JJ"),
    (re.compile(r"^(\d{4})-(\d{2})-(\d{2})$"), "JJJJ-MM-TT"),
    (re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$"), "TT/MM/JJJJ"),
    (re.compile(r"^(\d{4})/(\d{2})/(\d{2})$"), "JJJJ/MM/TT"),
    (re.compile(r"^(\d{1,2})-(\d{1,2})-(\d{4})$"), "TT-MM-JJJJ"),
]
_TIME = re.compile(r"^(\d{1,2}):(\d{2})(:\d{2})?$")
_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_PHONE = re.compile(r"^(?:\+|00|0)\d[\d\s/().-]{5,}$")
_IBAN = re.compile(r"^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$")
_NAME = re.compile(
    r"^[A-ZÄÖÜ][a-zäöüßé'-]+(?:[ -][A-ZÄÖÜ][a-zäöüßé'.-]+)+$|^[A-ZÄÖÜ][a-zäöüßé'-]+, [A-ZÄÖÜ][a-zäöüßé'.-]+$"
)
LOOKS_LIKE_ORDER = ("email", "iban", "phone", "postal-code", "name")


def _plausible_date(pattern_name: str, groups: tuple[str, ...]) -> bool:
    a, b, c = (int(g) for g in groups)
    if pattern_name.startswith("JJJJ"):
        year, month, day = a, b, c
    else:
        day, month, year = a, b, c
        if pattern_name.startswith("TT/") and month > 12 >= day:  # MM/TT/JJJJ
            day, month = month, day
    return 1 <= month <= 12 and 1 <= day <= 31 and year >= 0


def date_format_of(s: str) -> tuple[str, str] | None:
    """(Art, Muster) für ein Datum oder Datum mit Uhrzeit, sonst None."""
    date_part, time_part = s, None
    if " " in s or "T" in s:
        sep = " " if " " in s else "T"
        date_part, _, time_part = s.partition(sep)
    for rx, name in _DATE_PATTERNS:
        m = rx.match(date_part)
        if m and _plausible_date(name, m.groups()):
            if time_part is None:
                return "date", name
            t = _TIME.match(time_part)
            if t:
                suffix = "HH:MM:SS" if t.group(3) else "HH:MM"
                return "datetime", f"{name}{'T' if 'T' in s else ' '}{suffix}"
            return None
    return None


def classify_str(s: str) -> tuple[str, str | None]:
    low = s.lower()
    if low in _BOOL_WORDS:
        return "boolean", None
    if _INT.match(s):
        return "integer", None
    if _DEC.match(s):
        return "decimal", None
    d = date_format_of(s)
    if d is not None:
        return d
    return "text", None


def classify_cell(v: Any) -> tuple[str, str | None, str] | None:
    """(Art, Datumsmuster, Text für Vergleich) oder None bei leerer Zelle."""
    if v is None:
        return None
    if isinstance(v, str):
        s = v.strip()
        if not s:
            return None
        kind, fmt = classify_str(s)
        return kind, fmt, s
    if isinstance(v, bool):
        return "boolean", None, str(v)
    if isinstance(v, int):
        return "integer", None, str(v)
    if isinstance(v, (float, decimal.Decimal)):
        if isinstance(v, float) and v.is_integer():
            return "decimal", None, str(int(v))
        return "decimal", None, str(v)
    if isinstance(v, dt.datetime):
        if v.time() == dt.time(0):
            return "date", "JJJJ-MM-TT", v.date().isoformat()
        return "datetime", "JJJJ-MM-TT HH:MM:SS", v.isoformat()
    if isinstance(v, dt.date):
        return "date", "JJJJ-MM-TT", v.isoformat()
    if isinstance(v, (bytes, bytearray)):
        return "text", None, "\x00" * len(v)
    return "text", None, str(v).strip() or "?"


def looks_like(text: str) -> str | None:
    """Muster-Hinweis für einen Text (nur Format, kein Wert)."""
    n = len(text)
    if "@" in text and _EMAIL.match(text):
        return "email"
    if n >= 15 and text[:2].isalpha() and _IBAN.match(text.replace(" ", "")):
        return "iban"
    if n >= 7 and text[0] in "+0" and _PHONE.match(text):
        digits = sum(ch.isdigit() for ch in text)
        if 7 <= digits <= 15:
            return "phone"
    if n == 5 and text.isdigit():
        return "postal-code"
    if n >= 5 and text[0].isupper() and (" " in text or "," in text or "-" in text) and _NAME.match(text):
        return "name"
    return None


class ColumnStats:
    """Streaming-Kennzahlen einer Spalte; hält keine Werte (nur Hashwerte der Wertemenge)."""

    __slots__ = ("kinds", "max_len", "empty", "total", "hashes", "non_empty", "formats", "likes", "capped")

    def __init__(self) -> None:
        self.kinds: set[str] = set()
        self.max_len = 0
        self.empty = 0
        self.total = 0
        self.non_empty = 0
        self.hashes: set[int] = set()
        self.formats: set[str] = set()
        self.likes: dict[str, int] = {}
        self.capped = False

    def add(self, value: Any) -> None:
        self.total += 1
        c = classify_cell(value)
        if c is None:
            self.empty += 1
            return
        kind, fmt, text = c
        self.non_empty += 1
        self.kinds.add(kind)
        if fmt is not None:
            self.formats.add(fmt)
        if kind == "text":
            ln = len(text)
            if ln > self.max_len:
                self.max_len = ln
        if kind in ("text", "integer"):
            ll = looks_like(text)
            if ll is not None:
                self.likes[ll] = self.likes.get(ll, 0) + 1
        if not self.capped:
            if len(self.hashes) >= DISTINCT_CAP:
                self.capped = True
            else:
                self.hashes.add(hash(text))

    @property
    def type_name(self) -> str:
        k = self.kinds
        if not k:
            return "empty"
        if len(k) == 1:
            return next(iter(k))
        if k == {"integer", "decimal"}:
            return "decimal"
        if k == {"date", "datetime"}:
            return "datetime"
        return "mixed"

    @property
    def unique(self) -> bool:
        return not self.capped and self.non_empty > 0 and len(self.hashes) == self.non_empty

    def looks_like_hint(self) -> str | None:
        if self.non_empty == 0:
            return None
        for name in LOOKS_LIKE_ORDER:
            if self.likes.get(name, 0) / self.non_empty >= 0.8:
                return name
        return None

    def to_json(self, name: str) -> dict[str, Any]:
        t = self.type_name
        return {
            "name": name,
            "type": t,
            "max-length": self.max_len if t == "text" else None,
            "empty-percent": round(100.0 * self.empty / self.total, 1) if self.total else 0.0,
            "unique": self.unique,
            "distinct": len(self.hashes),
            "format": ", ".join(sorted(self.formats)) if self.formats else None,
            "looks-like": self.looks_like_hint(),
        }


# ---------------------------------------------------------------------------
# Quellen: CSV, Excel, SQLite
# ---------------------------------------------------------------------------


class TableSource:
    def __init__(self, name: str, header: list[str], rows: Iterable[Sequence[Any]]) -> None:
        self.name = name
        self.header = header
        self.rows = rows


def detect_encoding(path: Path) -> str:
    """Kodierung erkennen: BOM, sonst UTF-8 (ganze Datei in Blöcken), sonst Windows-1252."""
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


def detect_delimiter(path: Path, encoding: str) -> tuple[str, bool]:
    """Trennzeichen erkennen. Rückgabe (Zeichen, sicher)."""
    with path.open("r", encoding=encoding, errors="replace", newline="") as fh:
        sample = fh.read(65536)
    if len(sample) == 65536 and "\n" in sample:
        sample = sample[: sample.rindex("\n")]
    best: tuple[float, int, str] | None = None
    for d in (";", ",", "\t", "|"):
        rows = [r for r in csv.reader(io.StringIO(sample), delimiter=d) if r][:20]
        if not rows:
            continue
        counts = [len(r) for r in rows]
        if counts[0] < 2:
            continue
        share = counts.count(counts[0]) / len(counts)
        cand = (share, counts[0], d)
        if best is None or (cand[0], cand[1]) > (best[0], best[1]):
            best = cand
    if best is None:
        return ",", False
    return best[2], best[0] >= 0.9


def _delimiter_arg(value: str) -> str:
    return {"\\t": "\t", "tab": "\t"}.get(value.lower(), value)


def csv_source(path: Path, header_row: int, delimiter: str | None, encoding: str | None,
               notes: list[str]) -> TableSource:
    enc = encoding
    if enc is None:
        enc = detect_encoding(path)
        notes.append(f"Zeichenkodierung nicht angegeben, erkannt: {enc}")
    try:
        codecs.lookup(enc)
    except LookupError as exc:
        raise ToolError(f"Unbekannte Zeichenkodierung: {enc}") from exc
    delim = delimiter
    if delim is None:
        delim, sure = detect_delimiter(path, enc)
        notes.append(f"Trennzeichen nicht angegeben, erkannt: {delim!r}")
        if not sure:
            notes.append("Trennzeichen unsicher: bitte --delimiter angeben.")
    if len(delim) != 1:
        raise ToolError("--delimiter muss genau ein Zeichen sein.")
    csv.field_size_limit(2**31 - 1)

    def rows() -> Iterator[list[str]]:
        with path.open("r", encoding=enc, newline="") as fh:
            reader = csv.reader(fh, delimiter=delim)
            for i, row in enumerate(reader, start=1):
                if i < header_row or not row:
                    continue
                yield row

    it = rows()
    try:
        header = next(it)
    except StopIteration:
        return TableSource(path.stem, [], iter(()))
    return TableSource(path.stem, [h.strip() for h in header], it)


def excel_sources(path: Path, header_row: int) -> Iterator[TableSource]:
    try:
        import openpyxl  # type: ignore[import-not-found]
    except ImportError as exc:
        raise ToolError("Zusatzpaket openpyxl fehlt (für Excel-Dateien nötig). " + HINT_SETUP) from exc
    try:
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    except Exception as exc:  # noqa: BLE001
        raise ToolError(f"Excel-Datei nicht lesbar: {type(exc).__name__}") from exc
    try:
        for ws in wb.worksheets:
            raw = ws.iter_rows(values_only=True)
            for _ in range(header_row - 1):
                next(raw, None)
            head = next(raw, None)
            if head is None:
                yield TableSource(ws.title, [], iter(()))
                continue
            width = max((i + 1 for i, h in enumerate(head) if h not in (None, "")), default=0)
            header = [_header_text(h, i) for i, h in enumerate(head[:width])]
            yield TableSource(ws.title, header, _excel_rows(raw, width))
    finally:
        wb.close()


def _header_text(h: Any, i: int) -> str:
    s = "" if h is None else str(h).strip()
    return s or f"column-{i + 1}"


def _excel_rows(raw: Iterable[Sequence[Any]], width: int) -> Iterator[tuple[Any, ...]]:
    pending = 0  # leere Zeilen werden erst gezählt, wenn danach Daten folgen
    for row in raw:
        cells = tuple(row[:width]) + (None,) * max(0, width - len(row))
        if all(c is None or (isinstance(c, str) and not c.strip()) for c in row):
            pending += 1
            continue
        for _ in range(pending):
            yield (None,) * width
        pending = 0
        yield cells


def _quote_ident(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def sqlite_sources(path: Path) -> Iterator[TableSource]:
    try:
        con = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
        tables = [
            r[0]
            for r in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
            )
        ]
    except sqlite3.Error as exc:
        raise ToolError(f"SQLite-Datei nicht lesbar: {exc}") from exc
    try:
        for t in tables:
            header = [r[1] for r in con.execute(f"PRAGMA table_info({_quote_ident(t)})")]
            cur = con.execute(f"SELECT * FROM {_quote_ident(t)}")
            yield TableSource(t, header, cur)
    finally:
        con.close()


def open_sources(path: Path, header_row: int, delimiter: str | None, encoding: str | None,
                 notes: list[str]) -> Iterator[TableSource]:
    suffix = path.suffix.lower()
    if suffix in CSV_SUFFIXES:
        yield csv_source(path, header_row, delimiter, encoding, notes)
    elif suffix in EXCEL_SUFFIXES:
        yield from excel_sources(path, header_row)
    elif suffix in SQLITE_SUFFIXES:
        yield from sqlite_sources(path)
    else:
        raise ToolError(f"Unbekannte Dateiendung: {path.suffix or '(keine)'}")


# ---------------------------------------------------------------------------
# Auswertung
# ---------------------------------------------------------------------------


def header_is_suspect(header: Sequence[str]) -> bool:
    for h in header:
        if h and looks_like(h.strip()) in ("email", "phone", "iban"):
            return True
    return False


def analyze(sources: Iterable[TableSource], warnings: list[str]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], bool]:
    tables: list[dict[str, Any]] = []
    columns_for_relations: list[tuple[str, str, ColumnStats]] = []
    suspect = False
    for src in sources:
        header = list(src.header)
        hide = header_is_suspect(header)
        if hide:
            suspect = True
            warnings.append(
                f"Tabelle {src.name!r}: Kopfzeile enthält Daten (E-Mail, Telefon oder IBAN). "
                "Köpfe werden nicht ausgegeben; Option --header-row prüfen. "
                "Das Ergebnis dem Modell nicht zeigen."
            )
            header = [f"column-{i + 1}" for i in range(len(header))]
        stats = [ColumnStats() for _ in header]
        n = len(header)
        rows = 0
        for row in src.rows:
            rows += 1
            for i in range(n):
                stats[i].add(row[i] if i < len(row) else None)
        for name, st in zip(header, stats):
            if st.capped:
                warnings.append(
                    f"Tabelle {src.name!r}, Spalte {name!r}: Zahl verschiedener Werte nur bis {DISTINCT_CAP} gezählt."
                    if not hide
                    else f"Tabelle {src.name!r}: eine Spalte hat mehr als {DISTINCT_CAP} verschiedene Werte."
                )
            columns_for_relations.append((src.name, name, st))
        tables.append({"name": src.name, "rows": rows,
                       "columns": [st.to_json(nm) for nm, st in zip(header, stats)]})
    return tables, find_relations(columns_for_relations), suspect


def find_relations(cols: list[tuple[str, str, ColumnStats]]) -> list[dict[str, Any]]:
    """Kandidaten für Beziehungen: nur die Überlappung der Wertemengen in Prozent."""
    usable = [
        (t, c, st)
        for t, c, st in cols
        if st.type_name in ("text", "integer") and not st.capped and len(st.hashes) >= 2
    ]
    rels: list[dict[str, Any]] = []
    for i, (ta, ca, sa) in enumerate(usable):
        for tb, cb, sb in usable[i + 1:]:
            if sa.type_name != sb.type_name:
                continue
            inter = len(sa.hashes & sb.hashes)
            if inter == 0:
                continue
            for (tf, cf, sf), (tt, ct, st_to) in (((ta, ca, sa), (tb, cb, sb)), ((tb, cb, sb), (ta, ca, sa))):
                pct = 100.0 * inter / len(sf.hashes)
                if st_to.unique and pct >= RELATION_MIN_OVERLAP:
                    rels.append({"from": f"{tf}.{cf}", "to": f"{tt}.{ct}", "overlap-percent": round(pct, 1)})
    rels.sort(key=lambda r: (-r["overlap-percent"], r["from"], r["to"]))
    return rels


def format_text(result: dict[str, Any]) -> str:
    lines: list[str] = []
    for t in result["tables"]:
        lines.append(f"Tabelle {t['name']} ({t['rows']} Zeilen)")
        head = ("Spalte", "Typ", "Länge", "Leer %", "Eindeutig", "Verschieden", "Format", "Ähnlich wie")
        rows = [head]
        for c in t["columns"]:
            rows.append((
                c["name"], c["type"], "" if c["max-length"] is None else str(c["max-length"]),
                str(c["empty-percent"]), "ja" if c["unique"] else "nein", str(c["distinct"]),
                c["format"] or "", c["looks-like"] or "",
            ))
        widths = [max(len(r[i]) for r in rows) for i in range(len(head))]
        for r in rows:
            lines.append("  " + "  ".join(v.ljust(widths[i]) for i, v in enumerate(r)).rstrip())
        lines.append("")
    if result["relations"]:
        lines.append("Beziehungskandidaten (Überlappung der Wertemengen)")
        for r in result["relations"]:
            lines.append(f"  {r['from']} -> {r['to']}  {r['overlap-percent']} %")
        lines.append("")
    for w in result["warnings"]:
        lines.append(f"Warnung: {w}")
    for n in result["notes"]:
        lines.append(f"Hinweis: {n}")
    return "\n".join(lines).rstrip()


def _use_utf8() -> None:
    """Ausgabe auf UTF-8 umstellen (Windows-Konsolen), nur wenn möglich."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass


def main(argv: list[str] | None = None) -> int:
    _use_utf8()
    parser = argparse.ArgumentParser(prog="inspect_structure.py", description="Struktur von Daten auslesen (keine Werte).")
    parser.add_argument("file")
    parser.add_argument("--header-row", type=int, default=1)
    parser.add_argument("--delimiter")
    parser.add_argument("--encoding")
    parser.add_argument("--format", choices=("json", "text"), default="json")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0
    if args.header_row < 1:
        print("Fehler: --header-row muss mindestens 1 sein.", file=sys.stderr)
        return 2
    path = Path(args.file)
    root = find_project_root(path.resolve().parent)
    if not is_under(path, root / "raw"):
        print("Fehler: Die Datei liegt nicht unter raw/.", file=sys.stderr)
        return 3
    if not path.is_file():
        print(f"Fehler: Datei nicht gefunden: {path}", file=sys.stderr)
        return 2
    suffix = path.suffix.lower()
    if suffix not in CSV_SUFFIXES | EXCEL_SUFFIXES | SQLITE_SUFFIXES:
        print(f"Fehler: Unbekannte Dateiendung: {path.suffix or '(keine)'}", file=sys.stderr)
        return 2
    notes: list[str] = []
    warnings: list[str] = []
    delimiter = _delimiter_arg(args.delimiter) if args.delimiter else None
    try:
        tables, relations, suspect = analyze(
            open_sources(path, args.header_row, delimiter, args.encoding, notes), warnings
        )
    except ToolError as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return 2
    except (OSError, UnicodeError, csv.Error, sqlite3.Error) as exc:
        print(f"Fehler: Datei nicht lesbar ({type(exc).__name__}).", file=sys.stderr)
        return 2
    result = {"tables": tables, "relations": relations, "warnings": warnings, "notes": notes}
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.format == "json" else format_text(result))
    return 1 if suspect else 0


if __name__ == "__main__":
    sys.exit(main())
