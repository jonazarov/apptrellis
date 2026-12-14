#!/usr/bin/env python3
# spec: HOK-06
"""Meldung neuer Abhängigkeiten (HOK-06). Der Hook blockiert nie, er meldet nur."""
from __future__ import annotations

import fnmatch
import json
import re
import sys
from pathlib import Path

try:  # ab Python 3.11
    import tomllib  # type: ignore[import-not-found]
except ImportError:  # pragma: no cover
    tomllib = None  # type: ignore[assignment]

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hook_common import (  # noqa: E402
    NOTICE,
    Event,
    Reaction,
    Segment,
    allow,
    apply_edits,
    find_project_root,
    normalize_path,
    notice,
    run,
    split_command,
)

DEPENDENCY_FILES = (
    "package.json", "package-lock.json", "npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml",
    "requirements*.txt", "constraints*.txt", "pyproject.toml", "Pipfile", "Pipfile.lock", "poetry.lock",
    "uv.lock", "setup.cfg", "pom.xml", "build.gradle", "build.gradle.kts", "go.mod", "go.sum",
    "Cargo.toml", "Cargo.lock", "Gemfile", "Gemfile.lock", "composer.json", "composer.lock", "*.csproj",
    "packages.config", "Directory.Packages.props", "Dockerfile*", "*.nuspec",
)
LOCK_FILES = (
    "package-lock.json", "npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml", "Pipfile.lock", "poetry.lock",
    "uv.lock", "go.sum", "Cargo.lock", "Gemfile.lock", "composer.lock",
)
IGNORED_DIRS = {"node_modules", ".venv", "vendor"}
SENTENCE = (
    "Neue Abhängigkeiten prüft ein Mensch (existiert das Paket, wird es gepflegt?). "
    "`/apptrellis:approve` führt sie in der Freigabevorlage gesondert auf."
)


class ParseError(Exception):
    pass


Deps = dict[str, str | None]


def _matches(name: str, patterns: tuple[str, ...]) -> bool:
    n = name.lower()
    return any(fnmatch.fnmatchcase(n, p.lower()) for p in patterns)


def is_dependency_file(rel: str) -> bool:
    parts = rel.split("/")
    if parts[0] == "raw" or any(p in IGNORED_DIRS for p in parts[:-1]):
        return False
    return _matches(parts[-1], DEPENDENCY_FILES)


# ---------------------------------------------------------------------------
# Formate
# ---------------------------------------------------------------------------


def _pep508(spec: str) -> tuple[str, str | None] | None:
    spec = spec.split(";", 1)[0].strip()
    m = re.match(r"^([A-Za-z0-9][A-Za-z0-9._-]*)\s*(\[[^\]]*\])?\s*(.*)$", spec)
    if not m:
        return None
    rest = m.group(3).strip().strip("()")
    return m.group(1), rest or None


def _json_deps(text: str, sections: tuple[str, ...]) -> Deps:
    try:
        data = json.loads(text.lstrip("﻿"))
    except ValueError as exc:
        raise ParseError(str(exc)) from exc
    if not isinstance(data, dict):
        raise ParseError("kein Objekt")
    out: Deps = {}
    for s in sections:
        block = data.get(s)
        if isinstance(block, dict):
            for k, v in block.items():
                out[str(k)] = str(v) if v is not None else None
    return out


def _toml_loads(text: str) -> dict:
    if tomllib is None:
        raise ParseError("tomllib nicht verfügbar")
    try:
        return tomllib.loads(text.lstrip("﻿"))
    except Exception as exc:
        raise ParseError(str(exc)) from exc


def _toml_table_deps(table: object, out: Deps) -> None:
    if not isinstance(table, dict):
        return
    for k, v in table.items():
        if k.lower() == "python":
            continue
        if isinstance(v, str):
            out[k] = v
        elif isinstance(v, dict):
            ver = v.get("version")
            out[k] = str(ver) if ver is not None else None
        else:
            out[k] = None


def _pyproject_fallback(text: str) -> Deps:
    """Zeilenweises Lesen für Python < 3.11."""
    out: Deps = {}
    section = ""
    in_array = False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("["):
            section = s.strip("[] ").lower()
            in_array = False
            continue
        if in_array:
            for q in re.findall(r"[\"']([^\"']+)[\"']", s):
                p = _pep508(q)
                if p:
                    out[p[0]] = p[1]
            if "]" in s:
                in_array = False
            continue
        m = re.match(r"^(dependencies|requires|[\w-]+)\s*=\s*\[(.*)$", s)
        if m and (m.group(1) in ("dependencies", "requires") or "optional-dependencies" in section or "group" in section):
            rest = m.group(2)
            for q in re.findall(r"[\"']([^\"']+)[\"']", rest):
                p = _pep508(q)
                if p:
                    out[p[0]] = p[1]
            in_array = "]" not in rest
            continue
        if "dependencies" in section and not section.startswith("project"):
            m = re.match(r"^([A-Za-z0-9_.-]+)\s*=\s*[\"']([^\"']*)[\"']", s)
            if m and m.group(1).lower() != "python":
                out[m.group(1)] = m.group(2)
    return out


