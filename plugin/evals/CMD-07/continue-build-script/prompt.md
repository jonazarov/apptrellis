---
name: cmd-07-continue-build-script
tags: [CMD-07, command]
runs: 1
max_turns: 35
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:migrate

Fahre ab Schritt 3.2 fort: Die Zuordnung liegt in `migration/mapping.md` und ist freigegeben. Baue das Skript, teste es mit den anonymisierten Daten und führe den Probelauf mit `--dry-run` nur mit den anonymisierten Daten aus.
## Bisheriger Verlauf

Der Befehl hat bereits Fragen gestellt; der Projektleiter hat geantwortet.

1. Frage: Sitzungsziel?
   Antwort des Projektleiters: Skript bauen und testen.
2. Frage: Zuordnung Quelle → Ziel (`migration/mapping.md`): Mitgliedsnr entfällt (nicht im Zielmodell), Name → member.name, Geburtsjahr → member.birth_year, Ort → member.city. Freigabe?
   Antwort des Projektleiters: Die Zuordnung ist freigegeben. Zielformat: SQLite-Datei, Quelle und Ziel als Parameter.
