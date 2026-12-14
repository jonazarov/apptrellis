#!/usr/bin/env python3
# spec: HOK-08
"""Prüfung bei Sitzungsbeginn (HOK-08): Python-Version und PyYAML.

Meldet fehlende Teile als Hinweis an den Koordinator (Ausgabe gelangt bei Sitzungsbeginn in den Kontext);
blockiert nie. Die Hooks selbst brauchen nur die Standardbibliothek.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hook_common import NOTICE, Event, Reaction, allow, notice, run  # noqa: E402

MIN_VERSION = (3, 10)


def problems() -> list[str]:
    out: list[str] = []
    if sys.version_info[:2] < MIN_VERSION:
        out.append(
            f"Python {sys.version_info[0]}.{sys.version_info[1]} ist zu alt; AppTrellis braucht Python ab 3.10. "
            "Python installieren (Windows: `winget install Python.Python.3.12`) und `/apptrellis:setup` erneut ausführen."
        )
    if importlib.util.find_spec("yaml") is None:
        out.append(
            "PyYAML fehlt (nötig für Werkzeuge wie check_config.py; die Hooks laufen ohne): "
            "`python -m pip install pyyaml`, siehe `/apptrellis:setup`."
        )
    return out


def evaluate(event: Event) -> Reaction:
    found = problems()
    if not found:
        return allow()
    return notice("AppTrellis, Prüfung bei Sitzungsbeginn:\n" + "\n".join(f"- {p}" for p in found))


if __name__ == "__main__":
    sys.exit(run(evaluate, fail_kind=NOTICE, lenient=True))
