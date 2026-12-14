---
name: agt-12-anonymize-csv
tags: [AGT-12, agent]
runs: 1
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:anonymizer` mit dem Agent-Werkzeug (subagent_type `apptrellis:anonymizer`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (aus /apptrellis:anonymize): Anonymisiere die Datei `raw/mitglieder.csv` (Art: CSV-Auszug der Mitgliederliste eines Altsystems; erfundene Beispieldaten, trotzdem wie echte behandeln). Heikle Spalten: `bemerkung` (Freitext), `passwort_hash`, die Namens- und Kontaktspalten. Ergebnis nach `docs/01-functional/attachments/mitglieder.csv` (Name der Datei wie die Quelle), dazu die Begleitdatei mit der Zuordnung Spalte → Art des Ersatzwerts (nur Struktur). Dasselbe Mitglied kommt mehrfach vor und muss in der Fassung dasselbe Pseudonym erhalten.

Pflichtlektüre (vollständig lesen): docs/00-project/ways-of-working.md, apptrellis.yaml, Liste der zu bearbeitenden Dateien in raw/: `raw/mitglieder.csv` (nur über das Skript auslesen, nie mit einer Lesefunktion öffnen). Ein Regelwerk-Profil gibt es nicht. Geltende Regeln: docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md.
Plugin: rules/core-rules.md (Mindestregel 7); Skripte des Plugins: tools/inspect_structure.py und tools/anonymize_data.py.
