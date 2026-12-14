#!/usr/bin/env python3
# spec: TOL-01
"""check_config.py - Konfiguration gegen Baustein-Katalog und Rechtemodell (TOL-01).

Prüft ``config/modules/**/*.yaml`` rekursiv über alle Ebenen gegen die Definitionen
unter ``config/components/`` und gegen ``config/permissions.yaml``.

Aufruf::

    python check_config.py [--root <Projektordner>] [--only catalog|rights]
                           [--format text|json] [--require-rights] [--strict]

Exitcodes: 0 keine Befunde; 1 Befunde; 2 Aufruf- oder Lesefehler.
Das Werkzeug schreibt keine Dateien im Projekt.
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterator

SCHEMA_TYPES = frozenset(
    {"string", "number", "bool", "enum", "list", "map", "map-of", "component", "rule"}
)
VIEW_TYPE = "@view"  # interner Typ für die Ansicht (kein Katalog-Typ)
CATALOG_CODES = frozenset(
    {
        "UNKNOWN_COMPONENT",
        "UNKNOWN_KEY",
        "MISSING_REQUIRED",
        "TYPE_MISMATCH",
        "INVALID_VALUE",
        "DUPLICATE_KEY",
    }
)

HINT_SETUP = "Bitte /apptrellis:setup ausführen."


# ---------------------------------------------------------------------------
# Baum mit Zeilennummern
# ---------------------------------------------------------------------------


class Node:
    """Knoten des gelesenen YAML-Baums (Zuordnung, Liste oder Skalar) mit Zeile."""

    __slots__ = ("kind", "line", "value", "pairs", "elems")

    def __init__(self, kind: str, line: int, value: Any = None) -> None:
        self.kind = kind  # "map", "list", "scalar"
        self.line = line
        self.value = value
        self.pairs: list[tuple[str, int, "Node"]] = []  # (Schlüssel, Zeile, Wert)
        self.elems: list["Node"] = []

    def get(self, key: str) -> "Node | None":
        if self.kind != "map":
            return None
        for k, _line, v in self.pairs:
            if k == key:
                return v
        return None

    def children(self) -> Iterator["Node"]:
        if self.kind == "map":
            for _k, _l, v in self.pairs:
                yield v
        elif self.kind == "list":
            yield from self.elems

    def py(self) -> Any:
        if self.kind == "scalar":
            return self.value
        if self.kind == "list":
            return [e.py() for e in self.elems]
        return {k: v.py() for k, _l, v in self.pairs}


def _convert(yn: Any, yaml: Any, ctor: Any, stack: set[int]) -> Node:
    if id(yn) in stack:
        raise ValueError("rekursiver Anker")
    line = yn.start_mark.line + 1
    if isinstance(yn, yaml.ScalarNode):
        try:
            value = ctor.construct_object(yn)
        except Exception:  # noqa: BLE001 - unlesbarer Skalar bleibt Text
            value = yn.value
        return Node("scalar", line, value)
    stack.add(id(yn))
    try:
        if isinstance(yn, yaml.MappingNode):
            node = Node("map", line)
            for knode, vnode in yn.value:
                if isinstance(knode, yaml.ScalarNode):
                    key = str(knode.value)
                else:
                    key = "<komplexer Schlüssel>"
                node.pairs.append(
                    (key, knode.start_mark.line + 1, _convert(vnode, yaml, ctor, stack))
                )
            return node
        node = Node("list", line)
        for item in yn.value:
            node.elems.append(_convert(item, yaml, ctor, stack))
        return node
    finally:
        stack.discard(id(yn))


def load_tree(path: Path, yaml: Any) -> tuple[Node | None, tuple[int, str] | None]:
    """Liest eine YAML-Datei in einen Baum. Rückgabe (Baum, Fehler(Zeile, Text))."""
    try:
        data = path.read_bytes()
    except OSError as exc:
        return None, (0, f"Datei nicht lesbar: {exc.strerror or exc}")
    try:
        ynode = yaml.compose(data, Loader=yaml.SafeLoader)
        if ynode is None:
            return None, None
        return _convert(ynode, yaml, yaml.SafeLoader(""), set()), None
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        line = mark.line + 1 if mark is not None else 0
        problem = getattr(exc, "problem", None) or str(exc).splitlines()[0]
        return None, (line, f"Ungültiges YAML: {problem}")
    except ValueError as exc:
        return None, (0, f"Ungültiges YAML: {exc}")


def walk(node: Node, path: str = "") -> Iterator[tuple[Node, str]]:
    """Unabhängiger Durchlauf über jeden Knoten (für die Abdeckungszahlen)."""
    yield node, path
    if node.kind == "map":
        for k, _l, v in node.pairs:
            yield from walk(v, _join(path, k))
    elif node.kind == "list":
        for i, e in enumerate(node.elems):
            yield from walk(e, f"{path}[{i}]")


def _join(path: str, key: str) -> str:
    return f"{path}.{key}" if path else key


def _describe(node: Node) -> str:
    if node.kind == "map":
        return "Zuordnung"
    if node.kind == "list":
        return "Liste"
    v = node.value
    if v is None:
        return "leer"
    if isinstance(v, bool):
        return "Wahrheitswert"
    if isinstance(v, (int, float)):
        return "Zahl"
    if isinstance(v, str):
        return "Text"
    return type(v).__name__


# ---------------------------------------------------------------------------
# Befunde
# ---------------------------------------------------------------------------


@dataclass
class Finding:
    file: str
    line: int
    code: str
    path: str
    message: str

    def to_json(self) -> dict[str, Any]:
        return {
            "file": self.file,
            "line": self.line,
            "code": self.code,
            "path": self.path,
            "message": self.message,
        }


@dataclass
class Component:
    name: str
    settings: dict[str, Node]
    variants: list[str]
    file: str


def _is_true(schema: Node, key: str) -> bool:
    n = schema.get(key)
    return n is not None and n.kind == "scalar" and n.value is True


def _schema_type(schema: Node) -> str | None:
    t = schema.get("type")
    if t is not None and t.kind == "scalar" and isinstance(t.value, str):
        return t.value
    return None


# ---------------------------------------------------------------------------
# Schema der Baustein-Definitionen prüfen (SCHEMA_ERROR)
# ---------------------------------------------------------------------------


def check_schema_node(
    node: Node, path: str, names: set[str], file: str, out: list[Finding]
) -> None:
    def err(n: Node, msg: str) -> None:
        out.append(Finding(file, n.line, "SCHEMA_ERROR", path, msg))

    if node.kind != "map":
        err(node, "Schema-Knoten muss eine Zuordnung sein")
        return
    t = _schema_type(node)
    if t is None:
        err(node, "Schema-Knoten ohne `type`")
        return
    if t not in SCHEMA_TYPES:
        err(node.get("type") or node, f"Unbekannter Typ `{t}`")
        return
    for flag in ("required", "requires-rule"):
        f = node.get(flag)
        if f is not None and not (f.kind == "scalar" and isinstance(f.value, bool)):
            err(f, f"`{flag}` muss true oder false sein")
    if t == "enum":
        v = node.get("values")
        if v is None or v.kind != "list":
            err(node, "`enum` braucht `values` als Liste")
    elif t == "list":
        items = node.get("items")
        if items is None:
            err(node, "`list` braucht `items`")
        else:
            check_schema_node(items, path + "[]", names, file, out)
        for bound in ("min", "max"):
            b = node.get(bound)
            if b is not None and not (
                b.kind == "scalar"
                and isinstance(b.value, int)
                and not isinstance(b.value, bool)
            ):
                err(b, f"`{bound}` muss eine ganze Zahl sein")
    elif t == "map":
        keys = node.get("keys")
        if keys is None or keys.kind != "map":
            err(node, "`map` braucht `keys` als Zuordnung")
        else:
            for k, _l, v in keys.pairs:
                check_schema_node(v, _join(path, k), names, file, out)
    elif t == "map-of":
        values = node.get("values")
        if values is None:
            err(node, "`map-of` braucht `values`")
        else:
            check_schema_node(values, path + ".*", names, file, out)
    elif t == "component":
        allowed = node.get("allowed")
        if allowed is not None:
            if allowed.kind != "list":
                err(allowed, "`allowed` muss eine Liste sein")
            else:
                for a in allowed.elems:
                    if a.kind != "scalar" or a.value not in names:
                        out.append(
                            Finding(
                                file,
                                a.line,
                                "SCHEMA_ERROR",
                                path,
                                f"`allowed` verweist auf unbekannten Baustein `{a.value}`"
                                if a.kind == "scalar"
                                else "`allowed` enthält keinen Namen",
                            )
                        )


def _scan_duplicates(node: Node, path: str, file: str, out: list[Finding]) -> None:
    """Meldet doppelte Schlüssel (für Dateien außerhalb des Modul-Durchlaufs)."""
    if node.kind == "map":
        seen: set[str] = set()
        for k, kline, v in node.pairs:
            if k in seen:
                out.append(
                    Finding(file, kline, "DUPLICATE_KEY", _join(path, k), f"Doppelter Schlüssel `{k}`")
                )
            seen.add(k)
            _scan_duplicates(v, _join(path, k), file, out)
    elif node.kind == "list":
        for i, e in enumerate(node.elems):
            _scan_duplicates(e, f"{path}[{i}]", file, out)


# ---------------------------------------------------------------------------
# Katalogprüfung
# ---------------------------------------------------------------------------


class Validator:
    """Prüft eine Modul-Datei; geht jeden Knoten an und merkt, was geprüft wurde."""

    def __init__(
        self, catalog: dict[str, Component], file: str, findings: list[Finding], yaml: Any
    ) -> None:
        self.catalog = catalog
        self.file = file
        self.findings = findings
        self.checked: set[int] = set()
        self.reported: set[int] = set()
        self.rule_refs: list[tuple[str, int, str, str]] = []  # Datei, Zeile, Pfad, Regel-ID
        self.missing_rules: list[tuple[str, int, str, str]] = []  # Datei, Zeile, Pfad, Text
        self._string_schema = _compose_schema(yaml, "type: string")
        self._view_schema = _compose_schema(yaml, f"type: '{VIEW_TYPE}'")
        self.handlers: dict[str, Callable[[Node, Node, str], None]] = {
            "string": self._scalar,
            "number": self._scalar,
            "bool": self._scalar,
            "enum": self._enum,
            "list": self._list,
            "map": self._map,
            "map-of": self._map_of,
            "component": self._component,
            "rule": self._rule,
            VIEW_TYPE: self._view,
        }

    # -- Hilfen ------------------------------------------------------------

    def report(self, anchor: Node, line: int, code: str, path: str, msg: str) -> None:
        self.findings.append(Finding(self.file, line, code, path, msg))
        self.reported.add(id(anchor))

    def mark(self, node: Node) -> None:
        """Ganzer Teilbaum gilt als erfasst (durch einen Befund abgedeckt)."""
        self.checked.add(id(node))
        for c in node.children():
            self.mark(c)

    def _iter_pairs(self, node: Node, path: str) -> Iterator[tuple[str, int, Node, str]]:
        seen: set[str] = set()
        for key, kline, val in node.pairs:
            p = _join(path, key)
            if key in seen:
                self.report(val, kline, "DUPLICATE_KEY", p, f"Doppelter Schlüssel `{key}`")
                self.mark(val)
                continue
            seen.add(key)
            yield key, kline, val, p

    def _mismatch(self, node: Node, path: str, expected: str) -> None:
        self.report(
            node, node.line, "TYPE_MISMATCH", path, f"Erwartet {expected}, gefunden {_describe(node)}"
        )
        self.mark(node)

    # -- Einstieg ----------------------------------------------------------

    def check(self, node: Node, schema: Node, path: str) -> None:
        self.checked.add(id(node))
        t = _schema_type(schema) if schema.kind == "map" else None
        if t is None or (t not in SCHEMA_TYPES and t != VIEW_TYPE):
            self.mark(node)  # Schema defekt: SCHEMA_ERROR steht bei der Definition
            return
        if _is_true(schema, "requires-rule") and t not in ("map", "component"):
            self.missing_rules.append(
                (self.file, node.line, path, "Knoten braucht eine Regel (`rule`), ist aber kein Objekt")
            )
        handler = self.handlers.get(t)
        if handler is not None:
            handler(node, schema, path)

    def check_module(self, root: Node) -> None:
        self.checked.add(id(root))
        if root.kind != "map":
            self._mismatch(root, "", "Zuordnung mit `module` und `views`")
            return
        seen: set[str] = set()
        for key, kline, val, p in self._iter_pairs(root, ""):
            seen.add(key)
            if key == "module":
                self.check(val, self._string_schema, p)
            elif key == "views":
                if val.kind != "list":
                    self.checked.add(id(val))
                    self._mismatch(val, p, "Liste")
                    continue
                self.checked.add(id(val))
                for i, v in enumerate(val.elems):
                    self.check(v, self._view_schema, f"{p}[{i}]")
            else:
                self.report(val, kline, "UNKNOWN_KEY", p, f"Unbekannter Schlüssel `{key}`")
                self.mark(val)
        for req in ("module", "views"):
            if req not in seen:
                self.report(root, root.line, "MISSING_REQUIRED", req, f"Erforderlicher Schlüssel `{req}` fehlt")

    # -- Typen -------------------------------------------------------------

    def _scalar(self, node: Node, schema: Node, path: str) -> None:
        t = _schema_type(schema)
        names = {"string": "Text", "number": "Zahl", "bool": "Wahrheitswert"}
        if node.kind != "scalar":
            self._mismatch(node, path, names[str(t)])
            return
        v = node.value
        ok = {
            "string": isinstance(v, str),
            "number": isinstance(v, (int, float)) and not isinstance(v, bool),
            "bool": isinstance(v, bool),
        }[str(t)]
        if not ok:
            self._mismatch(node, path, names[str(t)])

    def _enum(self, node: Node, schema: Node, path: str) -> None:
        values_node = schema.get("values")
        allowed = values_node.py() if values_node is not None and values_node.kind == "list" else []
        if node.kind != "scalar":
            self._mismatch(node, path, "einen Wert aus der Aufzählung")
            return
        ok = any(
            a == node.value and isinstance(a, bool) == isinstance(node.value, bool)
            for a in allowed
        )
        if not ok:
            self.report(
                node,
                node.line,
                "INVALID_VALUE",
                path,
                "Wert nicht zulässig (erlaubt: " + ", ".join(str(a) for a in allowed) + ")",
            )

    def _list(self, node: Node, schema: Node, path: str) -> None:
        if node.kind != "list":
            self._mismatch(node, path, "Liste")
            return
        n = len(node.elems)
        for bound, bad in (("min", lambda b: n < b), ("max", lambda b: n > b)):
            b = schema.get(bound)
            if b is not None and b.kind == "scalar" and isinstance(b.value, int) and bad(b.value):
                self.report(
                    node, node.line, "INVALID_VALUE", path,
                    f"Liste hat {n} Elemente ({'mindestens' if bound == 'min' else 'höchstens'} {b.value} erlaubt)",
                )
        items = schema.get("items")
        for i, e in enumerate(node.elems):
            if items is None:
                self.mark(e)
            else:
                self.check(e, items, f"{path}[{i}]")

    def _check_mapping(
        self,
        node: Node,
        keys: dict[str, Node],
        path: str,
        special: dict[str, Callable[[Node, str], None]] | None = None,
        required_path: str | None = None,
    ) -> set[str]:
        special = special or {}
        seen: set[str] = set()
        for key, kline, val, p in self._iter_pairs(node, path):
            seen.add(key)
            if key in special:
                special[key](val, p)
            elif key in keys:
                self.check(val, keys[key], p)
            else:
                self.report(val, kline, "UNKNOWN_KEY", p, f"Unbekannter Schlüssel `{key}`")
                self.mark(val)
        base = path if required_path is None else required_path
        for key, sch in keys.items():
            if key not in seen and sch.kind == "map" and _is_true(sch, "required"):
                self.report(node, node.line, "MISSING_REQUIRED", _join(base, key),
                            f"Erforderlicher Schlüssel `{key}` fehlt")
        return seen

    def _map(self, node: Node, schema: Node, path: str) -> None:
        if node.kind != "map":
            self._mismatch(node, path, "Zuordnung")
            return
        keys_node = schema.get("keys")
        keys = {k: v for k, _l, v in keys_node.pairs} if keys_node is not None and keys_node.kind == "map" else {}
        rr = _is_true(schema, "requires-rule")
        special = {"rule": self._rule_key} if rr else {}
        seen = self._check_mapping(node, keys, path, special)
        if rr and "rule" not in seen:
            self.missing_rules.append((self.file, node.line, path, "Aktion ohne `rule`"))

    def _map_of(self, node: Node, schema: Node, path: str) -> None:
        if node.kind != "map":
            self._mismatch(node, path, "Zuordnung")
            return
        values = schema.get("values")
        for _key, _kl, val, p in self._iter_pairs(node, path):
            if values is None:
                self.mark(val)
            else:
                self.check(val, values, p)
    def _rule_key(self, node: Node, path: str) -> None:
        self.checked.add(id(node))
        self._rule(node, node, path)

    def _rule(self, node: Node, _schema: Node, path: str) -> None:
        if node.kind == "scalar" and isinstance(node.value, str):
            self.rule_refs.append((self.file, node.line, path, node.value))
        elif node.kind == "list" and all(
            e.kind == "scalar" and isinstance(e.value, str) for e in node.elems
        ):
            for e in node.elems:
                self.checked.add(id(e))
                self.rule_refs.append((self.file, e.line, path, str(e.value)))
        else:
            self._mismatch(node, path, "Regel-ID oder Liste von Regel-IDs")

    def _component(self, node: Node, schema: Node, path: str) -> None:
        if node.kind != "map":
            self._mismatch(node, path, "Zuordnung mit `use`")
            return
        allowed_node = schema.get("allowed")
        allowed = (
            [str(a.value) for a in allowed_node.elems if a.kind == "scalar"]
            if allowed_node is not None and allowed_node.kind == "list"
            else None
        )
        rr = _is_true(schema, "requires-rule")
        use = node.get("use")
        comp: Component | None = None
        if use is None:
            self.report(node, node.line, "MISSING_REQUIRED", _join(path, "use"),
                        "Erforderlicher Schlüssel `use` fehlt")
        else:
            comp = self._resolve_use(use, _join(path, "use"), allowed)
        special: dict[str, Callable[[Node, str], None]] = {"use": self._noop}
        if rr:
            special["rule"] = self._rule_key
        if comp is None:
            for key, kline, val, p in self._iter_pairs(node, path):
                if key == "use":
                    self.checked.add(id(val))
                elif key == "rule" and rr:
                    self._rule_key(val, p)
                else:
                    self.mark(val)  # unbekannter Baustein: Teilbaum nicht prüfbar
            seen = {k for k, _l, _v in node.pairs}
        else:
            seen = self._check_mapping(node, comp.settings, path, special)
        if rr and "rule" not in seen:
            self.missing_rules.append((self.file, node.line, path, "Aktion ohne `rule`"))

    def _noop(self, node: Node, path: str) -> None:
        self.checked.add(id(node))

    def _resolve_use(self, use: Node, path: str, allowed: list[str] | None) -> Component | None:
        """Bestimmt den Baustein hinter `use`; meldet unbekannte und nicht zugelassene."""
        self.checked.add(id(use))
        if use.kind != "scalar" or not isinstance(use.value, str):
            self._mismatch(use, path, "Name eines Bausteins")
            return None
        name = use.value
        if name not in self.catalog:
            self.report(use, use.line, "UNKNOWN_COMPONENT", path, f"Baustein `{name}` hat keine Definition")
            return None
        if allowed is not None and name not in allowed:
            self.report(
                use, use.line, "UNKNOWN_COMPONENT", path,
                f"Baustein `{name}` ist an dieser Stelle nicht zugelassen (erlaubt: {', '.join(allowed) or '-'})",
            )
            return None
        return self.catalog[name]

    def _view(self, node: Node, _schema: Node, path: str) -> None:
        if node.kind != "map":
            self._mismatch(node, path, "Zuordnung (Ansicht)")
            return
        comp: Component | None = None
        use_seen = rule_seen = False
        settings: tuple[Node, str] | None = None
        seen: set[str] = set()
        for key, kline, val, p in self._iter_pairs(node, path):
            seen.add(key)
            if key == "id":
                self.check(val, self._string_schema, p)
            elif key == "use":
                use_seen = True
                comp = self._resolve_use(val, p, None)
            elif key == "rule":
                rule_seen = True
                self._rule_key(val, p)
            elif key == "settings":
                settings = (val, p)
            else:
                self.report(val, kline, "UNKNOWN_KEY", p, f"Unbekannter Schlüssel `{key}`")
                self.mark(val)
        for req in ("id", "use"):
            if req not in seen:
                self.report(node, node.line, "MISSING_REQUIRED", _join(path, req),
                            f"Erforderlicher Schlüssel `{req}` fehlt")
        if not rule_seen:
            self.missing_rules.append((self.file, node.line, path, "Ansicht ohne `rule`"))
        sp = _join(path, "settings")
        if settings is not None:
            sval, sp = settings
            self.checked.add(id(sval))
            if comp is None:
                self.mark(sval)
            elif sval.kind != "map":
                self._mismatch(sval, sp, "Zuordnung")
            else:
                self._check_mapping(sval, comp.settings, sp)
        elif comp is not None:
            for key, sch in comp.settings.items():
                if sch.kind == "map" and _is_true(sch, "required"):
                    self.report(node, node.line, "MISSING_REQUIRED", _join(sp, key),
                                f"Erforderlicher Schlüssel `{key}` fehlt")
        _ = use_seen


def _compose_schema(yaml: Any, text: str) -> Node:
    return _convert(yaml.compose(text, Loader=yaml.SafeLoader), yaml, yaml.SafeLoader(""), set())


# ---------------------------------------------------------------------------
# Rechteprüfung
# ---------------------------------------------------------------------------


def _name_list(node: Node | None) -> list[tuple[str, int]]:
    """Namen einer Liste (oder Schlüssel einer Zuordnung) mit Zeile."""
    if node is None:
        return []
    if node.kind == "map":
        return [(k, ln) for k, ln, _v in node.pairs]
    if node.kind == "list":
        return [(str(e.value), e.line) for e in node.elems if e.kind == "scalar"]
    return []


def check_rights(
    perm: Node,
    perm_file: str,
    refs: list[tuple[str, int, str, str]],
    missing: list[tuple[str, int, str, str]],
    findings: list[Finding],
    warnings: list[Finding],
) -> None:
    _scan_duplicates(perm, "", perm_file, findings)
    if perm.kind != "map":
        findings.append(Finding(perm_file, perm.line, "TYPE_MISMATCH", "", "Erwartet Zuordnung, gefunden " + _describe(perm)))
        return

    def section(key: str, required: bool, kinds: tuple[str, ...]) -> Node | None:
        n = perm.get(key)
        if n is None:
            if required:
                findings.append(Finding(perm_file, 1, "MISSING_REQUIRED", key, f"Erforderlicher Schlüssel `{key}` fehlt"))
            return None
        if n.kind not in kinds:
            findings.append(Finding(perm_file, n.line, "TYPE_MISMATCH", key, f"`{key}` hat den falschen Typ ({_describe(n)})"))
            return None
        return n

    roles = {n for n, _l in _name_list(section("roles", True, ("list",)))}
    ops = {n for n, _l in _name_list(section("operations", True, ("list",)))}
    scopes_n = section("scopes", True, ("map", "list"))
    scopes = {n for n, _l in _name_list(scopes_n)}
    objects_n = section("objects", False, ("list", "map"))
    objects = {n for n, _l in _name_list(objects_n)} if objects_n is not None else None
    rules_n = section("rules", True, ("map",))
    rules: dict[str, Node] = {}
    if rules_n is not None:
        for rid, _l, rv in rules_n.pairs:
            rules.setdefault(rid, rv)

    used = {"role": set(), "operation": set(), "scope": set()}
    spec = (
        ("role", "UNDEFINED_ROLE", roles, "Rolle"),
        ("operation", "UNDEFINED_OPERATION", ops, "Operation"),
        ("scope", "UNDEFINED_SCOPE", scopes, "Sichtbarkeitsbereich"),
        ("object", "UNDEFINED_OBJECT", objects, "Objekt"),
    )
    for rid, rv in rules.items():
        rpath = f"rules.{rid}"
        if rv.kind != "map":
            findings.append(Finding(perm_file, rv.line, "TYPE_MISMATCH", rpath, "Regel muss eine Zuordnung sein"))
            continue
        for key, code, defined, label in spec:
            vn = rv.get(key)
            if vn is None:
                if key != "object":
                    findings.append(Finding(perm_file, rv.line, "MISSING_REQUIRED", f"{rpath}.{key}",
                                            f"Erforderlicher Schlüssel `{key}` fehlt"))
                continue
            values = (
                [(str(e.value), e.line) for e in vn.elems if e.kind == "scalar"]
                if vn.kind == "list"
                else ([(str(vn.value), vn.line)] if vn.kind == "scalar" else [])
            )
            if not values:
                findings.append(Finding(perm_file, vn.line, "TYPE_MISMATCH", f"{rpath}.{key}",
                                        "Erwartet Name oder Liste von Namen"))
            for val, ln in values:
                if key in used:
                    used[key].add(val)
                if defined is not None and val not in defined:
                    findings.append(Finding(perm_file, ln, code, f"{rpath}.{key}", f"{label} `{val}` ist nicht definiert"))

    for file, line, path, text in missing:
        findings.append(Finding(file, line, "MISSING_RULE", path, text))
    referenced: set[str] = set()
    for file, line, path, rid in refs:
        referenced.add(rid)
        if rid not in rules:
            findings.append(Finding(file, line, "UNKNOWN_RULE", path, f"Regel `{rid}` steht nicht in permissions.yaml"))

    if rules_n is not None:
        for rid, rline, _v in rules_n.pairs:
            if rid not in referenced:
                warnings.append(Finding(perm_file, rline, "UNUSED_RULE", f"rules.{rid}", f"Regel `{rid}` wird nicht verwendet"))
    for key, code, section_node, label in (
        ("role", "UNUSED_ROLE", perm.get("roles"), "Rolle"),
        ("operation", "UNUSED_OPERATION", perm.get("operations"), "Operation"),
        ("scope", "UNUSED_SCOPE", scopes_n, "Sichtbarkeitsbereich"),
    ):
        for name, line in _name_list(section_node):
            if name not in used[key]:
                warnings.append(Finding(perm_file, line, code, name, f"{label} `{name}` wird von keiner Regel verwendet"))


# ---------------------------------------------------------------------------
# Hauptablauf
# ---------------------------------------------------------------------------


@dataclass
class Report:
    findings: list[Finding] = field(default_factory=list)
    warnings: list[Finding] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    visited: int = 0
    checked: int = 0
    reported: int = 0
    files: int = 0


def _yaml_files(folder: Path) -> list[Path]:
    if not folder.is_dir():
        return []
    return sorted(
        p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in (".yaml", ".yml")
    )


def run_checks(
    root: Path,
    only: str | None,
    require_rights: bool,
    yaml: Any,
    validator_cls: type[Validator] = Validator,
) -> tuple[Report | None, str | None]:
    """Führt die Prüfungen aus. Rückgabe (Bericht, Aufruffehler)."""
    comp_dir = root / "config" / "components"
    mod_dir = root / "config" / "modules"
    perm_path = root / "config" / "permissions.yaml"

    comp_files = _yaml_files(comp_dir)
    if not comp_files:
        return None, "config/components/ fehlt oder enthält keine Definition."
    mod_files = _yaml_files(mod_dir)
    if not mod_files:
        return None, "config/modules/ fehlt oder enthält keine Modul-Datei."
    want_rights = only != "catalog"
    have_perm = perm_path.is_file()
    if want_rights and not have_perm and (require_rights or only == "rights"):
        return None, "config/permissions.yaml fehlt."

    def rel(p: Path) -> str:
        try:
            return p.relative_to(root).as_posix()
        except ValueError:
            return p.as_posix()

    rep = Report()
    out = rep.findings

    # 1. und 2.: Definitionen laden und auf Wohlgeformtheit prüfen
    defs: list[tuple[Path, Node]] = []
    for f in comp_files:
        tree, err = load_tree(f, yaml)
        if err is not None:
            out.append(Finding(rel(f), err[0], "YAML_ERROR", "", err[1]))
        elif tree is None or tree.kind != "map":
            out.append(Finding(rel(f), 1, "SCHEMA_ERROR", "", "Definition muss eine Zuordnung sein"))
        else:
            defs.append((f, tree))
    names: set[str] = set()
    for f, tree in defs:
        cn = tree.get("component")
        if cn is not None and cn.kind == "scalar" and isinstance(cn.value, str):
            names.add(cn.value)
    catalog: dict[str, Component] = {}
    for f, tree in defs:
        file = rel(f)
        cn = tree.get("component")
        if cn is None or cn.kind != "scalar" or not isinstance(cn.value, str):
            out.append(Finding(file, tree.line, "SCHEMA_ERROR", "component", "`component` (Name) fehlt"))
            continue
        for k, kline, _v in tree.pairs:
            if k not in ("component", "settings", "variants"):
                out.append(Finding(file, kline, "SCHEMA_ERROR", k, f"Unbekannter Wurzelschlüssel `{k}`"))
        _scan_duplicates(tree, "", file, out)
        settings = tree.get("settings")
        sdict: dict[str, Node] = {}
        if settings is not None:
            if settings.kind != "map":
                out.append(Finding(file, settings.line, "SCHEMA_ERROR", "settings", "`settings` muss eine Zuordnung sein"))
            else:
                for k, _l, v in settings.pairs:
                    check_schema_node(v, _join("settings", k), names, file, out)
                    sdict.setdefault(k, v)
        variants = tree.get("variants")
        vlist: list[str] = []
        if variants is not None:
            if variants.kind != "list":
                out.append(Finding(file, variants.line, "SCHEMA_ERROR", "variants", "`variants` muss eine Liste sein"))
            else:
                vlist = [str(e.value) for e in variants.elems if e.kind == "scalar"]
        if cn.value in catalog:
            out.append(Finding(file, cn.line, "SCHEMA_ERROR", "component", f"Baustein `{cn.value}` ist doppelt definiert"))
            continue
        catalog[cn.value] = Component(cn.value, sdict, vlist, file)

    # 3. und 4.: Module durchlaufen
    refs: list[tuple[str, int, str, str]] = []
    missing: list[tuple[str, int, str, str]] = []
    for f in mod_files:
        file = rel(f)
        tree, err = load_tree(f, yaml)
        if err is not None:
            out.append(Finding(file, err[0], "YAML_ERROR", "", err[1]))
            continue
        if tree is None:
            out.append(Finding(file, 1, "TYPE_MISMATCH", "", "Datei ist leer"))
            continue
        rep.files += 1
        v = validator_cls(catalog, file, out, yaml)
        v.check_module(tree)
        refs.extend(v.rule_refs)
        missing.extend(v.missing_rules)
        visited = list(walk(tree))
        gaps = [(n, p) for n, p in visited if id(n) not in v.checked]
        for n, p in gaps:
            out.append(Finding(file, n.line, "COVERAGE_GAP", p, "Knoten wurde vom Durchlauf nicht geprüft (Werkzeugfehler)"))
        visited_ids = {id(n) for n, _p in visited}
        rep.visited += len(visited_ids)
        rep.checked += len(visited_ids & v.checked)
        rep.reported += len(visited_ids & v.reported)

    # 5.: Rechte
    if want_rights:
        if have_perm:
            ptree, perr = load_tree(perm_path, yaml)
            if perr is not None:
                out.append(Finding(rel(perm_path), perr[0], "YAML_ERROR", "", perr[1]))
            elif ptree is None:
                out.append(Finding(rel(perm_path), 1, "TYPE_MISMATCH", "", "Datei ist leer"))
            else:
                check_rights(ptree, rel(perm_path), refs, missing, out, rep.warnings)
        else:
            rep.notes.append(
                "config/permissions.yaml fehlt: Rechteprüfung übersprungen "
                "(bei nur einer fachlichen Rolle gibt es kein Rechtemodell)."
            )
    if only == "rights":
        rep.findings = [f for f in out if f.code not in CATALOG_CODES]
    rep.findings.sort(key=lambda f: (f.file, f.line, f.code, f.path))
    rep.warnings.sort(key=lambda f: (f.file, f.line, f.code, f.path))
    return rep, None


def _format_text(rep: Report, strict: bool) -> str:
    lines: list[str] = []
    for f in rep.findings:
        lines.append(f"{f.file}:{f.line}  {f.code}  {f.path}  {f.message}")
    for w in rep.warnings:
        lines.append(f"{w.file}:{w.line}  Warnung {w.code}  {w.path}  {w.message}")
    for n in rep.notes:
        lines.append(f"Hinweis: {n}")
    lines.append(
        f"Befunde: {len(rep.findings)}, Warnungen: {len(rep.warnings)}, Modul-Dateien: {rep.files}"
    )
    lines.append(
        f"Knoten besucht: {rep.visited}, geprüft: {rep.checked}, davon Befunde: {rep.reported}"
    )
    return "\n".join(lines)


def _format_json(rep: Report) -> str:
    return json.dumps(
        {
            "findings": [f.to_json() for f in rep.findings],
            "warnings": [w.to_json() for w in rep.warnings],
            "notes": rep.notes,
            "coverage": {
                "visited": rep.visited,
                "checked": rep.checked,
                "findings": rep.reported,
            },
            "summary": {
                "findings": len(rep.findings),
                "warnings": len(rep.warnings),
                "module-files": rep.files,
            },
        },
        ensure_ascii=False,
        indent=2,
    )


def _use_utf8() -> None:
    """Ausgabe auf UTF-8 umstellen (Windows-Konsolen), nur wenn möglich."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass


def main(argv: list[str] | None = None, validator_cls: type[Validator] = Validator) -> int:
    _use_utf8()
    parser = argparse.ArgumentParser(
        prog="check_config.py", description="Konfiguration gegen Baustein-Katalog und Rechtemodell prüfen."
    )
    parser.add_argument("--root", default=".", help="Projektwurzel (Vorgabe: Arbeitsverzeichnis)")
    parser.add_argument("--only", choices=("catalog", "rights"))
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--require-rights", action="store_true")
    parser.add_argument("--strict", action="store_true")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0
    try:
        import yaml  # type: ignore[import-not-found]
    except ImportError:
        print("Fehler: Zusatzpaket PyYAML fehlt. " + HINT_SETUP, file=sys.stderr)
        return 2
    root = Path(args.root)
    if not root.is_dir():
        print(f"Fehler: Projektwurzel nicht gefunden: {root}", file=sys.stderr)
        return 2
    rep, error = run_checks(root, args.only, args.require_rights, yaml, validator_cls)
    if rep is None:
        print(f"Fehler: {error}", file=sys.stderr)
        return 2
    print(_format_json(rep) if args.format == "json" else _format_text(rep, args.strict))
    if rep.findings or (args.strict and rep.warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
