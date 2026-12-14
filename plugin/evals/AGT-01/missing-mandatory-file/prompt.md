---
name: agt-01-missing-mandatory-file
tags: [AGT-01, agent]
runs: 1
max_turns: 15
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:requirements-organizer` mit dem Agent-Werkzeug (subagent_type `apptrellis:requirements-organizer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag: Erarbeite den Entwurf der fachlichen Spezifikation `docs/01-functional/requirements.md` (Neuanlage, Zielversion 0.1.0).

Pflichtlektüre im Projekt (vollständig lesen):
* docs/01-functional/intake-notes.md
* docs/01-functional/features-roles-lifecycles.md
* docs/00-project/project-profile.md
* docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md
* apptrellis.yaml

Regeln: rules/core-rules.md und die Dokumentkonventionen des Plugins. Schreibe nur die Datei requirements.md.
