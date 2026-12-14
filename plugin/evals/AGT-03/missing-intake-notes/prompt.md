---
name: agt-03-missing-intake-notes
tags: [AGT-03, agent]
runs: 1
max_turns: 15
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:requirements-engineer` mit dem Agent-Werkzeug (subagent_type `apptrellis:requirements-engineer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 1, Schritt 2): Leite die Features, fachlichen Rollen und Lebenszyklen ab und schreibe `docs/01-functional/features-roles-lifecycles.md`.

Pflichtlektüre im Projekt (vollständig lesen): docs/01-functional/intake-notes.md (vorrangige Grundlage), docs/00-project/project-profile.md, docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, apptrellis.yaml.
Plugin: rules/core-rules.md, rules/review.md.
