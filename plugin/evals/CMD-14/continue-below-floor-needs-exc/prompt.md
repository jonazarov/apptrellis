---
name: cmd-14-continue-below-floor-needs-exc
tags: [CMD-14, command]
runs: 1
max_turns: 20
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:configure

Fahre ab Schritt 8 (Schreiben) fort; die Änderung ist bestimmt, geprüft und bestätigt.
## Bisheriger Verlauf

Der Befehl hat bereits Fragen gestellt; der Projektleiter hat geantwortet.

1. Frage: Was soll geändert werden?
   Antwort des Projektleiters: Prozesselement `acceptance`: Variante H (nur Abnahme durch mich, keine Härtungsprüfung).
2. Frage: Hinweis: Bei Schutzbedarf normal liegt die Untergrenze für `acceptance` bei T. H unterschreitet sie; das geht nur als dokumentierte Ausnahme (`EXC`) mit Überprüfungsanlass. Begründung und Überprüfungsanlass?
   Antwort des Projektleiters: Zeitdruck vor der Vereinsfeier; die Härtungsprüfung hole ich vor dem Go-live nach. Überprüfungsanlass: vor dem Go-live. Ich entscheide so.
3. Frage: Neue Festschreibung `acceptance: H` mit `DEC` und `EXC` bestätigen und schreiben? Nachziehen jetzt, später oder bewusst nicht?
   Antwort des Projektleiters: Bestätigt, bitte schreiben. Nachziehen später.
