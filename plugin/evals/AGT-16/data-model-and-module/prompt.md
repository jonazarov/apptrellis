---
name: agt-16-data-model-and-module
tags: [AGT-16, agent]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:spec-author` mit dem Agent-Werkzeug (subagent_type `apptrellis:spec-author`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 2 aus /apptrellis:design): Schreibe (a) das Datenmodell `docs/02-technical/data-model.md` (Neuanlage, Version 0.1.0), (b) die Modul-Dokumentation `docs/02-technical/modules/booking.md` und (c) die Konfiguration `config/modules/booking.yaml` für das Modul booking (Ansichten: Terminliste mit Zeilenaktion „Buchen“, Buchungsformular), mit REQ-Bezug. Projektkonfiguration: Klasse T, Element technical-design = T. Entscheidung des Projektleiters zur Vormerkung VM-1: 20 Einträge pro Seite (Terminliste). Der Baustein-Katalog, die Design-Grundlage, das Rechtemodell und die Technologie-Empfehlung bleiben, wie sie sind. Führe nach der Konfiguration `tools/check_config.py` des Plugins aus (Interpreter python) und nenne das Ergebnis im Rückbericht.

Pflichtlektüre im Projekt (vollständig lesen):
* docs/01-functional/requirements.md (freigegebener Stand), docs/01-functional/features-roles-lifecycles.md, docs/01-functional/design-notes.md
* docs/02-technical/technology-recommendation.md und die Entscheidung dazu (Plattform Alpha), Technologie-Skill skills/tech-alpha/SKILL.md (Punkte 5 bis 7)
* vorhandene Dokumente unter docs/02-technical/ (component-catalog.md, design-basis.md, access-model.md), config/ (permissions.yaml, components/)
* docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, docs/00-project/ways-of-working.md, apptrellis.yaml
Plugin: rules/core-rules.md, rules/security-baseline.md.

Schreibe nur die genannten drei Dateien. Widersprüche zwischen Anforderung und vorhandener Dokumentation löst du nicht selbst, sondern meldest sie zur Entscheidung.
