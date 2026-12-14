---
name: agt-08-basis-after-choice
tags: [AGT-08, agent]
runs: 1
max_turns: 15
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:design-advisor` mit dem Agent-Werkzeug (subagent_type `apptrellis:design-advisor`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Rückauftrag (Fortsetzung, Phase 1): Der Projektleiter hat die Richtung B („Klar und hell“, `docs/01-functional/mockups/direction-b.html`) gewählt. Schreibe jetzt die Design-Grundlage `docs/02-technical/design-basis.md` (Version 0.1.0): Farben, Schrift, Abstände der gewählten Richtung, so dass der Baustein-Katalog darauf verweisen kann. Die Mockups änderst du nicht.

Pflichtlektüre im Projekt (vollständig lesen): docs/01-functional/mockups/direction-b.html, docs/00-project/project-profile.md, docs/01-functional/features-roles-lifecycles.md, docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, apptrellis.yaml.
Plugin: rules/core-rules.md, templates/technical/design-basis.md.
