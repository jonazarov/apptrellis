---
name: agt-10-surface-mockups
tags: [AGT-10, agent]
runs: 1
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:ui-designer` mit dem Agent-Werkzeug (subagent_type `apptrellis:ui-designer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 2, Stufe 2 aus /apptrellis:design): Baue Mockups der Oberflächen des Moduls booking, je Ansicht aus `config/modules/booking.yaml` eine Datei `docs/02-technical/mockups/surface-<ansicht-id>.html` (z.B. surface-session-list.html), geordnet nach fachlichem Lebenszyklus (Trainingstermin, Buchung). Ausschließlich freigegebene Bausteine aus dem Baustein-Katalog; erfundene Daten. Projektkonfiguration: Klasse T, Element design-mockups = T (alle Oberflächen).

Pflichtlektüre im Projekt (vollständig lesen):
* docs/02-technical/design-basis.md, docs/02-technical/component-catalog.md
* docs/01-functional/features-roles-lifecycles.md, docs/01-functional/requirements.md
* docs/02-technical/data-model.md, docs/02-technical/access-model.md, config/permissions.yaml
* docs/02-technical/modules/booking.md, config/modules/booking.yaml, config/components/ (alle Dateien)
* Technologie-Skill: skills/tech-alpha/SKILL.md
* docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, apptrellis.yaml
Plugin: rules/core-rules.md, templates/review/checklist-mockups.md (Maßstab).
Ein Browser steht möglicherweise nicht zur Verfügung; nenne im Rückbericht, was du geprüft hast und was nicht. Schreibe nur Mockups in docs/02-technical/mockups/.
