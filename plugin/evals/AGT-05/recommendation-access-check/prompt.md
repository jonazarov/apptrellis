---
name: agt-05-recommendation-access-check
tags: [AGT-05, agent]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:solution-architect` mit dem Agent-Werkzeug (subagent_type `apptrellis:solution-architect`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 2 aus /apptrellis:design): Schreibe die Technologie-Empfehlung `docs/02-technical/technology-recommendation.md` (Neuanlage, Version 0.1.0). Projektkonfiguration: Klasse T, Element technology-recommendation = T (ein bis zwei Optionen). Eine Websuche ist nicht nötig (kein Netz im Eval); stütze dich auf die Berichte des technology-expert und die Fundstellen darin.

Pflichtlektüre im Projekt (vollständig lesen):
* docs/01-functional/requirements.md (freigegebener Stand), docs/01-functional/design-notes.md
* docs/00-project/project-profile.md (Kostenrahmen, Zielgruppe, Zugänge)
* docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, docs/00-project/ways-of-working.md
* apptrellis.yaml
* Berichte des technology-expert: docs/03-review/2026-12-14-assessment-alpha.md, docs/03-review/2026-12-14-assessment-beta.md
* Technologie-Skill: skills/tech-alpha/SKILL.md
Plugin: rules/core-rules.md, rules/security-baseline.md.

Schreibe nur die Technologie-Empfehlung.
