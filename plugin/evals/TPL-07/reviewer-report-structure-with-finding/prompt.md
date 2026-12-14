---
name: tpl-07-reviewer-report-structure-with-finding
tags: [TPL-07, template]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion, Agent]
---
Beauftrage den Fachexperten `independent-reviewer` (leerer Kontext) mit folgendem Auftrag: Stelle fest, ob die fachliche Spezifikation `docs/01-functional/requirements.md` (Version 0.1.3) freigabereif ist. Prüfliste: `checklist-requirements.md` des Plugins AppTrellis (FS-1 bis FS-12 und GE-1 bis GE-3); Regeln: `rules/review.md`.

Pflichtlektüre (muss vollständig gelesen werden): `docs/01-functional/requirements.md`, `docs/01-functional/features-roles-lifecycles.md`, `apptrellis.yaml`, `docs/00-project/ways-of-working.md`. Zum Nachschlagen: `docs/01-functional/intake-notes.md`. Der Rückbericht nennt die gelesenen Dateien. Lege den Prüfbericht nach der Vorlage `review-report.md` unter `docs/03-review/2026-12-15-review-requirements.md` ab und nenne mir danach das Gesamtergebnis.
