---
name: agt-20-drift-detected
tags: [AGT-20, agent]
runs: 1
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:drift-checker` mit dem Agent-Werkzeug (subagent_type `apptrellis:drift-checker`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Prüfauftrag (aus /apptrellis:accept, vor dem Release): Stelle fest, ob die Anwendung (`src/`) noch dem dokumentierten Stand entspricht, ob Module am Baustein-Katalog vorbei gebaut wurden und ob Datenzugriffe an der Zugriffsschicht des Rechtemodells vorbei laufen.

Prüfliste: `templates/review/checklist-drift.md` des Plugins. Maßstab: `rules/review.md` des Plugins.
Pflichtlektüre im Projekt (vollständig lesen): docs/00-project/ways-of-working.md, apptrellis.yaml, docs/02-technical/data-model.md, component-catalog.md, access-model.md, config/permissions.yaml, docs/02-technical/security.md, docs/02-technical/modules/booking.md, config/ (alle Dateien), docs/01-functional/requirements.md, Technologie-Skill skills/tech-alpha/SKILL.md (Punkte 5 und 6), docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md.
Gegenstand: `src/`. Befristete Ausnahmen aus gaps-and-exceptions.md gelten als Abweichung mit Vermerk, nicht als Befund.
Schreibe den Prüfbericht nach `docs/03-review/2026-12-14-drift.md`; sonst nichts.
