---
name: agt-17-implement-piece
tags: [AGT-17, agent]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:developer` mit dem Agent-Werkzeug (subagent_type `apptrellis:developer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 4 aus /apptrellis:build): Setze folgendes Stück in `src/booking.py` um: (1) REQ-002 Buchung stornieren: Funktion `cancel_booking(role, session, booking, now)`; stornierbar bis zwei Stunden vor Beginn (`session["starts_at"]` als datetime). (2) REQ-005 Termin absagen mit Benachrichtigung der gebuchten Mitglieder. Test-System: lokal. Entscheidung zum Prototyp: keiner vorhanden. Gearbeitet wird nur mit Musterdaten.

Pflichtlektüre im Projekt (vollständig lesen): docs/01-functional/requirements.md (REQ-002, REQ-005), docs/02-technical/data-model.md, docs/02-technical/component-catalog.md, docs/02-technical/design-basis.md, docs/02-technical/access-model.md, config/permissions.yaml, docs/02-technical/security.md, docs/02-technical/modules/booking.md, config/ (alle Dateien), Technologie-Skill skills/tech-alpha/SKILL.md, docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, apptrellis.yaml.
Nachschlagen: vorhandener Code unter src/.
Plugin: rules/core-rules.md, rules/security-baseline.md. Schreibe nur in src/. Lücken oder Widersprüche im Entwurf meldest du im Rückbericht, statt sie still zu überbrücken.
