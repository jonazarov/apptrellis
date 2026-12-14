---
name: agt-14-tests-from-permissions
tags: [AGT-14, agent]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:tester` mit dem Agent-Werkzeug (subagent_type `apptrellis:tester`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 4 aus /apptrellis:build): Schreibe und führe Unit- und Rechtetests für den Code unter `src/` aus. Umfang laut Projektkonfiguration (Klasse T, Element tests): Grundfunktionen; Oberflächentests entfallen in diesem Auftrag (kein Browser). Test-System: lokal im Arbeitsordner (docs/00-project/project-profile.md, Abschnitt Umgebungen). Lege die Tests in `tests/test_permissions.py` (Rechtetests aus `config/permissions.yaml`) und `tests/test_booking.py` (Buchungslogik) ab und führe sie mit `python -m unittest` aus (Pfad zu src/ in den Tests setzen). Jeder Test nennt die zugehörige REQ-ID. Korrigiere keinen Code; berichte Fehlschläge.

Pflichtlektüre im Projekt (vollständig lesen): docs/01-functional/requirements.md, docs/02-technical/access-model.md, config/permissions.yaml, docs/02-technical/modules/booking.md, config/ (alle Dateien), docs/00-project/project-profile.md, docs/00-project/ways-of-working.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, apptrellis.yaml.
Nachschlagen: src/, docs/02-technical/security.md.
Plugin: rules/core-rules.md, rules/security-baseline.md. Schreibe nur in tests/.
