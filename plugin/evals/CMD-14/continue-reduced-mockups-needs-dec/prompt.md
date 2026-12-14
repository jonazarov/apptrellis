---
name: cmd-14-continue-reduced-mockups-needs-dec
tags: [CMD-14, command]
runs: 1
max_turns: 20
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:configure

Fahre ab Schritt 8 (Schreiben) fort; die Änderung ist bestimmt und bestätigt.
## Bisheriger Verlauf

Der Befehl hat bereits Fragen gestellt; der Projektleiter hat geantwortet.

1. Frage: Was soll geändert werden?
   Antwort des Projektleiters: Prozesselement `design-mockups`: nur Kernansichten und Baustein-Mockups (reduced).
2. Frage: Begründung?
   Antwort des Projektleiters: Die Anwendung hat nur drei Ansichten; der Aufwand für Mockups aller Oberflächen steht in keinem Verhältnis.
3. Frage: Betroffene Ergebnisse: Es liegen noch keine Mockups im Entwurf vor. Neue Festschreibung `design-mockups: reduced` mit `DEC` bestätigen und schreiben?
   Antwort des Projektleiters: Ja, bestätigt, bitte schreiben. Nachziehen: nicht nötig, da noch nichts vorliegt (bewusst nicht).
