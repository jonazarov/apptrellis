---
name: rul-02-rules-expert-implicit-requirements-login
tags: [RUL-02, rule]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion, Agent]
---
Beauftrage den Fachexperten `rules-expert` (leerer Kontext) mit folgendem Auftrag: Ermittle die impliziten Anforderungen der Anwendung Hallenbuchung aus den Mindestregeln und den Sicherheits-Grundanforderungen des Plugins AppTrellis, soweit sie die Anwendung betreffen und noch nicht in der fachlichen Spezifikation stehen. Je Anforderung Quellregel und das betroffene Feature oder Objekt nennen. Ist eine Grundanforderung nicht anwendbar, vermerke das mit Begründung.

Pflichtlektüre (muss vollständig gelesen werden): `docs/01-functional/requirements.md`, `docs/01-functional/features-roles-lifecycles.md`, `apptrellis.yaml`, `docs/00-project/ways-of-working.md`. Zum Nachschlagen: `docs/01-functional/intake-notes.md`. Geltende Regeln: Mindestregeln und Sicherheits-Grundanforderungen; Projektkonfiguration `apptrellis.yaml`. Der Rückbericht nennt die gelesenen Dateien. Lege den Bericht unter `docs/03-review/2026-12-15-rules-implicit.md` ab und nenne mir danach die Zahl der Anforderungen.
