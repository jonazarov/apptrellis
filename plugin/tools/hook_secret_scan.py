#!/usr/bin/env python3
# spec: HOK-04
"""Keine Secrets in Commits (HOK-04).

Vor ``git commit`` werden Dateinamen und hinzugefügte Zeilen der zu committenden Änderungen auf typische
Muster von Secrets geprüft. Treffer blockieren den Commit; Werte werden nie ausgegeben.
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
    git,
    is_secret_file,
    limit_lines,
    notice,
    run,
    segment_cwd,
    split_command,
)

ALLOW_MARKER = "apptrellis:allow-secret"
_STAGERS = {"add", "stage", "rm", "mv", "apply", "update-index"}

_KEYWORDS = r"(?:password|passwort|passwd|secret|token|api[_-]?key|apikey|client[_-]?secret|private[_-]?key)"
_PROVIDER = [
    ("privater Schlüssel", re.compile(r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY(?: BLOCK)?-----")),
    ("AWS-Zugangsschlüssel", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub-Token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("Slack-Token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("Google-API-Schlüssel", re.compile(r"\bAIza[0-9A-Za-z_-]{35}")),
    ("API-Schlüssel (sk-)", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("JSON Web Token", re.compile(r"\beyJ[A-Za-z0-9_-]{5,}\.eyJ[A-Za-z0-9_-]{5,}\.[A-Za-z0-9_-]{5,}")),
]
_URL_CREDS = re.compile(r"://[^/\s:@'\"]+:([^@\s/'\"]+)@")
_ASSIGN = re.compile(
    r"(?i)(?<![A-Za-z0-9])[A-Za-z0-9_.\-]*?" + _KEYWORDS + r"[0-9]*[\"']?\s*[:=]{1,2}\s*"
    r"(?:\"([^\"]*)\"|'([^']*)'|([^\s,;#\"']+))"
)
_ENV_REF = re.compile(r"os\.environ|process\.env|getenv|\bENV\[|Environment\.GetEnvironmentVariable|\$env:", re.I)
_PLACEHOLDER = [
    re.compile(r"^<.*>$"),
    re.compile(r"\$\{.*\}"),
    re.compile(r"\{\{.*\}\}"),
    re.compile(r"^%.*%$"),
    re.compile(r"^\$[A-Za-z_]"),
    re.compile(r"^[xX*.\-_ ]*$"),
    re.compile(r"(?i)changeme|example|dummy|placeholder|^your[-_ ]"),
]


def is_placeholder(value: str) -> bool:
    return any(p.search(value) for p in _PLACEHOLDER)


def scan_line(line: str) -> list[str]:
    """Namen der Muster, die in der Zeile treffen (ohne Werte)."""
    hits: list[str] = []
    for name, rx in _PROVIDER:
        for m in rx.finditer(line):
            tail = m.group(0)
            if is_placeholder(tail) or re.search(r"[xX*]{8,}$", tail):
                continue
            hits.append(name)
            break
    m = _URL_CREDS.search(line)
    if m and not is_placeholder(m.group(1)):
        hits.append("Zugangsdaten in Adresse")
    if not _ENV_REF.search(line):
        for m in _ASSIGN.finditer(line):
            quoted = m.group(1) if m.group(1) is not None else m.group(2)
            value = quoted if quoted is not None else m.group(3)
            if value is None or len(value) < 8 or is_placeholder(value):
                continue
            if quoted is None and re.search(r"[()\[\]]", value):
                continue
            hits.append("Zuweisung an Namen wie password/token/secret")
            break
    return hits


def parse_diff(text: str) -> tuple[list[tuple[str, int, str]], int]:
    """(hinzugefügte Zeilen als (Datei, Zeilennummer, Text), Zahl der Binärdateien)."""
    added: list[tuple[str, int, str]] = []
    binary = 0
    cur: str | None = None
    lineno = 0
    in_hunk = False
    for line in text.splitlines():
        if line.startswith("diff --git "):
            cur, in_hunk = None, False
            continue
        if not in_hunk:
            if line.startswith("+++ "):
                name = line[4:].split("\t")[0].strip()
                if name == "/dev/null":
                    cur = None
                else:
                    name = name.strip('"')
                    cur = name[2:] if name.startswith("b/") else name
                continue
            if line.startswith("Binary files") or line.startswith("GIT binary patch"):
                binary += 1
                continue
        if line.startswith("@@"):
            m = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)", line)
            lineno = int(m.group(1)) if m else 0
            in_hunk = True
            continue
        if in_hunk and line.startswith("+") and cur is not None:
            added.append((cur, lineno, line[1:]))
            lineno += 1
    return added, binary


def _check_commit(event: Event, seg: Segment) -> tuple[list[str], list[str]]:
    """(Treffer als Zeilen, Hinweise)."""
    cwd = segment_cwd(event, seg)
    rc = git(["rev-parse", "--is-inside-work-tree"], cwd)
    if rc.returncode != 0:
        return [], ["Kein Git-Repo im Arbeitsverzeichnis; Commit nicht auf Secrets geprüft."]
    diffs = [["diff", "--cached", "-U0", "--no-color", "--no-ext-diff", "--no-textconv"]]
    names_cmds = [["diff", "--cached", "--name-only"]]
    if commit_uses_all(seg.git_args):
        diffs.append(["diff", "-U0", "--no-color", "--no-ext-diff", "--no-textconv"])
        names_cmds.append(["diff", "--name-only"])
    findings: list[str] = []
    seen_names: set[str] = set()
    for cmd in names_cmds:
        res = git(cmd, cwd)
        for name in res.stdout.splitlines():
            name = name.strip()
            if name and name not in seen_names and is_secret_file(name):
                seen_names.add(name)
                findings.append(f"{name}: Secret-Datei (Dateiname)")
    skipped_marked = 0
    binary_total = 0
    for cmd in diffs:
        res = git(cmd, cwd)
        added, binary = parse_diff(res.stdout)
        binary_total += binary
        for fname, lineno, text in added:
            if ALLOW_MARKER in text:
                skipped_marked += 1
                continue
            for pattern in scan_line(text):
                findings.append(f"{fname}:{lineno}: {pattern}")
    notices: list[str] = []
    if skipped_marked:
        notices.append(f"{skipped_marked} Zeile(n) mit Markierung {ALLOW_MARKER} nicht geprüft.")
    if binary_total:
        notices.append(f"{binary_total} Binärdatei(en) nicht geprüft.")
    return findings, notices


def evaluate(event: Event) -> Reaction:
    if event.kind != "shell":
        return allow()
    segs = split_command(event.command or "", event.shell)
    findings: list[str] = []
    notices: list[str] = []
    for i, seg in enumerate(segs):
        if seg.program != "git" or seg.git_sub != "commit":
            continue
        if any(s.program == "git" and s.git_sub in _STAGERS for s in segs[:i]):
            return block(
                "Commit nicht prüfbar: Im selben Befehl wird zuvor Git-Index verändert (git add o.ae.), "
                "der Index ist beim Prüfzeitpunkt noch nicht gefüllt. Zuerst stagen und den Commit "
                "als getrennten Befehl ausführen."
            )
        try:
            f, n = _check_commit(event, seg)
        except GitError as exc:
            notices.append(f"Commit nicht auf Secrets geprüft ({exc}).")
            continue
        findings += f
        notices += n
    if findings:
        lines = ["Commit blockiert: mögliche Secrets in der Änderung (Werte werden nicht ausgegeben)."]
        lines += limit_lines(findings, 7, "weitere Treffer")
        lines.append(
            "Secret aus der Änderung entfernen (Umgebungsvariable oder Secret-Speicher nutzen). Ist es bereits in "
            "einem Chat, einem Log oder einem früheren Commit gelandet, ist es sofort zu erneuern (Mindestregel 6)."
        )
        return block("\n".join(lines))
    if notices:
        return notice("AppTrellis Secret-Prüfung: " + " ".join(notices))
    return allow()


if __name__ == "__main__":
    sys.exit(run(evaluate, fail_kind=BLOCK))
