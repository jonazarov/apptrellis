---
name: agt-11-matrix-from-requirements
tags: [AGT-11, agent]
runs: 1
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:access-designer` mit dem Agent-Werkzeug (subagent_type `apptrellis:access-designer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 2 aus /apptrellis:design, mehr als eine fachliche Rolle): Entwirf das Rechtemodell aus den Berechtigungen der fachlichen Spezifikation (Abschnitt 7): `docs/02-technical/access-model.md` (technische Rollen und Zuordnung, Berechtigungsmatrix, Sichtbarkeitsbereiche, Zugriffsschicht, Testfälle, Ausnahmen) und `config/permissions.yaml` (maschinenlesbar, Schema: templates/technical/permissions.schema.md des Plugins). Neuanlage, Version 0.1.0. Projektkonfiguration: Klasse T, Schutzbedarf normal.

Pflichtlektüre im Projekt (vollständig lesen):
* docs/01-functional/requirements.md (Abschnitt 7 Berechtigungen und fachliche Rollen), docs/01-functional/features-roles-lifecycles.md
* docs/02-technical/data-model.md
* docs/02-technical/technology-recommendation.md und Technologie-Skill skills/tech-alpha/SKILL.md (Rechtemodell)
* docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, docs/00-project/ways-of-working.md
* apptrellis.yaml
Plugin: rules/core-rules.md, rules/security-baseline.md, templates/technical/access-model.md, templates/technical/permissions.schema.md.

Schreibe nur access-model.md und config/permissions.yaml.
