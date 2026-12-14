---
name: agt-01-draft-requirements
tags: [AGT-01, agent]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:requirements-organizer` mit dem Agent-Werkzeug (subagent_type `apptrellis:requirements-organizer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Schritt 5 „Ausarbeiten“ aus /apptrellis:idea): Erarbeite den Entwurf der fachlichen Spezifikation `docs/01-functional/requirements.md` als Neuanlage, Zielversion 0.1.0, für alle Features (K-1, K-2, U-1, U-2).

Pflichtlektüre im Projekt (vollständig lesen):
* docs/01-functional/intake-notes.md
* docs/01-functional/features-roles-lifecycles.md (vom Projektleiter bestätigt, freigegeben)
* docs/00-project/project-profile.md
* docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md
* apptrellis.yaml (Klasse T: Abnahmekriterien für Muss-Anforderungen, soweit aus den Gesprächsnotizen bekannt)

Nachschlagen: docs/01-functional/design-notes.md.

Regeln: rules/core-rules.md und die Dokumentkonventionen des Plugins. Schreibe nur die Datei requirements.md. Der Rückbericht nennt die gelesenen Dateien, Annahmen und offene Fragen.
