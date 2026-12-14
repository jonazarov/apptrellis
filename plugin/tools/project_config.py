#!/usr/bin/env python3
# spec: TOL-04
"""Projektkonfiguration ``apptrellis.yaml`` lesen und schreiben (TOL-04).

Aufruf:
    python project_config.py show  [--root R] [--format text|json]
    python project_config.py get   <Schlüssel> [--root R]
    python project_config.py validate [--root R]
    python project_config.py init  --class H|T|E --protection low|normal|high [--root R]
    python project_config.py set   <Schlüssel> <Wert> [--dec DEC-nnn] [--exc EXC-nnn] [--root R]
    python project_config.py mark-synced --apptrellis <Version> --rulebook <Fassung|none> [--root R]

Exitcodes: 0 Erfolg; 1 Prüfbefund bzw. unzulässige Änderung; 2 Aufruf-, Lese-, Schreib- oder
Formatfehler; 3 Datei fehlt (lesende Unterbefehle) bzw. existiert bereits (init).

Die Datei wird mit einem kleinen eigenen Leser einer YAML-Teilmenge gelesen (nur Standardbibliothek):
Zuordnungen mit zwei Leerzeichen Einrückung (höchstens zwei Ebenen), einfache Werte, Kommentare ab ``#``.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hook_common import find_project_root  # noqa: E402

FILE_NAME = "apptrellis.yaml"
CLASSES = ("H", "T", "E")
PROTECTIONS = ("low", "normal", "high")
ELEMENTS = (
    "rulebook",
    "requirements",
    "design-directions",
    "technology-recommendation",
    "technical-design",
    "design-mockups",
    "prototype",
    "maturity-decision",
    "independent-review",
    "tests",
    "acceptance",
    "operations",
)
EXTRA_VALUES = {"design-mockups": ("reduced",)}
ELEMENT_COMMENTS = {
    "design-mockups": '# alle Oberflächen; "reduced" = nur Kernansichten und Baustein-Mockups',
    "prototype": "# H = wird übersprungen",
}
DECISIONS_FILE = "docs/00-project/decisions.md"
EXCEPTIONS_FILE = "docs/00-project/gaps-and-exceptions.md"


class FormatError(Exception):
    """Datei nicht im unterstützten Format."""


class ConfigError(Exception):
    """Unzulässige Änderung oder Prüfbefund (Exitcode 1)."""


@dataclass
class Node:
    key: str
    line: int  # Index in Config.lines
    value: str | None  # None bei Zuordnung
    note: str | None = None
    children: dict[str, "Node"] | None = None
    gap: str = ""  # Leerraum vor dem Kommentar
    col: int = -1  # Spalte des Kommentars in der Originalzeile


@dataclass
class Config:
    lines: list[str] = field(default_factory=list)  # mit Zeilenende
    top: dict[str, Node] = field(default_factory=dict)

    def eol(self) -> str:
        for ln in self.lines:
            _, e = _split_eol(ln)
            if e:
                return e
        return "\n"


def _split_eol(line: str) -> tuple[str, str]:
    for eol in ("\r\n", "\n", "\r"):
        if line.endswith(eol):
            return line[: -len(eol)], eol
    return line, ""


_KEY_VALUE = re.compile(r"^([A-Za-z0-9_-]+):(?:[ ]+(.*))?$")


def _split_value_comment(rest: str, lineno: int) -> tuple[str, str | None, int]:
    """(Wert, Kommentar oder None, Spalte des '#' in ``rest`` oder -1)."""
    rest = rest.rstrip()
    if rest.startswith("#"):
        return "", rest[1:].strip(), 0
    if rest and rest[0] in "\"'":
        q = rest[0]
        end = rest.find(q, 1)
        if end < 0:
            raise FormatError(f"Zeile {lineno}: Anführungszeichen nicht geschlossen")
        value = rest[1:end]
        tail = rest[end + 1 :]
        if tail.strip() and not tail.lstrip().startswith("#"):
            raise FormatError(f"Zeile {lineno}: unerwarteter Text nach dem Wert")
        if tail.strip():
            col = end + 1 + (len(tail) - len(tail.lstrip()))
            return value, tail.lstrip()[1:].strip(), col
        return value, None, -1
    m = re.search(r"\s#", rest)
    if m:
        return rest[: m.start()].rstrip(), rest[m.end() :].strip(), m.start() + 1
    return rest, None, -1


def parse_text(text: str) -> Config:
    cfg = Config(lines=text.splitlines(keepends=True))
    current_parent: Node | None = None
    for i, raw in enumerate(cfg.lines):
        body, _ = _split_eol(raw)
        if text_is_blank(body) or body.lstrip().startswith("#"):
            continue
        lineno = i + 1
        indent = len(body) - len(body.lstrip(" "))
        if body[indent : indent + 1] == "\t" or "\t" in body[:indent]:
            raise FormatError(f"Zeile {lineno}: Tabulator in der Einrückung")
        content = body[indent:]
        if indent not in (0, 2):
            raise FormatError(f"Zeile {lineno}: Einrückung {indent} nicht vorgesehen (höchstens zwei Ebenen)")
        if content.startswith("- ") or content == "-":
            raise FormatError(f"Zeile {lineno}: Listen sind nicht vorgesehen")
        m = _KEY_VALUE.match(content)
        if not m:
            raise FormatError(f"Zeile {lineno}: keine Zuordnung 'Schlüssel: Wert'")
        key, rest = m.group(1), m.group(2) or ""
        value, note, col = _split_value_comment(rest, lineno)
        if value[:1] in ("|", ">", "&", "*", "[", "{", "!", "%", "@", "`") and rest[:1] not in "\"'":
            raise FormatError(f"Zeile {lineno}: Konstrukt nicht vorgesehen ('{value[:1]}')")
        prefix_len = indent + len(key) + 1
        gap = ""
        ccol = -1
        if note is not None:
            # Spalte des '#' in der Zeile bestimmen
            pos = body.find("#", prefix_len)
            while pos > 0 and not (body[pos - 1] in " \t"):
                pos = body.find("#", pos + 1)
            ccol = pos
            start = pos
            while start > 0 and body[start - 1] in " \t":
                start -= 1
            gap = body[start:pos]
        node = Node(key=key, line=i, value=value, note=note, gap=gap, col=ccol)
        if indent == 0:
            if key in cfg.top:
                raise FormatError(f"Zeile {lineno}: Schlüssel '{key}' doppelt")
            cfg.top[key] = node
            current_parent = node
        else:
            if current_parent is None or current_parent.value not in ("", None):
                raise FormatError(f"Zeile {lineno}: Einrückung ohne übergeordneten Schlüssel")
            if current_parent.children is None:
                current_parent.children = {}
                current_parent.value = None
            if key in current_parent.children:
                raise FormatError(f"Zeile {lineno}: Schlüssel '{key}' doppelt")
            current_parent.children[key] = node
    return cfg


def text_is_blank(s: str) -> bool:
    return not s.strip()


def read_config(root: Path) -> Config:
    path = root / FILE_NAME
    data = path.read_bytes()
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise FormatError(f"keine UTF-8-Datei ({exc})") from exc
    return parse_text(text)


# ---------------------------------------------------------------------------
# Lesen
# ---------------------------------------------------------------------------


def lookup(cfg: Config, key: str) -> Node | None:
    parts = key.split(".")
    if len(parts) > 2:
        return None
    node = cfg.top.get(parts[0])
    if node is None or len(parts) == 1:
        return node
    if node.children is None:
        return None
    return node.children.get(parts[1])


def to_dict(cfg: Config) -> dict:
    out: dict = {}
    for k, node in cfg.top.items():
        if node.children is None:
            out[k] = node.value
        elif k == "elements":
            out[k] = {n.key: {"variant": n.value, "note": n.note} for n in node.children.values()}
        else:
            out[k] = {n.key: n.value for n in node.children.values()}
    return out


def format_show(cfg: Config) -> str:
    rows: list[str] = []
    for k, node in cfg.top.items():
        if node.children is None:
            rows.append(f"{k}: {node.value}")
            continue
        rows.append(f"{k}:")
        for n in node.children.values():
            note = f"  # {n.note}" if n.note else ""
            rows.append(f"  {n.key}: {n.value}{note}")
    return "\n".join(rows)


def _id_exists(root: Path, rel: str, ident: str) -> bool:
    p = root / rel
    if not p.is_file():
        return False
    try:
        text = p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    return re.search(rf"(?<![A-Za-z0-9-]){re.escape(ident)}(?!\d)", text) is not None


def validate(cfg: Config, root: Path) -> list[tuple[str, str]]:
    findings: list[tuple[str, str]] = []
    cls_node = cfg.top.get("class")
    cls = cls_node.value if cls_node else None
    if cls not in CLASSES:
        findings.append(("INVALID_VALUE" if cls_node else "KEY_MISSING", f"class: {cls!r} (erlaubt: H, T, E)"))
    prot = cfg.top.get("protection")
    if prot is None or prot.value not in PROTECTIONS:
        findings.append(
            ("INVALID_VALUE" if prot else "KEY_MISSING", f"protection: {prot.value if prot else None!r} (erlaubt: low, normal, high)")
        )
    elements = cfg.top.get("elements")
    if elements is None or elements.children is None:
        findings.append(("KEY_MISSING", "elements fehlt"))
    else:
        for name, n in elements.children.items():
            if name not in ELEMENTS:
                findings.append(("UNKNOWN_ELEMENT", f"elements.{name}: unbekanntes Prozesselement"))
                continue
            allowed = CLASSES + EXTRA_VALUES.get(name, ())
            if n.value not in allowed:
                findings.append(("INVALID_VALUE", f"elements.{name}: {n.value!r} (erlaubt: {', '.join(allowed)})"))
                continue
            deviation = n.value == "reduced" or (cls in CLASSES and n.value != cls)
            if deviation:
                m = re.findall(r"DEC-\d+", n.note or "")
                if not m:
                    findings.append(("NOTE_MISSING", f"elements.{name}: Abweichung ohne Vermerk mit DEC-ID"))
            for ident in re.findall(r"DEC-\d+", n.note or ""):
                if not _id_exists(root, DECISIONS_FILE, ident):
                    findings.append(("DEC_NOT_FOUND", f"elements.{name}: {ident} nicht in {DECISIONS_FILE}"))
            for ident in re.findall(r"EXC-\d+", n.note or ""):
                if not _id_exists(root, EXCEPTIONS_FILE, ident):
                    findings.append(("EXC_NOT_FOUND", f"elements.{name}: {ident} nicht in {EXCEPTIONS_FILE}"))
        for name in ELEMENTS:
            if name not in elements.children:
                findings.append(("ELEMENT_MISSING", f"elements.{name} fehlt"))
    synced = cfg.top.get("synced")
    if synced is None or synced.children is None or not {"apptrellis", "rulebook"} <= set(synced.children):
        findings.append(("SYNCED_MISSING", "synced mit apptrellis und rulebook fehlt"))
    return findings


# ---------------------------------------------------------------------------
# Schreiben
# ---------------------------------------------------------------------------


def _atomic_write(path: Path, data: bytes) -> None:
    fd, tmp = tempfile.mkstemp(prefix=".project_config_", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        try:
            os.chmod(tmp, path.stat().st_mode & 0o777)
        except OSError:
            pass
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def _rewrite_line(cfg: Config, node: Node, indent: int, value: str, note: str | None) -> str:
    raw = cfg.lines[node.line]
    body, eol = _split_eol(raw)
    prefix = " " * indent + node.key + ":"
    m = re.match(r"^(\s*" + re.escape(node.key) + r":)([ ]*)", body)
    spaces = m.group(2) if m and m.group(2) else " "
    head = prefix + spaces + value
    if note:
        if node.col >= 0:
            pad = max(2, node.col - len(head))
            gap = " " * pad
        else:
            gap = "  "
        head += gap + "# " + note
    return head + eol


def _merge_note(old: str | None, vermerk: str | None) -> str | None:
    """Neuer Kommentar: Vermerk vorn, fremder Kommentartext bleibt erhalten."""
    rest = old or ""
    if re.match(r"^abweichend\b", rest):
        # alten Vermerk (bis zum ersten ';') verwerfen
        rest = rest.split(";", 1)[1].strip() if ";" in rest else ""
    if vermerk:
        return vermerk + ("; " + rest if rest else "")
    return rest or None


def _vermerk(dec: str | None, exc: str | None) -> str:
    return ", ".join(["abweichend"] + [x for x in (dec, exc) if x])


def set_value(cfg: Config, key: str, value: str, dec: str | None, exc: str | None, root: Path) -> list[str]:
    """Ändert genau einen Wert; liefert die neuen Zeilen. Wirft ConfigError bei unzulässiger Änderung."""
    parts = key.split(".")
    if key in ("class", "protection"):
        allowed = CLASSES if key == "class" else PROTECTIONS
        if value not in allowed:
            raise ConfigError(f"{key}: unbekannter Wert '{value}' (erlaubt: {', '.join(allowed)})")
    elif len(parts) == 2 and parts[0] == "elements":
        if parts[1] not in ELEMENTS:
            raise ConfigError(f"unbekanntes Prozesselement '{parts[1]}'")
        allowed = CLASSES + EXTRA_VALUES.get(parts[1], ())
        if value not in allowed:
            raise ConfigError(f"{key}: unbekannter Wert '{value}' (erlaubt: {', '.join(allowed)})")
    else:
        raise ConfigError(f"Schlüssel '{key}' ist nicht änderbar (nur class, protection, elements.<Name>; synced: mark-synced)")
    node = lookup(cfg, key)
    if node is None or node.value is None:
        raise ConfigError(f"Schlüssel '{key}' fehlt in {FILE_NAME}")
    for ident, rel in ((dec, DECISIONS_FILE), (exc, EXCEPTIONS_FILE)):
        if ident and not _id_exists(root, rel, ident):
            raise ConfigError(f"{ident} nicht in {rel} gefunden")
    lines = list(cfg.lines)
    elements = cfg.top.get("elements")
    cls = cfg.top["class"].value if "class" in cfg.top else None

    def apply(n: Node, indent: int, val: str, vermerk: str | None, keep_old: bool = True) -> None:
        lines[n.line] = _rewrite_line(cfg, n, indent, val, _merge_note(n.note, vermerk))

    if key == "class":
        apply(node, 0, value, None)
        if elements and elements.children:
            todo: list[Node] = []
            for n in elements.children.values():
                if n.value is None:
                    continue
                deviates = n.value != value or n.value == "reduced"
                has_dec = bool(re.search(r"DEC-\d+", n.note or ""))
                if deviates and not has_dec:
                    todo.append(n)
            if todo and not dec:
                names = ", ".join(n.key for n in todo)
                raise ConfigError(f"Klassenwechsel erzeugt Abweichungen ohne Vermerk ({names}); --dec DEC-nnn angeben")
            for n in todo:
                apply(n, 2, n.value or "", _vermerk(dec, exc))
            for n in elements.children.values():
                if n.value == value and n.note and re.match(r"^abweichend\b", n.note):
                    apply(n, 2, n.value or "", None)
    elif key == "protection":
        apply(node, 0, value, None)
    else:
        deviation = value != cls or value == "reduced"
        if deviation:
            if not dec:
                raise ConfigError(
                    f"{key}: {value} weicht vom Standard der Klasse {cls} ab; --dec DEC-nnn ist Pflicht"
                )
            apply(node, 2, value, _vermerk(dec, exc))
        else:
            apply(node, 2, value, None)
    return lines


def mark_synced(cfg: Config, apptrellis: str, rulebook: str) -> list[str]:
    lines = list(cfg.lines)
    eol = cfg.eol()
    synced = cfg.top.get("synced")
    values = {"apptrellis": apptrellis, "rulebook": rulebook}
    if synced is None:
        if lines and not _split_eol(lines[-1])[1]:
            lines[-1] += eol
        lines += [f"synced:{eol}", f"  apptrellis: {apptrellis}{eol}", f"  rulebook: {rulebook}{eol}"]
        return lines
    if synced.children is None:
        # leere Zuordnung (synced:) -> Kinder anhängen
        lines[synced.line] = _split_eol(lines[synced.line])[0] + eol
        insert_at = synced.line + 1
        for k, v in values.items():
            lines.insert(insert_at, f"  {k}: {v}{eol}")
            insert_at += 1
        return lines
    last = max(n.line for n in synced.children.values())
    inserted = 0
    for k, v in values.items():
        child = synced.children.get(k)
        if child is not None:
            lines[child.line] = _rewrite_line(cfg, child, 2, v, child.note)
        else:
            lines.insert(last + 1 + inserted, f"  {k}: {v}{eol}")
            inserted += 1
    return lines


def init_text(cls: str, protection: str) -> str:
    out = [f"class: {cls}", f"protection: {protection}", "elements:"]
    for name in ELEMENTS:
        line = f"  {name}: {cls}"
        if name in ELEMENT_COMMENTS:
            line = f"{line}".ljust(30) + ELEMENT_COMMENTS[name]
        out.append(line)
    out += ["synced:", "  apptrellis:", "  rulebook:"]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# Kommandozeile
# ---------------------------------------------------------------------------


def _write_lines(root: Path, lines: list[str]) -> None:
    path = root / FILE_NAME
    _atomic_write(path, "".join(lines).encode("utf-8"))


def _find_root(args) -> Path | None:
    if args.root:
        return Path(args.root).resolve()
    return find_project_root(Path.cwd())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="project_config.py", description="Projektkonfiguration apptrellis.yaml")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("show")
    p.add_argument("--root")
    p.add_argument("--format", choices=("text", "json"), default="text")
    p = sub.add_parser("get")
    p.add_argument("key")
    p.add_argument("--root")
    p = sub.add_parser("validate")
    p.add_argument("--root")
    p = sub.add_parser("init")
    p.add_argument("--class", dest="cls", required=True, choices=CLASSES)
    p.add_argument("--protection", required=True, choices=PROTECTIONS)
    p.add_argument("--root")
    p = sub.add_parser("set")
    p.add_argument("key")
    p.add_argument("value")
    p.add_argument("--dec")
    p.add_argument("--exc")
    p.add_argument("--root")
    p = sub.add_parser("mark-synced")
    p.add_argument("--apptrellis", required=True)
    p.add_argument("--rulebook", required=True)
    p.add_argument("--root")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0

    try:
        if args.cmd == "init":
            root = Path(args.root).resolve() if args.root else Path.cwd()
            if not root.is_dir():
                print(f"Verzeichnis nicht vorhanden: {root}", file=sys.stderr)
                return 2
            if (root / FILE_NAME).exists():
                print(f"{FILE_NAME} existiert bereits.", file=sys.stderr)
                return 3
            _atomic_write(root / FILE_NAME, init_text(args.cls, args.protection).encode("utf-8"))
            print(f"{root / FILE_NAME} angelegt (Klasse {args.cls}, Schutzbedarf {args.protection}).")
            return 0

        root = _find_root(args)
        if root is None or not (root / FILE_NAME).is_file():
            print(f"{FILE_NAME} nicht gefunden.", file=sys.stderr)
            return 3
        cfg = read_config(root)

        if args.cmd == "show":
            print(json.dumps(to_dict(cfg), ensure_ascii=False, indent=2) if args.format == "json" else format_show(cfg))
            return 0
        if args.cmd == "get":
            node = lookup(cfg, args.key)
            if node is None or node.value is None:
                print(f"Schlüssel '{args.key}' nicht vorhanden oder kein Einzelwert.", file=sys.stderr)
                return 1
            print(node.value)
            return 0
        if args.cmd == "validate":
            findings = validate(cfg, root)
            for code, msg in findings:
                print(f"{code}: {msg}")
            if not findings:
                print("OK")
            return 1 if findings else 0
        if args.cmd == "set":
            for ident, pat in ((args.dec, r"DEC-\d+"), (args.exc, r"EXC-\d+")):
                if ident and not re.fullmatch(pat, ident):
                    print(f"Ungültige ID: {ident}", file=sys.stderr)
                    return 2
            old = lookup(cfg, args.key)
            old_value = old.value if old else None
            lines = set_value(cfg, args.key, args.value, args.dec, args.exc, root)
            _write_lines(root, lines)
            print(f"{args.key}: {old_value} -> {args.value}")
            return 0
        if args.cmd == "mark-synced":
            if not re.fullmatch(r"\d+\.\d+\.\d+(?:[-+][\w.]+)?", args.apptrellis):
                print(f"Ungültige Version: {args.apptrellis}", file=sys.stderr)
                return 1
            if not re.fullmatch(r"[\w.+-]+", args.rulebook):
                print(f"Ungültige Fassung des Regelwerks: {args.rulebook}", file=sys.stderr)
                return 1
            _write_lines(root, mark_synced(cfg, args.apptrellis, args.rulebook))
            print(f"synced.apptrellis: {args.apptrellis}; synced.rulebook: {args.rulebook}")
            return 0
    except ConfigError as exc:
        print(f"Unzulässig: {exc}", file=sys.stderr)
        return 1
    except FormatError as exc:
        print(f"Format: {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except Exception:
            pass
    sys.exit(main())