def _pyproject(text: str) -> Deps:
    if tomllib is None:
        return _pyproject_fallback(text)
    data = _toml_loads(text)
    out: Deps = {}
    proj = data.get("project", {})
    for spec in proj.get("dependencies", []) or []:
        p = _pep508(str(spec))
        if p:
            out[p[0]] = p[1]
    for specs in (proj.get("optional-dependencies", {}) or {}).values():
        for spec in specs:
            p = _pep508(str(spec))
            if p:
                out[p[0]] = p[1]
    for specs in (data.get("dependency-groups", {}) or {}).values():
        for spec in specs:
            if isinstance(spec, str):
                p = _pep508(spec)
                if p:
                    out[p[0]] = p[1]
    for spec in (data.get("build-system", {}) or {}).get("requires", []) or []:
        p = _pep508(str(spec))
        if p:
            out[p[0]] = p[1]
    poetry = (data.get("tool", {}) or {}).get("poetry", {}) or {}
    _toml_table_deps(poetry.get("dependencies"), out)
    _toml_table_deps(poetry.get("dev-dependencies"), out)
    for grp in (poetry.get("group", {}) or {}).values():
        if isinstance(grp, dict):
            _toml_table_deps(grp.get("dependencies"), out)
    return out


def _cargo(text: str) -> Deps:
    if tomllib is None:
        out: Deps = {}
        section = ""
        for line in text.splitlines():
            s = line.strip()
            if s.startswith("["):
                section = s.strip("[] ").lower()
                continue
            if section.endswith("dependencies"):
                m = re.match(r"^([A-Za-z0-9_-]+)\s*=\s*(?:\"([^\"]*)\"|\{.*?version\s*=\s*\"([^\"]*)\".*\})", s)
                if m:
                    out[m.group(1)] = m.group(2) or m.group(3)
                elif re.match(r"^([A-Za-z0-9_-]+)\s*=", s):
                    out[s.split("=")[0].strip()] = None
        return out
    data = _toml_loads(text)
    out = {}
    for key in ("dependencies", "dev-dependencies", "build-dependencies"):
        _toml_table_deps(data.get(key), out)
    for tgt in (data.get("target", {}) or {}).values():
        if isinstance(tgt, dict):
            for key in ("dependencies", "dev-dependencies", "build-dependencies"):
                _toml_table_deps(tgt.get(key), out)
    return out


def _requirements(text: str) -> Deps:
    out: Deps = {}
    for line in text.lstrip("﻿").splitlines():
        s = line.split(" #", 1)[0].strip()
        if not s or s.startswith(("#", "-")):
            continue
        if "://" in s and "#egg=" in s:
            out[s.split("#egg=", 1)[1]] = s
            continue
        p = _pep508(s)
        if p:
            out[p[0]] = p[1]
    return out


def _pipfile(text: str) -> Deps:
    out: Deps = {}
    section = ""
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("["):
            section = s.strip("[] ").lower()
            continue
        if section in ("packages", "dev-packages"):
            m = re.match(r"^([A-Za-z0-9_.-]+)\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|\{.*?version\s*=\s*\"([^\"]*)\".*\}|(.*))", s)
            if m and s:
                out[m.group(1)] = m.group(2) or m.group(3) or m.group(4) or None
    return out


def _gomod(text: str) -> Deps:
    out: Deps = {}
    in_block = False
    for line in text.splitlines():
        s = line.split("//", 1)[0].strip()
        if s.startswith("require ("):
            in_block = True
            continue
        if in_block and s == ")":
            in_block = False
            continue
        m = re.match(r"^(?:require\s+)?([\w./~-]+)\s+(v[\w.+-]+)", s)
        if m and (in_block or s.startswith("require")):
            out[m.group(1)] = m.group(2)
    return out


def _gemfile(text: str) -> Deps:
    out: Deps = {}
    for m in re.finditer(r"^\s*gem\s+['\"]([^'\"]+)['\"](?:\s*,\s*['\"]([^'\"]+)['\"])?", text, re.M):
        out[m.group(1)] = m.group(2)
    return out


