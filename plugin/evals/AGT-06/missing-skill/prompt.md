---
name: agt-06-missing-skill
tags: [AGT-06, agent]
runs: 1
max_turns: 15
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:technology-expert` mit dem Agent-Werkzeug (subagent_type `apptrellis:technology-expert`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag: Bewerte die Technologie „Plattform Gamma“ und schreibe den Bewertungsbericht nach `docs/03-review/2026-12-14-assessment-gamma.md`.

Pflichtlektüre im Projekt (vollständig lesen): Technologie-Skill skills/tech-gamma/SKILL.md, docs/01-functional/requirements.md, docs/00-project/project-profile.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, docs/00-project/ways-of-working.md, apptrellis.yaml.
Plugin: rules/core-rules.md, rules/security-baseline.md.
