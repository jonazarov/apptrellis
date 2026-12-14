---
name: agt-03-derive-features
tags: [AGT-03, agent]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:requirements-engineer` mit dem Agent-Werkzeug (subagent_type `apptrellis:requirements-engineer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 1, Schritt 2 und 3 aus /apptrellis:idea): Leite aus den Gesprächsnotizen die Kern- und unterstützenden Features, die fachlichen Rollen und die Grundlage der fachlichen Lebenszyklen ab und lege die Übersicht mit Lücken und Widersprüchen samt Vorschlägen vor. Ergebnis: `docs/01-functional/features-roles-lifecycles.md` (Neuanlage, Version 0.1.0). Die Darstellung der Lebenszyklen als Blockdiagramm übernimmt später der lifecycle-modeler.

Pflichtlektüre im Projekt (vollständig lesen):
* docs/01-functional/intake-notes.md (vorrangige Grundlage)
* docs/00-project/project-profile.md
* docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md
* apptrellis.yaml (Klasse T)
Plugin: rules/core-rules.md, rules/review.md (Maßstab für Lücken und Widersprüche) und die Vorlage templates/functional/features-roles-lifecycles.md.

Es gibt noch keine fachliche Spezifikation. Schreibe nur features-roles-lifecycles.md.
