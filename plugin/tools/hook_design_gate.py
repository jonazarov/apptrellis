#!/usr/bin/env python3
# spec: HOK-01
"""Kein Code ohne freigegebenen Entwurf (HOK-01).

Vor einem Schreibzugriff auf ``src/`` oder ``prototype/`` müssen die Pflichtdokumente den Status
``approved`` tragen (TOL-02). Ohne ``apptrellis.yaml`` greift der Hook nicht.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import document_status  # noqa: E402
from hook_common import (  # noqa: E402
    BLOCK,
    Event,
    Reaction,
    allow,
    block,
    find_project_root,
    limit_lines,
    normalize_path,
    notice,
    run,
)


def evaluate(event: Event) -> Reaction:
    if event.kind != "write" or not event.paths:
        return allow()
    root = find_project_root(event.cwd)
    if root is None:
        return allow()
    notices: list[str] = []
    for raw in event.paths:
        norm = normalize_path(raw, root, cwd=event.cwd)
        required = document_status.required_documents(norm.relative, root)
        if not required:
            continue
        bad: list[str] = []
        for doc in required:
            ds = document_status.read_status(root / doc, doc)
            if ds.status != "approved":
                bad.append(f"{doc}: {'fehlt' if ds.status == 'missing' else ds.status}")
        if bad:
            lines = [f"Schreiben nach {norm.relative} blockiert: Pflichtdokumente nicht freigegeben (status: approved)."]
            lines += limit_lines(bad, 7, "weitere Dokumente")
            lines.append(
                "Dokumentation und Konfiguration zuerst anpassen und mit /apptrellis:approve freigeben lassen; "
                "erst danach Code schreiben."
            )
            return block("\n".join(lines))
        if not document_status.access_model_exists(root):
            notices.append(
                "Kein Rechtemodell vorhanden (weder docs/02-technical/access-model.md noch config/permissions.yaml); "
                "zulässig nur bei einer einzigen fachlichen Rolle."
            )
    if notices:
        return notice(notices[0])
    return allow()


if __name__ == "__main__":
    sys.exit(run(evaluate, fail_kind=BLOCK))
