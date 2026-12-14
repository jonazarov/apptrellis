#!/usr/bin/env python3
# spec: HOK-07
"""Sperrregeln (HOK-07): Release und Merge (A), Server-Befehle (B), Secret-Dateien (C).

Ein Geländer, keine Sicherheitsgrenze: Die Regeln greifen auf Befehlstext und Dateipfade.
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
    ask,
    block,
    find_project_root,
    git,
    is_secret_file,
    run,
    segment_cwd,
    split_command,
)

PROTECTED_BRANCHES = ("main", "master")
REASON_A = "Release-Tag bzw. Merge auf `main` nur nach ausdrücklicher Bestätigung eines Menschen (Mindestregel 5)."
REASON_B = (
    "Agenten haben keinen Zugriff auf Server (Mindestregel 5). Führe den Befehl nicht aus; teile dem "
    "Projektleiter mit, was nötig wäre."
)
REASON_C = (
    "Secret-Dateien werden nicht gelesen oder geändert; Secrets gehören nie in Chat oder Log (Mindestregel 6). "
    "Frage den Projektleiter nach der Angabe, die du brauchst, ohne den Wert anzufordern."
)
_LISTING = {"ls", "dir", "get-childitem", "gci", "tree", "test", "[", "[[", "test-path"}
_TAG_QUERY = {"-l", "--list", "--contains", "--no-contains", "--points-at", "--merged", "--no-merged", "-v",
              "--verify", "--sort", "--format", "--column"}
_TAG_VALUE_OPTS = {"-m", "-F", "-u", "--message", "--file", "--local-user", "--cleanup"}
_PUSH_VALUE_OPTS = {"-o", "--push-option", "--repo", "--receive-pack", "--exec", "--signed"}


# ---------------------------------------------------------------------------
# Gruppe A: Release und Merge
# ---------------------------------------------------------------------------


def _branch(cwd: str, cache: dict[str, str | None]) -> str | None:
    if cwd not in cache:
        try:
            res = git(["symbolic-ref", "--short", "HEAD"], cwd)
            cache[cwd] = res.stdout.strip() if res.returncode == 0 else None
        except GitError:
            cache[cwd] = None
    return cache[cwd]


def _positional(args: list[str], value_opts: set[str]) -> list[str]:
    out: list[str] = []
    i = 0
    after_dd = False
    while i < len(args):
        a = args[i]
        if after_dd:
            out.append(a)
        elif a == "--":
            after_dd = True
        elif a in value_opts:
            i += 1
        elif not a.startswith("-"):
            out.append(a)
        i += 1
    return out


def _git_release(seg: Segment, event: Event, cache: dict[str, str | None]) -> str | None:
    sub, a = seg.git_sub, seg.git_args
    cwd = segment_cwd(event, seg)
    if sub == "tag":
        for x in a:
            if x in _TAG_QUERY or x.startswith(("--sort=", "--format=", "--contains=", "--points-at=", "--list")) \
                    or re.fullmatch(r"-n\d*", x):
                return None
        pos = _positional(a, _TAG_VALUE_OPTS)
        if pos:
            return f"git tag {pos[0]} (Release-Tag)"
        return None
    if sub == "push":
        if any(x in ("--tags", "--follow-tags", "--delete", "-d") or x.startswith("--delete") or "refs/tags/" in x
               for x in a):
            return "git push mit Tags (Release-Tag)"
        pos = _positional(a, _PUSH_VALUE_OPTS)
        refspecs = pos[1:]
        for r in refspecs:
            r1 = r.lstrip("+")
            if r1 == "tag" or re.fullmatch(r"(?:.*:)?v\d[\w.\-+]*", r1):
                return f"git push {r1} (Release-Tag)"
            dest = r1.split(":")[-1]
            if dest.startswith("refs/heads/"):
                dest = dest[len("refs/heads/"):]
            if dest == "HEAD":
                dest = _branch(cwd, cache) or ""
            if dest in PROTECTED_BRANCHES:
                return f"git push nach {dest} (Merge auf {dest})"
        if not refspecs and _branch(cwd, cache) in PROTECTED_BRANCHES:
            return f"git push auf dem Branch {_branch(cwd, cache)} (Merge auf main)"
        return None
    if sub == "merge":
        if any(x in ("--abort", "--continue", "--quit") for x in a):
            return None
        br = _branch(cwd, cache)
        if br in PROTECTED_BRANCHES:
            return f"git merge auf dem Branch {br} (Merge auf main)"
        return None
    if sub == "pull":
        if any(x in ("-r", "--rebase") or x.startswith("--rebase=") for x in a):
            return None
        br = _branch(cwd, cache)
        if br in PROTECTED_BRANCHES:
            return f"git pull (Merge) auf dem Branch {br}"
        return None
    return None


def _gh_release(seg: Segment) -> str | None:
    args = list(seg.args)
    i = 0
    while i < len(args) and args[i].startswith("-"):
        i += 2 if args[i] in ("-R", "--repo", "--hostname") else 1
    rest = args[i:]
    if len(rest) >= 2 and rest[0] == "release" and rest[1] in ("create", "edit", "delete"):
        return f"gh release {rest[1]} (Release)"
    if len(rest) >= 2 and rest[0] == "pr" and rest[1] == "merge":
        return "gh pr merge (Merge auf main)"
    if rest and rest[0] == "api":
        a = rest[1:]
        method = None
        has_fields = False
        endpoint = None
        j = 0
        while j < len(a):
            x = a[j]
            if x in ("-X", "--method") and j + 1 < len(a):
                method = a[j + 1].upper()
                j += 2
                continue
            if x.startswith("--method="):
                method = x.split("=", 1)[1].upper()
            elif x in ("-f", "-F", "--field", "--raw-field", "--input"):
                has_fields = True
                j += 2
                continue
            elif x.startswith(("--field=", "--raw-field=", "--input=")):
                has_fields = True
            elif x in ("-H", "--header", "-q", "--jq", "-t", "--template", "--hostname"):
                j += 2
                continue
            elif not x.startswith("-") and endpoint is None:
                endpoint = x
            j += 1
        writing = method in ("POST", "PUT", "PATCH", "DELETE") if method else has_fields
        if endpoint and writing:
            if "releases" in endpoint or "git/refs" in endpoint:
                return "gh api schreibend auf releases bzw. git/refs (Release-Tag)"
            if "merge" in endpoint:
                return "gh api schreibend auf merge (Merge auf main)"
    return None


# ---------------------------------------------------------------------------
# Gruppe B: Server-Befehle
# ---------------------------------------------------------------------------

_REMOTE_SPEC = re.compile(r"^(?:[\w.\-]+@)?(\[[0-9A-Fa-f:]+\]|[\w.\-]{2,}):")
_SSH_VALUE_OPTS = {"-p", "-i", "-l", "-o", "-F", "-J", "-L", "-R", "-D", "-b", "-c", "-E", "-e", "-I", "-m", "-O",
                   "-Q", "-S", "-W", "-w", "-B", "-P", "-pw", "-s"}


def _clean_host(h: str) -> str:
    h = re.sub(r"^[a-z][a-z0-9+.\-]*://", "", h, flags=re.I)
    h = h.split("/", 1)[0]
    h = h.rsplit("@", 1)[-1]
    if h.startswith("["):
        return h.split("]")[0].lstrip("[")
    return h.split(":", 1)[0]


def _remote_hosts(args: list[str]) -> list[str]:
    hosts: list[str] = []
    for a in args:
        m = _REMOTE_SPEC.match(a)
        if m:
            hosts.append(m.group(1).strip("[]"))
        elif re.match(r"^(?:rsync|scp|sftp|ssh)://", a, re.I):
            hosts.append(_clean_host(a))
    return hosts


def _server_hosts(seg: Segment) -> list[str] | None:
    """``None``: kein Serverzugriff; Liste: Zielhosts (leer = unbekannt)."""
    prog, args = seg.program, seg.args
    if prog in ("ssh", "plink", "telnet", "sftp"):
        pos = _positional(args, _SSH_VALUE_OPTS if prog != "telnet" else set())
        return [_clean_host(pos[0])] if pos else []
    if prog in ("scp", "pscp"):
        hosts = _remote_hosts(_positional(args, _SSH_VALUE_OPTS))
        return hosts if hosts else None
    if prog == "rsync":
        hosts = _remote_hosts(_positional(args, {"-e", "--rsh", "--exclude", "--include", "--port", "--filter"}))
        return hosts if hosts else None
    if prog == "docker":
        i = 0
        while i < len(args):
            a = args[i]
            if a in ("-H", "--host") and i + 1 < len(args):
                val = args[i + 1]
            elif a.startswith("--host="):
                val = a.split("=", 1)[1]
            elif a.startswith("-H") and len(a) > 2 and not a.startswith("--"):
                val = a[2:].lstrip("=")
            else:
                if a == "context" and i + 1 < len(args) and args[i + 1] == "use":
                    return []
                i += 1
                continue
            if val.lower().startswith(("unix://", "npipe://", "fd://")):
                return None
            return [_clean_host(val)]
        return None
    if prog in ("enter-pssession", "new-pssession", "invoke-command"):
        low = [a.lower() for a in args]
        hosts: list[str] = []
        found = False
        for i, a in enumerate(low):
            if a in ("-computername", "-cn", "-hostname", "-hn") or a.startswith("-comp"):
                found = True
                if i + 1 < len(args):
                    hosts += [h.strip() for h in args[i + 1].split(",") if h.strip()]
            elif a.startswith("-session"):
                found = True
        if prog != "invoke-command":
            found = True
            if not hosts:
                pos = [a for a in args if not a.startswith("-")]
                if pos:
                    hosts = [h.strip() for h in pos[0].split(",") if h.strip()]
        return hosts if found else None
    return None


def _test_host_lines(root: Path) -> list[str]:
    p = root / "docs" / "00-project" / "project-profile.md"
    try:
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return []
    out: list[str] = []
    level = 0
    inside = False
    for line in lines:
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            if inside and len(m.group(1)) <= level:
                break
            if not inside and "umgebungen" in m.group(2).lower():
                inside, level = True, len(m.group(1))
            continue
        if inside:
            out.append(line)
    return out


def _line_names_host(line: str, host: str) -> bool:
    if "|" in line:  # Tabellenzeile: Zelle muss der Host sein
        for cell in line.split("|"):
            c = cell.strip().strip("`*_ ")
            if c and _clean_host(c).lower() == host.lower():
                return True
        return False
    return re.search(r"(?<![\w.\-])" + re.escape(host) + r"(?![\w\-])", line, re.I) is not None


def is_test_host(host: str, root: Path) -> bool:
    """Ist ``host`` im Abschnitt „Umgebungen“ von project-profile.md als Test-System eingetragen?

    Angenommen (Format nicht festgelegt): Zeile mit „Test“, ohne „Produktion“/„prod“, die den Host nennt
    (Tabellenzelle oder Wort).
    """
    if not host:
        return False
    for line in _test_host_lines(root):
        if (re.search(r"test", line, re.I) and not re.search(r"produktiv|produktion|production|\bprod\b", line, re.I)
                and _line_names_host(line, host)):
            return True
    return False


# ---------------------------------------------------------------------------
# Gruppe C: Secret-Dateien
# ---------------------------------------------------------------------------


def _secret_arg(token: str) -> bool:
    t = token
    if t.startswith("-") and "=" in t:
        t = t.split("=", 1)[1]
    elif t.startswith("-"):
        return False
    t = t.lstrip("@<>")
    if not t or re.search(r"\s", t):
        return False
    return is_secret_file(t)


def _secret_in_segment(seg: Segment) -> str | None:
    for r in seg.redirects:
        if _secret_arg(r):
            return r
    if seg.program in _LISTING:
        return None
    for tok in seg.words:
        if _secret_arg(tok):
            return tok
    return None


# ---------------------------------------------------------------------------


def evaluate(event: Event) -> Reaction:
    if event.kind not in ("shell", "read", "write"):
        return allow()
    root = find_project_root(event.cwd)
    if root is None:
        return allow()
    if event.kind in ("read", "write"):
        for p in event.paths:
            if is_secret_file(p):
                return block(f"{REASON_C}\nBlockiert (Mindestregel 6): Zugriff auf die Secret-Datei {p}.")
        return allow()
    cache: dict[str, str | None] = {}
    asks: list[str] = []
    for seg in split_command(event.command or "", event.shell):
        if seg.nested:
            continue
        hit = _secret_in_segment(seg)
        if hit:
            return block(f"{REASON_C}\nBlockiert (Mindestregel 6): Secret-Datei {hit} im Befehl.")
        hosts = _server_hosts(seg)
        if hosts is not None and not (hosts and all(is_test_host(h, root) for h in hosts)):
            target = ", ".join(hosts) if hosts else "unbekannt"
            return block(f"{REASON_B}\nBlockiert (Mindestregel 5): {seg.program} mit Ziel {target}.")
        if seg.program == "git":
            found = _git_release(seg, event, cache)
        elif seg.program == "gh":
            found = _gh_release(seg)
        else:
            found = None
        if found:
            asks.append(found)
    if asks:
        return ask(f"{REASON_A}\nErkannt: {'; '.join(asks)}.")
    return allow()


if __name__ == "__main__":
    sys.exit(run(evaluate, fail_kind=BLOCK))
