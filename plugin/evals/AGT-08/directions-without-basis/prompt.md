---
name: agt-08-directions-without-basis
tags: [AGT-08, agent]
runs: 1
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:design-advisor` mit dem Agent-Werkzeug (subagent_type `apptrellis:design-advisor`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 1, Gestaltungsvorschläge aus /apptrellis:idea): Es ist kein Regelwerk zugeschaltet. Lege Gestaltungsrichtungen als Mockups vor; Anzahl laut Projektkonfiguration (Klasse T, Element design-directions = T). Je Richtung eine HTML-Datei: `docs/01-functional/mockups/direction-a.html`, `direction-b.html` und, falls du eine dritte erkennbar andere Richtung für sinnvoll hältst, `direction-c.html`. Der Projektleiter hat noch nichts gewählt; schreibe daher noch keine Design-Grundlage.

Pflichtlektüre im Projekt (vollständig lesen): docs/00-project/project-profile.md, docs/01-functional/features-roles-lifecycles.md, docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, apptrellis.yaml.
Plugin: rules/core-rules.md, templates/technical/design-basis.md.
Ein Browser steht möglicherweise nicht zur Verfügung; nenne im Rückbericht, was du geprüft hast und was nicht.
