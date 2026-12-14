#!/usr/bin/env python3
# spec: HOK-05
"""Keine Dateien aus ``raw/`` ins Repo (HOK-05).

Blockiert Git-Befehle, die Dateien aus ``raw/`` vormerken oder committen würden; meldet das Kopieren von
Rohdaten und ein fehlendes Ignorieren von ``raw/``.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hook_common import (  # noqa: E402
    BLOCK,
    Event,
    GitError,
    Reaction,
    Segment,
    allow,
    block,
    commit_uses_all,
    find_project_root,
    git,
    limit_lines,
    normalize_path,
    notice,
    run,
    segment_cwd,
    split_command,
)

RAW = "raw"
ATTACHMENTS = "docs/01-functional/attachments"
_GLOB = re.compile(r"[*?\[]")
_COPY_PROGS = {"cp", "copy", "copy-item", "cpi", "mv", "move", "move-item", "mi"}
BLOCK_HINT = (
    "`raw/` enthält Originale mit echten Personendaten und gehört nie ins Repo; ins Repo gelangen nur "
    "anonymisierte Fassungen (`/apptrellis:anonymize`, Ablage unter `docs/01-functional/attachments/`). "
    "Ist bereits etwas committet, ist das dem Projektleiter zu melden."
)


def inside_raw(rel: str | None) -> bool:
    return rel is not None and (rel == RAW or rel.startswith(RAW + "/"))


def _positional(args: list[str]) -> list[str]:
    out: list[str] = []
    after_dd = False
    for a in args:
        if after_dd:
            out.append(a)
        elif a == "--":
            after_dd = True
        elif not a.startswith("-"):
            out.append(a)
    return out


def _is_force(args: list[str]) -> bool:
    for a in args:
        if a == "--":
            break
        if a == "--force" or (re.fullmatch(r"-[A-Za-z]+", a) and "f" in a[1:]):
            return True
    return False


def _whole_tree(args: list[str]) -> bool:
    return any(a == "--all" or (re.fullmatch(r"-[A-Za-z]+", a) and "A" in a[1:]) for a in args)


def _check_pathspecs(paths: list[str], root: Path, base: str, force: bool, whole: bool) -> list[str]:
    bad: list[str] = []
    raw_exists = (root / RAW).is_dir()
    for p in paths:
        m = _GLOB.search(p)
        literal = p[: m.start()] if m else p
        norm = normalize_path(literal or ".", root, cwd=base)
        if inside_raw(norm.relative):
            bad.append(p)
        elif force and raw_exists and norm.relative == "" and not m:
            bad.append(f"{p} (mit --force schliesst das raw/ ein)")
        elif force and raw_exists and m and norm.relative == "":
            bad.append(f"{p} (mit --force schliesst das raw/ ein)")
    if force and whole and raw_exists and not paths:
        bad.append("-A/--all (mit --force schliesst das raw/ ein)")
    return bad


def _move_info(seg: Segment) -> tuple[list[str], str | None]:
    args = seg.args
    lower = [a.lower() for a in args]
    if "-destination" in lower:
        i = lower.index("-destination")
        dest = args[i + 1] if i + 1 < len(args) else None
        sources: list[str] = []
        for key in ("-path", "-literalpath"):
            if key in lower:
                j = lower.index(key)
                if j + 1 < len(args):
                    sources += args[j + 1].split(",")
        if not sources:
            pos = [a for k, a in enumerate(args) if not a.startswith("-") and k != i + 1]
            sources = pos[:1]
        return sources, dest
    pos = _positional(args)
    if len(pos) >= 2:
        return pos[:-1], pos[-1]
    return [], None


def evaluate(event: Event) -> Reaction:
    if event.kind != "shell":
        return allow()
    root = find_project_root(event.cwd)
    if root is None:
        return allow()
    blocked: list[str] = []
    notices: list[str] = []
    saw_git = False
    for seg in split_command(event.command or "", event.shell):
        if seg.nested:
            continue
        if seg.program == "git":
            saw_git = True
            base = segment_cwd(event, seg)
            sub, gargs = seg.git_sub, seg.git_args
            if sub in ("add", "stage"):
                blocked += _check_pathspecs(_positional(gargs), root, base, _is_force(gargs), _whole_tree(gargs))
            elif sub == "update-index":
                if any(a in ("--add", "--force-add") for a in gargs):
                    blocked += _check_pathspecs(_positional(gargs), root, base, False, False)
            elif sub == "commit":
                try:
                    blocked += _commit_paths(seg, root, base)
                except GitError as exc:
                    notices.append(f"Commit nicht auf Dateien aus raw/ geprüft ({exc}).")
            elif sub == "mv":
                _note_copy(seg, root, base, notices)
        elif seg.program in _COPY_PROGS:
            _note_copy(seg, root, event.cwd, notices)
    if blocked:
        lines = ["Blockiert: Dateien aus raw/ würden ins Repo gelangen:"]
        lines += limit_lines([f"- {b}" for b in blocked], 10, "weitere Pfade")
        lines.append(BLOCK_HINT)
        return block("\n".join(lines))
    if saw_git and (root / RAW).is_dir():
        try:
            res = git(["check-ignore", "-q", RAW + "/"], root)
            if res.returncode == 1:
                notices.append("`raw/` existiert, ist aber laut `git check-ignore` nicht ignoriert: `.gitignore` ergänzen.")
        except GitError:
            pass
    if notices:
        return notice("AppTrellis: " + " ".join(notices))
    return allow()


def _commit_paths(seg: Segment, root: Path, base: str) -> list[str]:
    top = git(["rev-parse", "--show-toplevel"], base)
    if top.returncode != 0:
        return []
    toplevel = top.stdout.strip()
    cmds = [["diff", "--cached", "--name-only"]]
    if commit_uses_all(seg.git_args):
        cmds.append(["diff", "--name-only"])
    bad: list[str] = []
    for cmd in cmds:
        for name in git(cmd, base).stdout.splitlines():
            name = name.strip()
            if name and inside_raw(normalize_path(Path(toplevel) / name, root).relative) and name not in bad:
                bad.append(name)
    return bad


def _note_copy(seg: Segment, root: Path, base: str, notices: list[str]) -> None:
    args = seg.git_args if seg.program == "git" else seg.args
    sources, dest = _move_info(Segment(text=seg.text, words=seg.words, args=args, program=seg.program))
    if not sources or dest is None:
        return
    dest_rel = normalize_path(dest, root, cwd=base).relative
    if inside_raw(dest_rel):
        return
    if dest_rel is not None and (dest_rel == ATTACHMENTS or dest_rel.startswith(ATTACHMENTS + "/")):
        return
    for s in sources:
        if inside_raw(normalize_path(s, root, cwd=base).relative):
            notices.append(
                f"Rohdaten aus raw/ werden nach {dest} kopiert oder verschoben; ins Repo gehören nur anonymisierte Fassungen."
            )
            return


if __name__ == "__main__":
    sys.exit(run(evaluate, fail_kind=BLOCK))
