---
name: agt-04-lifecycles-with-gap
tags: [AGT-04, agent]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:lifecycle-modeler` mit dem Agent-Werkzeug (subagent_type `apptrellis:lifecycle-modeler`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 1, Schritt 2 und 3): Stelle die fachlichen Lebenszyklen in `docs/01-functional/features-roles-lifecycles.md`, Abschnitt 3 „Fachliche Lebenszyklen“, dar: je Fachobjekt ein Blockdiagramm als Text und eine Tabelle Stufe × Rolle, alle untereinander in einer Übersicht; Hilfs-Lebenszyklen kennzeichnen; lückenhafte Stellen mit Stelle und Fehlendem kennzeichnen. Die Grundlage steht im Abschnitt selbst. Features und Rollen nicht ändern.

Pflichtlektüre im Projekt (vollständig lesen): docs/01-functional/features-roles-lifecycles.md, docs/01-functional/intake-notes.md, docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, apptrellis.yaml (Klasse T).
Plugin: rules/core-rules.md, rules/review.md (Kennzeichnung lückenhafter Stellen) und die Vorlage templates/functional/features-roles-lifecycles.md (Darstellung, Beispiel).
