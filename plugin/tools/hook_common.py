#!/usr/bin/env python3
# spec: TOL-05
"""Gemeinsame Bausteine der Hooks (TOL-05).

Trennt die plattformunabhängige Prüfung (``evaluate(event) -> Reaction``) vom Adapter der
Plattform (``run``): Ereignisse werden normiert, Reaktionen in die Form der Plattform übersetzt.
Dazu kommen Hilfen: Pfadnormalisierung, Zerlegung von Befehlstext, Projektwurzel, Git-Aufruf.

Nur Standardbibliothek, keine Netzwerkzugriffe.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Sequence

# ---------------------------------------------------------------------------
# Reaktionen
# ---------------------------------------------------------------------------

ALLOW = "allow"
NOTICE = "notice"
ASK = "ask"
BLOCK = "block"


@dataclass(frozen=True)
class Reaction:
    """Normierte Reaktion eines Hooks (siehe TOL-05)."""

    kind: str
    message: str = ""


def allow() -> Reaction:
    return Reaction(ALLOW)


def notice(message: str) -> Reaction:
    return Reaction(NOTICE, message)


def ask(message: str) -> Reaction:
    return Reaction(ASK, message)


def block(message: str) -> Reaction:
    return Reaction(BLOCK, message)


# ---------------------------------------------------------------------------
# Normiertes Ereignis und Adapter Claude Code
# ---------------------------------------------------------------------------

WRITE_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
READ_TOOLS = {"Read"}
SHELL_TOOLS = {"Bash", "PowerShell"}

Edit = tuple  # (old_text, new_text, replace_all)


@dataclass
class Event:
    """Normiertes Ereignis (TOL-05)."""

    kind: str  # write | read | shell | session | other
    cwd: str = ""
    plugin_root: str = ""
    paths: list[str] = field(default_factory=list)
    old_text: str | None = None
    new_text: str | None = None
    content: str | None = None
    replace_all: bool = False
    edits: list[tuple[str, str, bool]] = field(default_factory=list)
    command: str | None = None
    shell: str = "bash"  # bash | powershell
    tool_name: str = ""
    event_name: str = ""
    platform: str = "claude-code"


def default_plugin_root() -> str:
    env = os.environ.get("CLAUDE_PLUGIN_ROOT")
    if env:
        return env
    return str(Path(__file__).resolve().parent.parent)


def parse_event(data: object, platform: str = "claude-code", plugin_root: str | None = None) -> Event:
    """Normiert die Ereignisdaten der Plattform (Adapter Claude Code)."""
    if platform != "claude-code":
        raise ValueError(f"Plattform nicht unterstützt: {platform}")
    if not isinstance(data, dict):
        raise ValueError("Ereignisdaten sind kein JSON-Objekt")
    tool = str(data.get("tool_name") or "")
    inp = data.get("tool_input")
    if not isinstance(inp, dict):
        inp = {}
    ev = Event(
        kind="other",
        cwd=str(data.get("cwd") or os.getcwd()),
        plugin_root=plugin_root or default_plugin_root(),
        tool_name=tool,
        event_name=str(data.get("hook_event_name") or ""),
        platform=platform,
    )
    if ev.event_name == "SessionStart" and not tool:
        ev.kind = "session"
        return ev
    if tool in WRITE_TOOLS:
        ev.kind = "write"
        path = inp.get("file_path") or inp.get("notebook_path") or inp.get("path")
        if path:
            ev.paths = [str(path)]
        if isinstance(inp.get("content"), str):
            ev.content = inp["content"]
        if isinstance(inp.get("edits"), list):
            for e in inp["edits"]:
                if isinstance(e, dict):
                    ev.edits.append(
                        (str(e.get("old_string", "")), str(e.get("new_string", "")), bool(e.get("replace_all", False)))
                    )
        elif "old_string" in inp or "new_string" in inp:
            ev.edits.append(
                (str(inp.get("old_string", "")), str(inp.get("new_string", "")), bool(inp.get("replace_all", False)))
            )
        if ev.edits:
            ev.old_text, ev.new_text, ev.replace_all = ev.edits[0]
        if tool == "NotebookEdit" and isinstance(inp.get("new_source"), str):
            ev.new_text = inp["new_source"]
    elif tool in READ_TOOLS:
        ev.kind = "read"
        path = inp.get("file_path") or inp.get("path")
        if path:
            ev.paths = [str(path)]
    elif tool in SHELL_TOOLS:
        ev.kind = "shell"
        ev.command = str(inp.get("command") or "")
        ev.shell = "powershell" if tool == "PowerShell" else "bash"
    return ev


def apply_edits(text: str, event: Event) -> str | None:
    """Wendet die Ersetzungen des Ereignisses auf ``text`` an; ``None``, wenn das nicht gelingt."""
    for old, new, every in event.edits:
        if old == "":
            if text == "":
                text = new
                continue
            return None
        for o, n in ((old, new), (old.replace("\n", "\r\n"), new.replace("\n", "\r\n"))):
            if o in text:
                text = text.replace(o, n) if every else text.replace(o, n, 1)
                break
        else:
            return None
    return text


# ---------------------------------------------------------------------------
# Ausgabe (Adapter Claude Code)
# ---------------------------------------------------------------------------


def _write_stream(stream, text: str) -> None:
    buf = getattr(stream, "buffer", None)
    if buf is not None:
        buf.write(text.encode("utf-8"))
        buf.flush()
    else:
        stream.write(text)
        stream.flush()


def render(reaction: Reaction, event_name: str = "PreToolUse") -> tuple[int, str, str]:
    """Reaktion -> (Exitcode, Standardausgabe, Fehlerausgabe) für Claude Code."""
    if reaction.kind == ALLOW:
        return 0, "", ""
    if reaction.kind == BLOCK:
        return 2, "", reaction.message.rstrip("\n") + "\n"
    if reaction.kind == ASK:
        payload = {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "ask",
                "permissionDecisionReason": reaction.message,
            }
        }
        return 0, json.dumps(payload, ensure_ascii=False) + "\n", ""
    # notice
    if event_name == "SessionStart":
        return 0, reaction.message.rstrip("\n") + "\n", ""
    payload = {
        "systemMessage": reaction.message,
        "hookSpecificOutput": {"hookEventName": event_name or "PreToolUse", "additionalContext": reaction.message},
    }
    return 0, json.dumps(payload, ensure_ascii=False) + "\n", ""


def run(
    evaluate: Callable[[Event], Reaction],
    fail_kind: str = BLOCK,
    argv: Sequence[str] | None = None,
    stdin=None,
    stdout=None,
    stderr=None,
    lenient: bool = False,
) -> int:
    """Liest das Ereignis, ruft ``evaluate`` auf und gibt die Reaktion aus. Liefert den Exitcode."""
    stdin = stdin if stdin is not None else sys.stdin
    stdout = stdout if stdout is not None else sys.stdout
    stderr = stderr if stderr is not None else sys.stderr
    name = Path(sys.argv[0]).stem if sys.argv and sys.argv[0] else "hook"
    event_name = "PreToolUse"
    try:
        parser = argparse.ArgumentParser(add_help=False)
        parser.add_argument("--platform", default="claude-code")
        args, _unknown = parser.parse_known_args(list(argv) if argv is not None else sys.argv[1:])
        raw = stdin.buffer.read() if hasattr(stdin, "buffer") else stdin.read()
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8-sig")
        try:
            data = json.loads(raw)
        except ValueError:
            if not lenient:
                raise
            data = {"hook_event_name": "SessionStart"}  # Sitzungsbeginn braucht die Ereignisdaten nicht
        if isinstance(data, dict) and data.get("hook_event_name"):
            event_name = str(data["hook_event_name"])
        event = parse_event(data, args.platform)
        reaction = evaluate(event)
    except Exception as exc:  # sicher scheitern
        text = f"{type(exc).__name__}: {exc}"
        if fail_kind == BLOCK:
            reaction = block(
                f"AppTrellis-Hook {name}: Die Aktion konnte nicht geprüft werden ({text}). "
                "Sie wird vorsichtshalber blockiert."
            )
        else:
            reaction = notice(f"AppTrellis-Hook {name}: nicht geprüft ({text}).")
    code, out, err = render(reaction, event_name)
    if out:
        _write_stream(stdout, out)
    if err:
        _write_stream(stderr, err)
    return code


# ---------------------------------------------------------------------------
# Projektwurzel und Pfade
# ---------------------------------------------------------------------------


def find_project_root(cwd: str | os.PathLike[str]) -> Path | None:
    """Verzeichnis mit ``apptrellis.yaml`` vom Arbeitsverzeichnis aufwärts."""
    try:
        start = Path(cwd).resolve()
    except (OSError, RuntimeError):
        start = Path(os.path.abspath(cwd))
    for d in (start, *start.parents):
        try:
            if (d / "apptrellis.yaml").is_file():
                return d
        except OSError:
            continue
    return None


def find_git_root(cwd: str | os.PathLike[str]) -> Path | None:
    """Wurzelordner des Git-Repos (Ordner mit ``.git``) ohne Git-Aufruf."""
    try:
        start = Path(cwd).resolve()
    except (OSError, RuntimeError):
        start = Path(os.path.abspath(cwd))
    for d in (start, *start.parents):
        try:
            if (d / ".git").exists():
                return d
        except OSError:
            continue
    return None


@dataclass(frozen=True)
class NormPath:
    absolute: Path
    relative: str | None  # mit "/" geschrieben; "" = Projektwurzel; None = ausserhalb


def _posixify(p: str) -> str:
    p = p.replace("\\", "/")
    if os.name == "nt":
        m = re.match(r"^/(?:cygdrive/|mnt/)?([A-Za-z])(?:/(.*))?$", p)
        if m:
            p = f"{m.group(1).upper()}:/{m.group(2) or ''}"
    return p


def _resolve(p: Path) -> Path:
    try:
        r = p.resolve()
    except (OSError, RuntimeError):
        r = Path(os.path.abspath(p))
    s = str(r)
    if os.name == "nt" and s.startswith("\\\\?\\"):
        s = s[4:]
        if s.upper().startswith("UNC\\"):
            s = "\\\\" + s[4:]
        r = Path(s)
    return r


def normalize_path(
    path: str | os.PathLike[str],
    root: str | os.PathLike[str],
    cwd: str | os.PathLike[str] | None = None,
    case_insensitive: bool | None = None,
) -> NormPath:
    """Pfad absolut machen, ``..``/Trenner vereinheitlichen, Verknüpfungen auflösen.

    Relative Pfade gelten ab ``cwd`` (Vorgabe: ``root``). Unter Windows wird Gross-/Kleinschreibung
    ignoriert; der relative Pfad ist dort kleingeschrieben. Rückgabe: absoluter Pfad und Pfad relativ
    zur Projektwurzel (``None`` ausserhalb).
    """
    ci = (os.name == "nt") if case_insensitive is None else case_insensitive
    text = os.path.expanduser(str(path)) if str(path).startswith("~") else str(path)
    p = Path(_posixify(text))
    if not p.is_absolute():
        p = Path(cwd if cwd else root) / p
    resolved = _resolve(p)
    rroot = _resolve(Path(_posixify(str(root))))

    def key(parts: Sequence[str]) -> list[str]:
        return [x.lower() for x in parts] if ci else list(parts)

    rp, rr = resolved.parts, rroot.parts
    if len(rp) >= len(rr) and key(rp[: len(rr)]) == key(rr):
        rel = "/".join(rp[len(rr):])
        if ci:
            rel = rel.lower()
        return NormPath(resolved, rel)
    return NormPath(resolved, None)


# ---------------------------------------------------------------------------
# Zerlegung von Befehlstext
# ---------------------------------------------------------------------------


@dataclass
class Segment:
    text: str  # Segment im Wortlaut (mit Anführungszeichen)
    words: list[str]  # Programm und Argumente (ohne Zuweisungen und Hüllen wie env/sudo)
    redirects: list[str] = field(default_factory=list)  # Ziele von > und >>
    program: str = ""  # Basisname, klein, ohne .exe
    args: list[str] = field(default_factory=list)
    git_dir: str | None = None
    git_config: list[str] = field(default_factory=list)
    git_sub: str | None = None
    git_args: list[str] = field(default_factory=list)
    group: str = ""  # Segmente einer Pipeline (durch | verbunden) teilen sich die Gruppe
    nested: bool = False  # enthält eine verschachtelte Zeichenkette, die als eigene Segmente folgt


class _Tok:
    __slots__ = ("text", "raw", "quoted", "redir", "target")

    def __init__(self, text: str, raw: str, quoted: bool = False, redir: bool = False, target: bool = True):
        self.text, self.raw, self.quoted, self.redir, self.target = text, raw, quoted, redir, target


_ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*\+?=")
_WRAPPERS = {"env", "sudo", "doas", "time", "call", "nohup", "exec", "nice"}
_WRAPPER_VALUE_OPTS = {"-u", "-g", "-h", "-p", "-C", "-D", "-R", "-T", "-U", "-n"}
_POSIX_SHELLS = {"bash", "sh", "zsh", "dash", "ksh", "ash"}
_PS_SHELLS = {"powershell", "pwsh"}
_SUBST = re.compile(r"\$\(([^()]*)\)")


def _scan(text: str, ps: bool) -> list[tuple[list[_Tok], int]]:
    segs: list[tuple[list[_Tok], int]] = []
    counter = [0]
    toks: list[_Tok] = []
    buf: list[str] = []
    raw: list[str] = []
    state = {"quoted": False, "intok": False}

    def endseg(pipe: bool = False) -> None:
        flush()
        if toks:
            segs.append((list(toks), counter[0]))
            toks.clear()
        if not pipe:
            counter[0] += 1

    def flush() -> None:
        if state["intok"]:
            t = "".join(buf)
            if not state["quoted"] and t in ("{", "}"):
                state["intok"] = False
                buf.clear()
                raw.clear()
                state["quoted"] = False
                if toks:
                    segs.append((list(toks), counter[0]))
                    toks.clear()
                counter[0] += 1
                return
            toks.append(_Tok(t, "".join(raw), state["quoted"]))
        buf.clear()
        raw.clear()
        state["quoted"] = False
        state["intok"] = False

    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c in " \t\r":
            flush()
            i += 1
        elif c in "\n;":
            endseg()
            i += 1
        elif c == "&":
            nxt = text[i + 1] if i + 1 < n else ""
            if nxt == "&":
                endseg()
                i += 2
            elif nxt == ">":
                flush()
                j = i + 2
                if j < n and text[j] == ">":
                    j += 1
                toks.append(_Tok(text[i:j], text[i:j], False, True, True))
                i = j
            else:
                flush()
                if toks:
                    endseg()  # Hintergrund; am Anfang eines Segments: Aufrufoperator (PowerShell), überspringen
                i += 1
        elif c == "|":
            endseg(pipe=True)
            i += 1
            if i < n and text[i] in "|&":
                i += 1
        elif c == ">":
            if state["intok"] and not state["quoted"] and "".join(buf).isdigit():
                buf.clear()
                raw.clear()
                state["intok"] = False
            else:
                flush()
            j = i + 1
            while j < n and text[j] == ">":
                j += 1
            target = True
            if j < n and text[j] == "|":
                j += 1
            elif j + 1 < n and text[j] == "&" and (text[j + 1].isdigit() or text[j + 1] == "-"):
                j += 1
                while j < n and (text[j].isdigit() or text[j] == "-"):
                    j += 1
                target = False
            toks.append(_Tok(text[i:j], text[i:j], False, True, target))
            i = j
        elif c in "()":
            endseg()
            i += 1
        elif c == "#" and not state["intok"]:
            j = text.find("\n", i)
            i = n if j < 0 else j
        elif c == "'":
            state["intok"] = state["quoted"] = True
            raw.append(c)
            i += 1
            while i < n:
                d = text[i]
                if d == "'":
                    if ps and i + 1 < n and text[i + 1] == "'":
                        buf.append("'")
                        raw.append("''")
                        i += 2
                        continue
                    raw.append(d)
                    i += 1
                    break
                buf.append(d)
                raw.append(d)
                i += 1
        elif c == '"':
            state["intok"] = state["quoted"] = True
            raw.append(c)
            i += 1
            while i < n:
                d = text[i]
                if d == "\\" and not ps and i + 1 < n and text[i + 1] in '"\\$`\n':
                    if text[i + 1] != "\n":
                        buf.append(text[i + 1])
                    raw.append(text[i : i + 2])
                    i += 2
                    continue
                if d == "`" and ps and i + 1 < n:
                    buf.append(text[i + 1])
                    raw.append(text[i : i + 2])
                    i += 2
                    continue
                if d == '"':
                    if ps and i + 1 < n and text[i + 1] == '"':
                        buf.append('"')
                        raw.append('""')
                        i += 2
                        continue
                    raw.append(d)
                    i += 1
                    break
                buf.append(d)
                raw.append(d)
                i += 1
        elif c == "\\" and not ps:
            nxt = text[i + 1] if i + 1 < n else ""
            if nxt == "\n":
                i += 2
            elif nxt == "\r" and text[i + 2 : i + 3] == "\n":
                i += 3
            elif nxt and nxt in " \t'\"\\$`;&|<>()*?[]#~!{}":
                state["intok"] = True
                buf.append(nxt)
                raw.append(c + nxt)
                i += 2
            else:  # Backslash als Pfadtrenner behalten
                state["intok"] = True
                buf.append(c)
                raw.append(c)
                i += 1
        elif c == "`":
            if ps:
                nxt = text[i + 1] if i + 1 < n else ""
                if nxt in ("\n", "\r"):
                    i += 2
                    continue
                state["intok"] = True
                if nxt:
                    buf.append(nxt)
                    raw.append(c + nxt)
                    i += 2
                else:
                    i += 1
            else:  # Befehlsersetzung `...`
                endseg()
                i += 1
        else:
            state["intok"] = True
            buf.append(c)
            raw.append(c)
            i += 1
    endseg()
    return segs


def _prog_name(word: str) -> str:
    w = word.replace("\\", "/").rsplit("/", 1)[-1].lower()
    return w[:-4] if w.endswith(".exe") else w


def _parse_git(seg: Segment) -> None:
    args = seg.args
    dirs: list[str] = []
    i = 0
    while i < len(args):
        a = args[i]
        if a == "-C" and i + 1 < len(args):
            dirs.append(args[i + 1])
            i += 2
        elif a == "-c" and i + 1 < len(args):
            seg.git_config.append(args[i + 1])
            i += 2
        elif a in ("--git-dir", "--work-tree", "--namespace", "--super-prefix", "--config-env"):
            i += 2
        elif a.startswith("-"):
            i += 1
        else:
            break
    if dirs:
        seg.git_dir = os.path.join(*dirs)
    if i < len(args):
        seg.git_sub = args[i]
        seg.git_args = args[i + 1 :]


def _build(tokens: list[_Tok], ps: bool, depth: int, group: str = "") -> list[Segment]:
    words: list[str] = []
    raws: list[str] = []
    redirects: list[str] = []
    k = 0
    while k < len(tokens):
        t = tokens[k]
        if t.redir:
            if t.target and k + 1 < len(tokens) and not tokens[k + 1].redir:
                redirects.append(tokens[k + 1].text)
                raws.append(t.raw)
                raws.append(tokens[k + 1].raw)
                k += 2
                continue
            raws.append(t.raw)
            k += 1
            continue
        words.append(t.text)
        raws.append(t.raw)
        k += 1
    # Zuweisungen und Hüllen überspringen
    while words:
        w = words[0]
        base = _prog_name(w)
        if _ASSIGN.match(w):
            words.pop(0)
        elif base in _WRAPPERS:
            words.pop(0)
            while words and words[0].startswith("-"):
                opt = words.pop(0)
                if opt in _WRAPPER_VALUE_OPTS and words:
                    words.pop(0)
        else:
            break
    out: list[Segment] = []
    seg = Segment(text=" ".join(raws), words=list(words), redirects=redirects, group=group)
    if not words and not redirects:
        return out
    if words:
        seg.program = _prog_name(words[0])
        seg.args = words[1:]
    if seg.program == "git":
        _parse_git(seg)
    out.append(seg)
    if depth < 5 and words:
        children: list[str] = []
        child_ps = False
        prog, args = seg.program, seg.args
        if prog in _POSIX_SHELLS:
            for idx, a in enumerate(args):
                if re.fullmatch(r"-[A-Za-z]*c[A-Za-z]*", a) and idx + 1 < len(args):
                    children.append(args[idx + 1])
                    break
        elif prog in _PS_SHELLS:
            for idx, a in enumerate(args):
                al = a.lower()
                if al.startswith("-c") and "command".startswith(al[1:]) and idx + 1 < len(args):
                    children.append(" ".join(args[idx + 1 :]))
                    child_ps = True
                    break
        elif prog == "cmd":
            for idx, a in enumerate(args):
                if a.lower() in ("/c", "/k", "/s", "/r") and idx + 1 < len(args):
                    children.append(" ".join(args[idx + 1 :]))
                    child_ps = True
                    break
        elif prog == "eval" and args:
            children.append(" ".join(args))
        if children:
            seg.nested = True
        for child in children:
            out.extend(split_command(child, "powershell" if child_ps else "bash", depth + 1, group + "/"))
    # Befehlsersetzung innerhalb von Zeichenketten: $(...)
    if depth < 5:
        for w in words:
            for m in _SUBST.finditer(w):
                out.extend(split_command(m.group(1), "powershell" if ps else "bash", depth + 1, group + "/"))
    return out


def split_command(text: str, shell: str = "bash", depth: int = 0, prefix: str = "") -> list[Segment]:
    """Zerlegt Befehlstext in Segmente (Trenner ``; && || | &`` und Zeilenumbruch ausserhalb von
    Anführungszeichen). Verschachtelte Zeichenketten (``bash -c``, ``powershell -Command``, ``cmd /c``,
    ``eval``, ``$(...)``) folgen als eigene Segmente; das umschliessende Segment ist mit ``nested`` markiert."""
    ps = shell == "powershell"
    result: list[Segment] = []
    for toks, num in _scan(text, ps):
        result.extend(_build(toks, ps, depth, f"{prefix}{num}"))
    return result


# ---------------------------------------------------------------------------
# Freigegebener Aufruf eines Werkzeugs des Plugins
# ---------------------------------------------------------------------------

_PY = re.compile(r"^(?:python(?:3(?:\.\d+)?)?|pythonw|py)$")


def script_of_python_call(seg: Segment) -> str | None:
    """Skriptargument eines ``python``/``python3``/``py``-Aufrufs (nicht bei ``-c``/``-m``)."""
    if not _PY.match(seg.program):
        return None
    args = list(seg.args)
    i = 0
    if seg.program == "py":
        while i < len(args) and re.fullmatch(r"-\d(?:\.\d+)?(?:-\d+)?", args[i]):
            i += 1
    while i < len(args):
        a = args[i]
        if a in ("-W", "-X", "--check-hash-based-pycs"):
            i += 2
        elif a in ("-c", "-m") or a.startswith("-c"):
            return None
        elif a.startswith("-") and a != "-":
            i += 1
        elif a == "-":
            return None
        else:
            return a
    return None


def is_plugin_tool_call(
    segment: Segment, plugin_root: str | os.PathLike[str], name: str, cwd: str | os.PathLike[str] | None = None
) -> bool:
    """Wahr, wenn das Segment ``python``/``python3``/``py`` mit dem Skript ``<plugin_root>/tools/<name>`` aufruft."""
    script = script_of_python_call(segment)
    if script is None or not plugin_root:
        return False
    p = Path(_posixify(script))
    if not p.is_absolute():
        p = Path(cwd if cwd else os.getcwd()) / p
    target = _resolve(Path(plugin_root) / "tools" / name)
    return os.path.normcase(str(_resolve(p))) == os.path.normcase(str(target))


def plugin_call_args(segment: Segment) -> list[str]:
    """Argumente nach dem Skriptnamen eines Python-Aufrufs."""
    script = script_of_python_call(segment)
    if script is None:
        return []
    try:
        idx = segment.args.index(script)
    except ValueError:
        return []
    return segment.args[idx + 1 :]


# ---------------------------------------------------------------------------
# Secret-Dateien (Gruppe C aus HOK-07), gemeinsam für HOK-04 und HOK-07
# ---------------------------------------------------------------------------

_SECRET_PATTERNS = (
    ".env", ".env.*", "*.pem", "*.key", "*.pfx", "*.p12", "*.jks", "*.keystore",
    "id_rsa*", "id_ed25519*", "id_ecdsa*", "*.ppk", "credentials", "credentials.json",
    "secrets.*", "*.secret", "*.tfvars", ".npmrc", ".pypirc", ".netrc", ".git-credentials",
    "kubeconfig", ".kube/config", ".aws/credentials", "service-account*.json",
)
_SECRET_EXCEPTIONS = ("*.example", "*.sample", "*.template", "*.dist", "*.pub")


def secret_file_patterns() -> tuple[tuple[str, ...], tuple[str, ...]]:
    """(Muster, Ausnahmen) der Secret-Dateien; Basisname, ohne Beachtung der Gross-/Kleinschreibung."""
    return _SECRET_PATTERNS, _SECRET_EXCEPTIONS


def is_secret_file(path: str) -> bool:
    p = path.replace("\\", "/").strip().lower()
    base = p.rsplit("/", 1)[-1]
    if not base:
        return False
    if any(fnmatch.fnmatchcase(base, ex) for ex in _SECRET_EXCEPTIONS):
        return False
    for pat in _SECRET_PATTERNS:
        if "/" in pat:
            if p == pat or p.endswith("/" + pat):
                return True
        elif fnmatch.fnmatchcase(base, pat):
            return True
    return False


# ---------------------------------------------------------------------------
# Git
# ---------------------------------------------------------------------------


class GitError(Exception):
    """Git nicht aufrufbar oder Zeitüberschreitung."""


@dataclass(frozen=True)
class GitResult:
    returncode: int
    stdout: str
    stderr: str


def git(args: Sequence[str], cwd: str | os.PathLike[str], timeout: float = 5.0) -> GitResult:
    """Ruft Git mit Zeitgrenze (Vorgabe fünf Sekunden) auf."""
    if not Path(cwd).is_dir():
        raise GitError(f"Verzeichnis nicht vorhanden: {cwd}")
    env = dict(os.environ)
    env["GIT_OPTIONAL_LOCKS"] = "0"
    env["GIT_TERMINAL_PROMPT"] = "0"
    try:
        p = subprocess.run(
            ["git", "-c", "core.quotepath=off", *args],
            cwd=str(cwd),
            capture_output=True,
            timeout=timeout,
            stdin=subprocess.DEVNULL,
            env=env,
        )
    except FileNotFoundError as exc:
        raise GitError("git ist nicht aufrufbar") from exc
    except subprocess.TimeoutExpired as exc:
        raise GitError("git: Zeitüberschreitung") from exc
    except OSError as exc:
        raise GitError(f"git: {exc}") from exc
    return GitResult(p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace"))


def segment_cwd(event: Event, seg: Segment) -> str:
    """Arbeitsverzeichnis eines Git-Segments (``-C`` berücksichtigt)."""
    if seg.git_dir:
        return os.path.normpath(os.path.join(event.cwd, _posixify(seg.git_dir)))
    return event.cwd


def limit_lines(lines: list[str], maximum: int, more_label: str = "weitere") -> list[str]:
    if len(lines) <= maximum:
        return lines
    rest = len(lines) - (maximum - 1)
    return lines[: maximum - 1] + [f"... und {rest} {more_label}"]


_COMMIT_VALUE_OPTS = {"-m", "-F", "-C", "-c", "-t", "--message", "--file", "--author", "--date", "--cleanup",
                      "--reuse-message", "--reedit-message", "--template", "--fixup", "--squash", "--trailer"}


def commit_uses_all(args: list[str]) -> bool:
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--":
            break
        if a == "--all":
            return True
        if a in _COMMIT_VALUE_OPTS:
            i += 2
            continue
        if a.startswith("-") and not a.startswith("--"):
            for ch in a[1:]:
                if ch == "a":
                    return True
                if ch in "mFCctS":
                    break
        i += 1
    return False
