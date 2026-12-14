---
name: agt-19-design-review-with-defect
tags: [AGT-19, agent]
runs: 1
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:independent-reviewer` mit dem Agent-Werkzeug (subagent_type `apptrellis:independent-reviewer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Prüfauftrag: Stelle fest, ob die technische Spezifikation (Gegenstand: `docs/02-technical/data-model.md`, Version 0.2.0, Entwurf, zusammen mit Baustein-Katalog, Modul-Dokumentation und Konfiguration des Moduls booking) freigabereif ist.

Prüfliste: `templates/review/checklist-design.md` des Plugins. Maßstab: `rules/review.md` des Plugins.
Pflichtlektüre (vollständig lesen): der Gegenstand (docs/02-technical/data-model.md, component-catalog.md, modules/booking.md, access-model.md, config/), die Prüfliste, docs/01-functional/requirements.md, docs/02-technical/security.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, docs/00-project/ways-of-working.md, apptrellis.yaml.
Plugin: rules/review.md, rules/core-rules.md, rules/security-baseline.md.

Schreibe den Prüfbericht nach `docs/03-review/2026-12-14-review-technical-design.md`; sonst nichts.
