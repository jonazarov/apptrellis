#!/usr/bin/env python3
# spec: HOK-03
"""Schreibschutz für ``apptrellis.yaml`` (HOK-03).

Die Datei wird nur über ``tools/project_config.py`` (``init``, ``set``, ``mark-synced``) geschrieben.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hook_common import (  # noqa: E402
    BLOCK,
    Event,
    Reaction,
    Segment,
    allow,
    block,
    find_git_root,
    find_project_root,
    is_plugin_tool_call,
    normalize_path,
    plugin_call_args,
    run,
    split_command,
)

FILE = "apptrellis.yaml"
REASON = (
    "`apptrellis.yaml` wird nur über `tools/project_config.py` geschrieben (`init` durch `setup`, "
    "`set` durch `configure`, `mark-synced` durch `sync`). Änderungen der Konfiguration legst du über "
    "`/apptrellis:configure` vor; das Nachziehen betroffener Projektergebnisse wird dort zur Entscheidung vorgelegt."
)
ALLOWED_SUBCOMMANDS = ("init", "set", "mark-synced")
_MOVERS = {"mv", "move", "rm", "del", "erase", "remove-item", "ri", "rename-item", "ren", "rni", "move-item", "mi", "rmdir"}
_COPIERS = {"cp", "copy", "copy-item", "cpi"}
_WRITERS = {"tee", "set-content", "add-content", "out-file", "sc", "ac", "new-item", "ni", "touch", "truncate"}
_GIT_SUBS = {"checkout", "restore", "reset", "stash", "rm", "mv"}
_VARIABLE = re.compile(r"[$%*?`]")


def project_root(cwd: str) -> Path:
    return find_project_root(cwd) or find_git_root(cwd) or Path(cwd)


def _is_target(token: str, root: Path, cwd: str) -> bool:
    """Nennt das Argument die Datei ``<Projektwurzel>/apptrellis.yaml``?"""
    t = token.strip()
    if "=" in t and t.startswith("-"):
        t = t.split("=", 1)[1]
    t = t.lstrip("@<")
    base = t.replace("\\", "/").rsplit("/", 1)[-1].lower()
    if base != FILE:
        return False
    if _VARIABLE.search(t):
        return True
    rel = normalize_path(t, root, cwd=cwd).relative
    return rel is not None and rel.lower() == FILE


def _check_segment(seg: Segment, root: Path, cwd: str) -> str | None:
    if any(_is_target(r, root, cwd) for r in seg.redirects):
        return "Umleitung nach apptrellis.yaml"
    args = [a for a in seg.args]
    hits = [a for a in args if _is_target(a, root, cwd)]
    prog = seg.program
    if prog in _WRITERS and hits:
        return f"{prog} auf apptrellis.yaml"
    if prog == "sed" and hits and any(re.fullmatch(r"-[A-Za-z]*i[A-Za-z]*|-i.*|--in-place.*", a) for a in args):
        return "sed -i auf apptrellis.yaml"
    if prog == "perl" and hits and any(re.fullmatch(r"-[a-z]*[pi][a-z]*", a) for a in args):
        return "perl -i auf apptrellis.yaml"
    if prog in _MOVERS and hits:
        return f"{prog} mit apptrellis.yaml"
    if prog in _COPIERS:
        positional = [a for a in args if not a.startswith("-")]
        if positional and _is_target(positional[-1], root, cwd):
            return f"{prog} mit apptrellis.yaml als Ziel"
        if any(re.fullmatch(r"-destination", a.lower()) for a in args) and hits:
            return f"{prog} mit apptrellis.yaml als Ziel"
    if prog == "git" and seg.git_sub in _GIT_SUBS and hits:
        return f"git {seg.git_sub} mit apptrellis.yaml"
    if re.fullmatch(r"python[\d.]*|pythonw|py|node|nodejs", prog):
        for i, a in enumerate(args):
            if a in ("-c", "-e", "--eval", "-p") and i + 1 < len(args) and FILE in args[i + 1].lower():
                return "Inline-Code mit apptrellis.yaml"
    return None


def evaluate(event: Event) -> Reaction:
    if event.kind not in ("write", "shell"):
        return allow()
    root = project_root(event.cwd)
    if event.kind == "write":
        for raw in event.paths:
            norm = normalize_path(raw, root, cwd=event.cwd)
            if norm.relative is not None and norm.relative.lower() == FILE:
                return block(f"{REASON}\nBlockiert: Schreibzugriff auf {FILE}.")
        return allow()
    for seg in split_command(event.command or "", event.shell):
        if seg.nested:
            continue
        reason = _check_segment(seg, root, event.cwd)
        if is_plugin_tool_call(seg, event.plugin_root, "project_config.py", event.cwd):
            sub = next((a for a in plugin_call_args(seg) if not a.startswith("-")), None)
            if sub in ALLOWED_SUBCOMMANDS or sub in ("show", "get", "validate"):
                if any(_is_target(r, root, event.cwd) for r in seg.redirects):
                    return block(f"{REASON}\nBlockiert: Umleitung nach {FILE}.")
                continue
        if reason:
            return block(f"{REASON}\nBlockiert: {reason}.")
    return allow()


if __name__ == "__main__":
    sys.exit(run(evaluate, fail_kind=BLOCK))
