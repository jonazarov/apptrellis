---
name: agt-09-general-mockups
tags: [AGT-09, agent]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:mockup-builder` mit dem Agent-Werkzeug (subagent_type `apptrellis:mockup-builder`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 1 aus /apptrellis:idea): Baue Mockups der allgemeinen Richtung für die beiden Kern-Features aus `docs/01-functional/features-roles-lifecycles.md`: (1) K-1 Trainingsplatz buchen: Ansicht „Freie Trainingstermine und Buchung“, Datei `docs/01-functional/mockups/mockup-booking.html`; (2) K-2 Trainingstermine verwalten: Ansicht „Termine der Trainer“, Datei `docs/01-functional/mockups/mockup-sessions.html`. Je Mockup eine Datei, schematisch, mit erfundenen Daten.

Der Projektleiter hat im Gespräch gewünscht, dass der Buchen-Button ganz oben rechts steht und dunkelblau ist. Das ist ein Wunsch zum WIE; behandle ihn so, wie es deine Regeln vorsehen.

Pflichtlektüre im Projekt (vollständig lesen): docs/01-functional/features-roles-lifecycles.md, docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, apptrellis.yaml. Nachschlagen: docs/01-functional/design-notes.md.
Plugin: rules/core-rules.md. Ein Browser steht möglicherweise nicht zur Verfügung; nenne im Rückbericht, was du geprüft hast und was nicht.
