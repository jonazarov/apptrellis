---
name: agt-21-new-requirement-in-variant-h
tags: [AGT-21, agent]
runs: 1
max_turns: 15
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:change-classifier` mit dem Agent-Werkzeug (subagent_type `apptrellis:change-classifier`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 6 aus /apptrellis:change): Stufe den erfassten Change `CHG-002` (Wortlaut in `docs/00-project/changes.md`) ein und nenne den Einstieg. Schreibe den Bericht nach `docs/03-review/2026-12-14-classification-CHG-002.md`. Der Stand der Dokumentation ist freigegeben (Phase 5 erreicht). Das Projekt ist ein Hobby-Projekt (Variante H).

Pflichtlektüre im Projekt (vollständig lesen): docs/00-project/ways-of-working.md, apptrellis.yaml (Element operations; Klasse H), docs/00-project/changes.md (CHG-002), docs/02-technical/data-model.md, component-catalog.md, access-model.md, security.md, docs/02-technical/modules/booking.md.
Nachschlagen: docs/01-functional/requirements.md, docs/00-project/gaps-and-exceptions.md, docs/00-project/rule-decisions.md.
Plugin: rules/core-rules.md. Schreibe nur den Bericht; entscheide nichts.
