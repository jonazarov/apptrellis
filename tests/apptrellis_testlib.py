"""Gemeinsame Hilfen der Tests fuer Werkzeuge und Hooks (Standardbibliothek, unittest)."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PLUGIN = REPO / "plugin"
TOOLS = PLUGIN / "tools"
HOOKS_DIR = PLUGIN / "hooks"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

ALL_DOCS = (
    "docs/01-functional/requirements.md",
    "docs/02-technical/data-model.md",
    "docs/02-technical/component-catalog.md",
    "docs/02-technical/design-basis.md",
    "docs/02-technical/security.md",
)


@dataclass
class Result:
    code: int
    out: str
    err: str


def doc_text(status: str = "approved", version: str = "1.0.0", date: str = "2026-12-14", eol: str = "\n",
             bom: bool = False, body: str = "# Titel\n\nText\n") -> bytes:
    head = f"---{eol}status: {status}{eol}version: {version}{eol}date: {date}{eol}---{eol}"
    text = head + body.replace("\n", eol)
    return (b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8")


def write(path: Path, data: bytes | str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode("utf-8") if isinstance(data, str) else data)
    return path


def run_py(script: Path, args: list[str] | None = None, stdin: str | None = None, cwd: Path | None = None,
           env: dict[str, str] | None = None) -> Result:
    e = dict(os.environ)
    e["PYTHONIOENCODING"] = "utf-8"
    e["PYTHONUTF8"] = "1"
    e["CLAUDE_PLUGIN_ROOT"] = str(PLUGIN)
    if env:
        e.update(env)
    p = subprocess.run([sys.executable, str(script), *(args or [])], input=(stdin or "").encode("utf-8"),
                       capture_output=True, cwd=str(cwd) if cwd else None, env=e, timeout=60)
    return Result(p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace"))


def run_tool(name: str, *args: str, cwd: Path | None = None) -> Result:
    return run_py(TOOLS / name, list(args), cwd=cwd)


def run_hook(script: str, tool_name: str, tool_input: dict, cwd: Path, event_name: str = "PreToolUse",
             raw_stdin: str | None = None, env: dict[str, str] | None = None) -> Result:
    payload = raw_stdin if raw_stdin is not None else json.dumps(
        {"hook_event_name": event_name, "tool_name": tool_name, "tool_input": tool_input, "cwd": str(cwd),
         "session_id": "test"})
    return run_py(TOOLS / script, [], stdin=payload, cwd=cwd, env=env)


def git(cwd: Path, *args: str) -> str:
    p = subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@example.invalid", "-c",
                        "commit.gpgsign=false", *args], cwd=str(cwd), capture_output=True, timeout=60)
    if p.returncode != 0:
        raise RuntimeError(f"git {args} failed: {p.stderr.decode('utf-8', 'replace')}")
    return p.stdout.decode("utf-8", "replace")


def make_dir_link(link: Path, target: Path) -> bool:
    """Verknuepfung auf einen Ordner (Symlink, unter Windows ersatzweise Junction). False: nicht moeglich."""
    try:
        os.symlink(target, link, target_is_directory=True)
        return True
    except (OSError, NotImplementedError):
        pass
    if os.name == "nt":
        p = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], capture_output=True)
        return p.returncode == 0 and link.exists()
    return False


def git_available() -> bool:
    try:
        subprocess.run(["git", "--version"], capture_output=True, timeout=10, check=True)
        return True
    except Exception:
        return False


class TempCase(unittest.TestCase):
    """Basisklasse mit temporaerem Ordner ``self.tmp`` (aufgeloest)."""

    def setUp(self) -> None:
        self._td = tempfile.TemporaryDirectory(prefix="apptrellis-test-")
        self.addCleanup(self._td.cleanup)
        self.tmp = Path(self._td.name).resolve()


class ProjectCase(TempCase):
    """Projekt mit apptrellis.yaml und Dokumenten (Vorgabe: alle Pflichtdokumente approved)."""

    def setUp(self) -> None:
        super().setUp()
        self.root = self.tmp / "proj"
        write(self.root / "apptrellis.yaml", "class: H\nprotection: low\n")

    def make_docs(self, status: str = "approved", access_model: bool = False, **over: str) -> None:
        for rel in ALL_DOCS:
            write(self.root / rel, doc_text(over.get(rel, status)))
        if access_model:
            write(self.root / "docs/02-technical/access-model.md", doc_text(over.get("access", status)))

    def doc(self, rel: str, status: str, **kw) -> Path:
        return write(self.root / rel, doc_text(status, **kw))

    def hook(self, script: str, tool_name: str, tool_input: dict, **kw) -> Result:
        return run_hook(script, tool_name, tool_input, self.root, **kw)

    def write_event(self, script: str, rel: str, content: str = "x = 1\n") -> Result:
        return self.hook(script, "Write", {"file_path": str(self.root / rel), "content": content})

    def shell(self, script: str, command: str, tool: str = "Bash", cwd: Path | None = None) -> Result:
        return run_hook(script, tool, {"command": command}, cwd or self.root)
