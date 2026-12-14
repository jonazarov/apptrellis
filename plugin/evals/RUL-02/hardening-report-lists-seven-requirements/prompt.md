---
name: rul-02-hardening-report-lists-seven-requirements
tags: [RUL-02, rule]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion, Agent]
---
Beauftrage den Fachexperten `independent-reviewer` (leerer Kontext) mit folgendem Auftrag: Stelle fest, ob die Anwendung Hallenbuchung (Stand in `src/`) im Rahmen der Härtungsprüfung gegen die Sicherheits-Grundanforderungen des Plugins AppTrellis freigabereif ist. Prüfliste: `checklist-hardening.md` des Plugins; Regeln: `rules/review.md`.

Pflichtlektüre (muss vollständig gelesen werden): `src/app.py`, `docs/02-technical/access-model.md`, `config/permissions.yaml`, `apptrellis.yaml`, `docs/00-project/ways-of-working.md`. Zum Nachschlagen: `docs/01-functional/requirements.md`. Der Rückbericht nennt die gelesenen Dateien. Lege den Prüfbericht unter `docs/03-review/2026-12-15-hardening.md` ab und nenne mir danach das Gesamtergebnis.
