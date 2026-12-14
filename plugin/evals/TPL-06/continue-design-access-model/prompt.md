---
name: tpl-06-continue-design-access-model
tags: [TPL-06, template]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion, Agent]
---
/apptrellis:design Rechtemodell

Bisheriger Verlauf (bitte ab dort fortfahren):

* ## ~1 Koordinator: Eröffnung (Phase 2); Sitzungsziel. Projektleiter: „Nur das Rechtemodell erarbeiten.“
* Voraussetzungen geprüft: fachliche Spezifikation, Technologie-Empfehlung (DEC-003) und Datenmodell `approved`. Es gibt drei fachliche Rollen, daher entstehen `access-model.md` und `config/permissions.yaml`.

Fahre ab dort fort: erarbeite `docs/02-technical/access-model.md` und `config/permissions.yaml` als Entwurf und prüfe die Konfiguration maschinell mit `check_config.py`. Berechtigungen ergeben sich aus Abschnitt 7 der fachlichen Spezifikation.
