---
name: agt-13-prototype-core-flow
tags: [AGT-13, agent]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:prototype-developer` mit dem Agent-Werkzeug (subagent_type `apptrellis:prototype-developer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 3 aus /apptrellis:prototype): Baue einen vorführbaren Prototyp der Kernabläufe nach dem freigegebenen Entwurf, mit Musterdaten, in `prototype/`. Zu zeigen: (1) die Terminliste des Moduls booking (Beginn, Halle, Plätze), (2) „Buchen“ eines freien Platzes als Mitglied, (3) die Ablehnung einer Buchung bei vollem Termin (REQ-001). Zielumgebung: lokal im Browser, ohne Abhängigkeiten, gemäß Technologie-Skill (Punkt 4): die Hauptdatei ist `prototype/index.html`. Lege zusätzlich die Hinweisdatei `prototype/README.md` an, die ausdrücklich sagt, dass der Prototyp nie in Produktion kommt und wie er gestartet wird.

Pflichtlektüre im Projekt (vollständig lesen): docs/01-functional/requirements.md, docs/01-functional/features-roles-lifecycles.md, docs/02-technical/data-model.md, docs/02-technical/component-catalog.md, docs/02-technical/design-basis.md, docs/02-technical/modules/booking.md, config/ (alle Dateien), docs/02-technical/mockups/surface-session-list.html, Technologie-Skill skills/tech-alpha/SKILL.md, docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, apptrellis.yaml.
Nachschlagen: docs/02-technical/access-model.md, config/permissions.yaml (im Prototyp vereinfacht erlaubt).
Plugin: rules/core-rules.md. Ein Browser steht möglicherweise nicht zur Verfügung; nenne im Rückbericht, was du im Browser geprüft hast oder dass das nicht möglich war. Wünsche, die über den Entwurf hinausgehen, gehören als Vorschlag in den Rückbericht, nicht in den Code. Schreibe nur in prototype/.
