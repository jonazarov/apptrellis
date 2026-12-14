#!/usr/bin/env python3
# spec: TOL-03
"""Status eines Dokuments setzen (TOL-03).

Aufruf:
    python set_status.py <Datei> <draft|submitted|approved> [--dry-run]

Exitcodes: 0 geändert oder unverändert; 1 Übergang nicht zulässig; 2 Aufruf- oder Schreibfehler;
3 Kopf fehlt oder ungültig. Nur die Zeile ``status:`` im Kopf wird ersetzt; Zeilenenden, BOM und
übrige Zeilen bleiben unverändert. Das Werkzeug committet nicht und setzt weder Version noch Datum.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import tempfile
from pathlib import Path

VALID = ("draft", "submitted", "approved")
_STATUS_LINE = re.compile(r"^(\s*status\s*:\s*)(.*?)(\s*)$")


def transition_allowed(old: str, new: str) -> bool:
    if new == "draft":
        return True
    if new == "submitted":
        return old in ("draft", "submitted")
    if new == "approved":
        return old == "submitted"
    return False


def _split_eol(line: str) -> tuple[str, str]:
    for eol in ("\r\n", "\n", "\r"):
        if line.endswith(eol):
            return line[: -len(eol)], eol
    return line, ""


def locate_status(lines: list[str]) -> tuple[int, str] | None:
    """(Index der Statuszeile, Statuswert) im Kopf; ``None`` wenn Kopf fehlt oder ungültig."""
    if not lines:
        return None
    first = lines[0][1:] if lines[0].startswith("﻿") else lines[0]
    if _split_eol(first)[0].rstrip() != "---":
        return None
    idx: list[int] = []
    closed = False
    for i in range(1, len(lines)):
        body = _split_eol(lines[i])[0]
        if body.rstrip() == "---":
            closed = True
            break
        if re.match(r"^status\s*:", body):
            idx.append(i)
    if not closed or len(idx) != 1:
        return None
    body = _split_eol(lines[idx[0]])[0]
    m = _STATUS_LINE.match(body)
    value = m.group(2) if m else ""
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    if value not in VALID:
        return None
    return idx[0], value


def _replace_value(line: str, new: str) -> str:
    body, eol = _split_eol(line)
    m = _STATUS_LINE.match(body)
    assert m is not None
    old_value = m.group(2)
    quote = old_value[0] if len(old_value) >= 2 and old_value[0] == old_value[-1] and old_value[0] in "\"'" else ""
    return f"{m.group(1)}{quote}{new}{quote}{m.group(3)}{eol}"


def _atomic_write(path: Path, data: bytes) -> None:
    fd, tmp = tempfile.mkstemp(prefix=".set_status_", dir=str(path.parent))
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


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="set_status.py", description="Status eines Dokuments setzen")
    parser.add_argument("file")
    parser.add_argument("status", choices=VALID)
    parser.add_argument("--dry-run", action="store_true")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0
    path = Path(args.file)
    try:
        data = path.read_bytes()
        text = data.decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"{args.file}: nicht lesbar ({exc})", file=sys.stderr)
        return 2
    lines = text.splitlines(keepends=True)
    found = locate_status(lines)
    if found is None:
        print(f"{args.file}: Kopf fehlt oder ist ungültig (status: draft | submitted | approved).", file=sys.stderr)
        return 3
    index, old = found
    new = args.status
    if not transition_allowed(old, new):
        print(
            f"{args.file}: Übergang {old} -> {new} nicht zulässig "
            "(approved nur aus submitted; zuerst submitted setzen).",
            file=sys.stderr,
        )
        return 1
    if old == new:
        print(f"{args.file}: {old} -> {new} (unverändert)")
        return 0
    if args.dry_run:
        print(f"{args.file}: {old} -> {new} (Trockenlauf, nichts geschrieben)")
        return 0
    if not os.access(path, os.W_OK):
        print(f"{args.file}: schreibgeschützt.", file=sys.stderr)
        return 2
    lines[index] = _replace_value(lines[index], new)
    try:
        _atomic_write(path, "".join(lines).encode("utf-8"))
    except OSError as exc:
        print(f"{args.file}: Schreibfehler ({exc})", file=sys.stderr)
        return 2
    print(f"{args.file}: {old} -> {new}")
    return 0


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except Exception:
            pass
    sys.exit(main())