def _pom(text: str) -> Deps:
    out: Deps = {}
    for block in re.findall(r"<dependency>(.*?)</dependency>", text, re.S):
        g = re.search(r"<groupId>\s*([^<]+?)\s*</groupId>", block)
        a = re.search(r"<artifactId>\s*([^<]+?)\s*</artifactId>", block)
        v = re.search(r"<version>\s*([^<]+?)\s*</version>", block)
        if a:
            out[f"{g.group(1)}:{a.group(1)}" if g else a.group(1)] = v.group(1) if v else None
    return out


def _nuget(text: str) -> Deps:
    out: Deps = {}
    for tag in re.findall(r"<(?:PackageReference|PackageVersion|package|dependency)\b[^>]*>", text, re.I):
        ident = re.search(r"\b(?:Include|Update|id)\s*=\s*\"([^\"]+)\"", tag, re.I)
        ver = re.search(r"\b[Vv]ersion\s*=\s*\"([^\"]+)\"", tag)
        if ident:
            out[ident.group(1)] = ver.group(1) if ver else None
    return out


def _gradle(text: str) -> Deps:
    out: Deps = {}
    for m in re.finditer(
        r"\b(?:implementation|api|compileOnly|runtimeOnly|testImplementation|testRuntimeOnly|classpath|kapt|annotationProcessor)"
        r"\s*\(?\s*['\"]([^'\":]+):([^'\":]+)(?::([^'\"]+))?['\"]",
        text,
    ):
        out[f"{m.group(1)}:{m.group(2)}"] = m.group(3)
    return out


def _dockerfile(text: str) -> Deps:
    out: Deps = {}
    for line in text.replace("\\\r\n", " ").replace("\\\n", " ").splitlines():
        s = line.strip()
        m = re.match(r"^FROM\s+(?:--platform=\S+\s+)?(\S+)", s, re.I)
        if m and m.group(1).lower() != "scratch":
            image = m.group(1)
            if "@" in image:
                name, ver = image.split("@", 1)
            elif ":" in image.rsplit("/", 1)[-1]:
                name, ver = image.rsplit(":", 1)
            else:
                name, ver = image, None
            out[f"FROM {name}"] = ver
            continue
        if re.match(r"^RUN\b", s, re.I):
            for seg in split_command(s[3:].strip()):
                for name, ver in _install_packages(seg):
                    out[f"RUN {name}"] = ver
    return out


def _nuspec(text: str) -> Deps:
    return _nuget(text)


def _setup_cfg(text: str) -> Deps:
    out: Deps = {}
    key = None
    for line in text.splitlines():
        if re.match(r"^\s*(install_requires|setup_requires|tests_require|[\w-]+)\s*=", line) and not line.startswith((" ", "\t")):
            key = line.split("=")[0].strip()
            rest = line.split("=", 1)[1].strip()
            if key in ("install_requires", "setup_requires", "tests_require") and rest:
                p = _pep508(rest)
                if p:
                    out[p[0]] = p[1]
            continue
        if key in ("install_requires", "setup_requires", "tests_require") and line.startswith((" ", "\t")) and line.strip():
            p = _pep508(line.strip())
            if p:
                out[p[0]] = p[1]
        elif not line.startswith((" ", "\t")):
            key = None
    return out


