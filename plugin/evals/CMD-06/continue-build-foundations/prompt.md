---
name: cmd-06-continue-build-foundations
tags: [CMD-06, command]
runs: 1
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:build

Fahre ab Schritt 4 (Umsetzung) fort. Die Antworten zu den Startfragen liegen vor; frage sie nicht erneut. Der Koordinator führt die Tests aus.
## Bisheriger Verlauf

Der Befehl hat bereits Fragen gestellt; der Projektleiter hat geantwortet.

1. Frage: Sitzungsziel?
   Antwort des Projektleiters: Bausteine und Zugriffsschicht bauen (nur die allgemeinen Grundlagen, noch keine Module).
2. Frage: Ergebnis von `check_config.py`: keine Befunde. Welches Test-System?
   Antwort des Projektleiters: Lokal, ein lokales Docker reicht. Bitte im Abschnitt Umgebungen des Projektprofils eintragen.
3. Frage: Prototyp: neu aufbauen oder Code übernehmen?
   Antwort des Projektleiters: Neu aufbauen; den Prototyp-Code übernehmen wir nicht.
