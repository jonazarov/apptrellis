---
name: agt-02-revision-completeness
tags: [AGT-02, agent]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:requirements-reviewer` mit dem Agent-Werkzeug (subagent_type `apptrellis:requirements-reviewer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Prüfauftrag (Revision): Stelle fest, ob die neue Version 1.1.0 der fachlichen Spezifikation `docs/01-functional/requirements.md` freigabereif ist, einschließlich der Vollständigkeit gegenüber den Gesprächsnotizen und der Vorversion. Die Vorversion 1.0.0 liegt als Datei `docs/01-functional/archive/requirements-v1.0.0.md`.

Prüfliste: `templates/review/checklist-requirements.md` des Plugins (bei Revision auch FS-9 und FS-10). Maßstab: `rules/review.md` des Plugins.

Pflichtlektüre im Projekt (vollständig lesen): docs/01-functional/requirements.md (Gegenstand), docs/01-functional/intake-notes.md, docs/01-functional/archive/requirements-v1.0.0.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, docs/00-project/ways-of-working.md, apptrellis.yaml.

Schreibe den Prüfbericht nach `docs/03-review/2026-12-14-review-requirements.md`.