def extract_deps(filename: str, text: str) -> Deps | None:
    """Abhängigkeiten (Name -> Version) oder ``None`` bei Lockdateien. Wirft ParseError."""
    n = filename.lower()
    if _matches(n, LOCK_FILES):
        return None
    if n == "package.json":
        return _json_deps(text, ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"))
    if n == "composer.json":
        return _json_deps(text, ("require", "require-dev"))
    if n == "pyproject.toml":
        return _pyproject(text)
    if n == "cargo.toml":
        return _cargo(text)
    if fnmatch.fnmatchcase(n, "requirements*.txt") or fnmatch.fnmatchcase(n, "constraints*.txt"):
        return _requirements(text)
    if n == "pipfile":
        return _pipfile(text)
    if n == "go.mod":
        return _gomod(text)
    if n == "gemfile":
        return _gemfile(text)
    if n == "pom.xml":
        return _pom(text)
    if n.endswith(".csproj") or n in ("packages.config", "directory.packages.props"):
        return _nuget(text)
    if n.startswith("build.gradle"):
        return _gradle(text)
    if n.startswith("dockerfile"):
        return _dockerfile(text)
    if n.endswith(".nuspec"):
        return _nuspec(text)
    if n == "setup.cfg":
        return _setup_cfg(text)
    raise ParseError("Format nicht unterstützt")


# ---------------------------------------------------------------------------
# Festschreibung der Version
# ---------------------------------------------------------------------------

_EXACT = re.compile(r"^=?=?\s*v?\d+(?:\.\d+)*(?:[-+.][\w.+-]+)?$")


def is_pinned(name: str, version: str | None, filename: str = "") -> bool:
    v = (version or "").strip()
    if not v or v in ("*", "latest"):
        return False
    low = filename.lower()
    if name.startswith(("FROM ", "RUN ")) or low == "go.mod" or v.startswith("${"):
        return True
    if "://" in v or v.startswith(("file:", "link:", "workspace:", "git+", "github:", "sha256:")):
        return True
    if low == "cargo.toml":
        return v.startswith("=")
    if v.startswith("==") and "*" not in v and "," not in v:
        return True
    if re.search(r"[\^~<>*|,]|\bx\b|\s-\s", v):
        return False
    if re.fullmatch(r"\[[\w.+-]+\]", v):  # NuGet/Maven: exakte Version
        return True
    return bool(_EXACT.match(v))


# ---------------------------------------------------------------------------
# Paketinstallationen im Befehl
# ---------------------------------------------------------------------------

_PIP_VALUE_OPTS = {
    "-r", "--requirement", "-e", "--editable", "-c", "--constraint", "-i", "--index-url", "--extra-index-url",
    "-f", "--find-links", "-t", "--target", "--prefix", "--root", "--python", "--registry", "-w", "--workspace",
    "--platform", "--python-version", "--implementation", "--abi", "--cache-dir", "--proxy", "--source", "--version",
    "--scope", "--id", "--manifest",
}


def _non_options(args: list[str], skip_values: set[str] = _PIP_VALUE_OPTS) -> list[str]:
    out: list[str] = []
    i = 0
    while i < len(args):
        a = args[i]
        if a in skip_values:
            i += 2
            continue
        if a.startswith("-") or a.startswith("/"):
            i += 1
            continue
        out.append(a)
        i += 1
    return out


def _is_local(p: str) -> bool:
    return p in (".", "..") or p.startswith(("./", "../", "/", "~", ".\\", "..\\")) or re.match(r"^[A-Za-z]:[\\/]", p) is not None


def _split_pkg(arg: str) -> tuple[str, str | None]:
    m = re.match(r"^(@?[\w.\-]+(?:/[\w.\-]+)*)(?:\[[^\]]*\])?(===|==|~=|>=|<=|!=|>|<|=|@)(.*)$", arg)
    if m:
        name, op, rest = m.groups()
        if op in ("==", "===", "@", "="):
            return name, rest or None
        return name, op + rest
    return arg, None


def _install_packages(seg: Segment) -> list[tuple[str, str | None]]:
    prog, args = seg.program, list(seg.args)
    names: list[str] = []
    pip_args: list[str] | None = None
    if prog in ("pip", "pip3"):
        pip_args = args
    elif re.fullmatch(r"python[\d.]*|py", prog) and args[:2] == ["-m", "pip"]:
        pip_args = args[2:]
    if pip_args is not None:
        if pip_args and pip_args[0] == "install":
            names = [x for x in _non_options(pip_args[1:]) if not _is_local(x)]
    elif prog == "uv":
        if args[:1] == ["add"]:
            names = [x for x in _non_options(args[1:]) if not _is_local(x)]
        elif args[:2] == ["pip", "install"]:
            names = [x for x in _non_options(args[2:]) if not _is_local(x)]
    elif prog == "poetry" and args[:1] == ["add"]:
        names = [x for x in _non_options(args[1:]) if not _is_local(x)]
    elif prog in ("npm", "pnpm", "yarn", "bun"):
        if args[:1] and args[0] in ("install", "i", "add"):
            names = [x for x in _non_options(args[1:]) if not _is_local(x)]
        elif prog == "yarn" and args[:1] == ["add"]:
            names = [x for x in _non_options(args[1:]) if not _is_local(x)]
    elif prog == "go" and args[:1] == ["get"]:
        names = _non_options(args[1:])
    elif prog == "cargo" and args[:1] == ["add"]:
        names = _non_options(args[1:])
    elif prog == "dotnet" and args[:1] == ["add"] and "package" in args:
        names = _non_options(args[args.index("package") + 1 :], {"-v", "--version", "-s", "--source", "-f", "--framework"})
    elif prog == "composer" and args[:1] == ["require"]:
        names = _non_options(args[1:])
    elif prog == "gem" and args[:1] == ["install"]:
        names = _non_options(args[1:], {"-v", "--version"})
    elif prog in ("install-module", "install-package"):
        low = [a.lower() for a in args]
        if "-name" in low and low.index("-name") + 1 < len(args):
            names = [args[low.index("-name") + 1]]
        else:
            names = [x for x in args if not x.startswith("-")][:1]
    elif prog == "winget" and args[:1] == ["install"]:
        low = [a.lower() for a in args]
        if "--id" in low and low.index("--id") + 1 < len(args):
            names = [args[low.index("--id") + 1]]
        else:
            names = _non_options(args[1:])[:1]
    elif prog in ("apt-get", "apt", "apk", "yum", "dnf", "brew"):
        if args[:1] and args[0] in ("install", "add"):
            names = _non_options(args[1:])
    return [_split_pkg(n) for n in names]


# ---------------------------------------------------------------------------
# Auswertung
# ---------------------------------------------------------------------------


def _fmt_dep(name: str, ver: str | None) -> str:
    if ver and ver.startswith("=="):
        ver = ver.lstrip("=")
    return f"{name} {ver}" if ver else name


def diff_message(rel: str, filename: str, before: str | None, after: str) -> str | None:
    """Meldungstext für die Änderung oder ``None`` (keine Meldung)."""
    head = f"Abhängigkeitsdatei geändert: {rel}"
    try:
        new = extract_deps(filename, after)
        old = extract_deps(filename, before) if before is not None else ({} if new is not None else None)
    except ParseError:
        return f"{head}; Namen nicht ermittelbar. {SENTENCE}"
    if new is None:  # Lockdatei
        if before is not None and before == after:
            return None
        return f"{head} (Lockdatei, ohne Namen). {SENTENCE}"
    old = old or {}
    added = {k: v for k, v in new.items() if k not in old}
    removed = {k: v for k, v in old.items() if k not in new}
    changed = {k: (old[k], v) for k, v in new.items() if k in old and old[k] != v}
    if not (added or removed or changed):
        return None
    lines = [head]
    if added:
        lines.append("Neu: " + "; ".join(_fmt_dep(k, v) for k, v in added.items()))
    if removed:
        lines.append("Entfernt: " + "; ".join(_fmt_dep(k, v) for k, v in removed.items()))
    if changed:
        lines.append("Version geändert: " + "; ".join(f"{k} {a or '-'} -> {b or '-'}" for k, (a, b) in changed.items()))
    unpinned = [k for k, v in {**added, **{k: b for k, (_, b) in changed.items()}}.items() if not is_pinned(k, v, filename)]
    if unpinned:
        lines.append("Version nicht festgeschrieben: " + ", ".join(unpinned))
    lines.append(SENTENCE)
    return "\n".join(lines)


def _check_write(event: Event, root: Path) -> list[str]:
    messages: list[str] = []
    for raw in event.paths:
        norm = normalize_path(raw, root, cwd=event.cwd)
        rel = norm.relative
        if rel is None or not is_dependency_file(rel):
            continue
        filename = rel.split("/")[-1]
        before: str | None = None
        try:
            if norm.absolute.is_file():
                before = norm.absolute.read_bytes().decode("utf-8", "replace")
        except OSError:
            messages.append(f"Abhängigkeitsdatei geändert: {rel}; Namen nicht ermittelbar. {SENTENCE}")
            continue
        if event.content is not None:
            after: str | None = event.content
        elif event.edits:
            after = apply_edits(before, event) if before is not None else None
        else:
            after = None
        if after is None:
            messages.append(f"Abhängigkeitsdatei geändert: {rel}; Namen nicht ermittelbar. {SENTENCE}")
            continue
        msg = diff_message(rel, filename, before, after)
        if msg:
            messages.append(msg)
    return messages


def _check_shell(event: Event) -> list[str]:
    lines: list[str] = []
    for seg in split_command(event.command or "", event.shell):
        if seg.nested:
            continue
        pkgs = _install_packages(seg)
        if pkgs:
            parts = []
            for name, ver in pkgs:
                label = _fmt_dep(name, ver)
                if not is_pinned(name, ver):
                    label += " (Version nicht festgeschrieben)"
                parts.append(label)
            lines.append("Paketinstallation: " + ", ".join(parts))
    if lines:
        lines.append(SENTENCE)
    return lines


def evaluate(event: Event) -> Reaction:
    if event.kind not in ("write", "shell"):
        return allow()
    root = find_project_root(event.cwd)
    if root is None:
        return allow()
    if event.kind == "write":
        msgs = _check_write(event, root)
        return notice("\n".join(msgs)) if msgs else allow()
    lines = _check_shell(event)
    return notice("\n".join(lines)) if lines else allow()


if __name__ == "__main__":
    sys.exit(run(evaluate, fail_kind=NOTICE))
