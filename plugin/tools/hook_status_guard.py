#!/usr/bin/env python3
# spec: HOK-02
"""Freigabestand nur durch ``approve`` (HOK-02).

Blockiert Schreibzugriffe der Plattform auf ``docs/00-project/approvals.yaml``, Shell-Befehle, die diese Datei
auf einem anderen Weg als über ``tools/approval.py`` des Plugins schreiben, löschen oder verschieben, und das
Setzen von ``status: approved`` im Kopf eines Dokuments.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import document_status  # noqa: E402
from hook_common import (  # noqa: E402
    BLOCK,
    Event,
    Reaction,
    Segment,
    allow,
    apply_edits,
    block,
    find_project_root,
    is_plugin_tool_call,
    normalize_path,
    run,
    split_command,
)

REASON = (
    "Der Freigabestand wird nur durch `/apptrellis:approve` gesetzt (tools/approval.py), nach ausdrücklicher "
    "Zustimmung des Projektleiters. `status: approved` im Kopf eines Dokuments wird nicht mehr gesetzt."
)
APPROVALS = "docs/00-project/approvals.yaml"
TOOL = "approval.py"
_APPROVALS_WORD = re.compile(r"approvals\.ya?ml", re.IGNORECASE)
_DELETE_PROGS = {"rm", "del", "erase", "rmdir", "unlink", "truncate", "remove-item", "ri", "rename-item", "ren",
                 "rename", "rni", "cp", "mv", "copy", "move", "copy-item", "move-item", "cpi", "mi", "clear-content", "clc", "new-item", "ni", "install", "rsync", "dd", "ln"}
_HEADER_FILES = (".md", ".markdown", ".yaml", ".yml")
_APPROVED_LINE = re.compile(r"(?m)^\s*status\s*:\s*[\"']?approved[\"']?\s*$")
_WORD_APPROVED = re.compile(r"\bapproved\b")
_WORD_STATUS = re.compile(r"\b(status|draft|submitted)\b")
_INLINE_FLAGS = {"-c", "-e", "--eval", "-p", "--print", "-command"}


def _status(text: str | None) -> str | None:
    if text is None:
        return None
    return document_status.status_of_text(text)[0]


def _check_write(event: Event, root: Path) -> Reaction | None:
    for raw in event.paths:
        norm = normalize_path(raw, root, cwd=event.cwd)
        if (norm.relative or "").lower() == APPROVALS:
            return block(f"{REASON}\nDatei: {APPROVALS} (Schreibzugriff nur über tools/approval.py).")
        if not norm.absolute.name.lower().endswith(_HEADER_FILES):
            continue
        before_text: str | None = None
        try:
            if norm.absolute.is_file():
                before_text = norm.absolute.read_bytes().decode("utf-8", "replace")
        except OSError:
            before_text = None
        before = _status(before_text)
        after: str | None
        changed_fallback = False
        if event.content is not None:
            after = _status(event.content)
        elif event.edits:
            new_text = apply_edits(before_text, event) if before_text is not None else None
            if new_text is not None:
                after = _status(new_text)
            else:
                after = None
                changed_fallback = any(_APPROVED_LINE.search(e[1]) for e in event.edits)
        else:
            continue
        if changed_fallback:
            return block(f"{REASON}\nDatei: {norm.relative or raw} (Statuswechsel nach approved erkannt).")
        if after == "approved" and before != "approved":
            return block(f"{REASON}\nDatei: {norm.relative or raw} ({before or 'neu'} -> approved).")
    return None


def _is_write_pattern(seg: Segment) -> bool:
    prog = seg.program
    args = [a.lower() for a in seg.args]
    if seg.redirects:
        return True
    if any(w.lower().startswith("-replace") for w in seg.words):
        return True
    if prog == "tee" or prog in ("set-content", "add-content", "out-file", "sc", "ac"):
        return True
    if prog == "sed" and any(a.startswith("-i") or a == "--in-place" or re.fullmatch(r"-[a-z]*i[a-z]*", a) for a in args):
        return True
    if prog == "perl" and any(re.fullmatch(r"-[a-z]*[pi][a-z]*", a) for a in args):
        return True
    if prog in ("awk", "gawk") and "-i" in args and "inplace" in args:
        return True
    if re.fullmatch(r"python[\d.]*|pythonw|py|node|nodejs", prog):
        if any(a in _INLINE_FLAGS for a in args):
            return True
    if prog in ("cp", "mv", "copy", "move", "copy-item", "move-item"):
        if any("docs/" in a.replace("\\", "/") for a in args):
            return True
    return False


def _is_delete_or_move(seg: Segment) -> bool:
    if seg.program in _DELETE_PROGS:
        return True
    return seg.program == "git" and seg.git_sub in ("rm", "mv", "checkout", "restore", "reset", "stash", "clean")


def _check_shell(event: Event) -> Reaction | None:
    groups: dict[str, list[Segment]] = {}
    for seg in split_command(event.command or "", event.shell):
        if seg.nested:
            continue
        if is_plugin_tool_call(seg, event.plugin_root, TOOL, event.cwd):
            continue
        groups.setdefault(seg.group, []).append(seg)
    for segs in groups.values():
        text = " | ".join(s.text for s in segs)  # Pipeline gilt als Einheit
        if _APPROVALS_WORD.search(text) and any(_is_write_pattern(s) or _is_delete_or_move(s) for s in segs):
            return block(f"{REASON}\nErkannt: Schreib-, Lösch- oder Verschiebezugriff auf {APPROVALS}: {text[:120]}")
        if _WORD_APPROVED.search(text) and _WORD_STATUS.search(text) and any(_is_write_pattern(s) for s in segs):
            return block(f"{REASON}\nErkannt: Schreibzugriff im Befehl: {text[:120]}")
    return None


def evaluate(event: Event) -> Reaction:
    if event.kind not in ("write", "shell"):
        return allow()
    root = find_project_root(event.cwd)
    if root is None:
        return allow()
    result = _check_write(event, root) if event.kind == "write" else _check_shell(event)
    return result or allow()


if __name__ == "__main__":
    sys.exit(run(evaluate, fail_kind=BLOCK))
