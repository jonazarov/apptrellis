---
name: agt-07-implicit-requirements
tags: [AGT-07, agent]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:rules-expert` mit dem Agent-Werkzeug (subagent_type `apptrellis:rules-expert`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (aus /apptrellis:idea, Ausarbeiten): Ermittle die impliziten Anforderungen für die fachliche Spezifikation (Stand laut `docs/01-functional/requirements.md`, freigegebene Version 1.0.0, und `docs/01-functional/features-roles-lifecycles.md`). Es ist kein Regelwerk zugeschaltet. Schreibe die Liste als Bericht nach `docs/03-review/2026-12-14-rules.md`. Die Spezifikation selbst änderst du nicht.

Pflichtlektüre (vollständig lesen):
* Plugin: rules/core-rules.md, rules/security-baseline.md, rules/review.md, rules/process-elements.yaml
* docs/00-project/project-profile.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, docs/00-project/ways-of-working.md
* docs/01-functional/requirements.md, docs/01-functional/features-roles-lifecycles.md
* apptrellis.yaml (Klasse T, Schutzbedarf normal)
