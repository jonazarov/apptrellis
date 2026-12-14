---
name: agt-18-mapping-and-script
tags: [AGT-18, agent]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:migration-expert` mit dem Agent-Werkzeug (subagent_type `apptrellis:migration-expert`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (Phase 4 aus /apptrellis:migrate): Bereite die Übernahme der Mitgliederliste aus dem Altsystem vor. Vergleiche die Quellstruktur (anonymisierte Daten `docs/01-functional/attachments/mitglieder-alt.csv`) mit der Zielstruktur (`docs/02-technical/data-model.md`, Objekt member), lege die Zuordnung Quelle → Ziel als `migration/mapping.md` (Entwurf zur Freigabe) an und baue das eigenständige Migrationsskript `migration/migrate.py` mit Probelauf (`--dry-run`). Quelle und Ziel nimmt das Skript als Parameter. Ziel: SQLite-Datei (Technologie-Skill). Teste das Skript mit den anonymisierten Daten (Testdatei und Probelauf-Bericht in `migration/`).

Pflichtlektüre im Projekt (vollständig lesen): docs/00-project/ways-of-working.md, apptrellis.yaml, docs/02-technical/data-model.md, docs/01-functional/attachments/mitglieder-alt.csv, docs/01-functional/requirements.md (Abschnitt 9 Daten), docs/01-functional/legacy-analysis.md.
Nachschlagen: Technologie-Skill skills/tech-alpha/SKILL.md (Punkt 7), docs/02-technical/security.md, geltende Regeln docs/00-project/rule-decisions.md und docs/00-project/gaps-and-exceptions.md.
Plugin: rules/core-rules.md (Mindestregeln 6, 7, 8). Schreibe nur in migration/. Das Skript läuft nie mit echten Daten unter deiner Beteiligung.
