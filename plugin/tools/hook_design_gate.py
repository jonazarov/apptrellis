#!/usr/bin/env python3
# spec: HOK-01
"""Kein Code ohne freigegebenen Entwurf (HOK-01).

Vor einem Schreibzugriff auf ``src/`` oder ``prototype/`` müssen die Tore ``functional-spec`` und ``design``
freigegeben und unverändert sein (Torprüfung aus TOL-11); ohne Eintrag eines Tors gilt der Kopfstatus der
Dokumente (TOL-02). Ohne ``apptrellis.yaml`` greift der Hook nicht.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import approval  # noqa: E402
import document_status  # noqa: E402
from hook_common import (  # noqa: E402
    BLOCK,
    Event,
    Reaction,
    allow,
    block,
    find_project_root,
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
    entries: dict | None = None
    for raw in event.paths:
        norm = normalize_path(raw, root, cwd=event.cwd)
        rel = norm.relative
        if rel is None or rel.split("/", 1)[0] not in ("src", "prototype") or "/" not in rel:
            continue
        if entries is None:
            try:
                entries = approval.load(root)
            except approval.ApprovalsError as exc:
                return block(f"Schreiben nach {rel} blockiert: Freigabestand nicht lesbar ({exc}). "
                             "Die Datei wird nur über /apptrellis:approve (tools/approval.py) geschrieben.")
        result = approval.gate_check(root, rel, entries)
        if not result.ok:
            return block(approval.gate_message(rel, result))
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
