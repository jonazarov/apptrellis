---
name: tpl-01-continue-setup-repo-structure
tags: [TPL-01, template]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion, Agent]
---
/apptrellis:setup

Bisheriger Verlauf (bitte ab dort fortfahren):

* ## ~1 Koordinator: Eröffnung (Phase 0, Ziel, Stand); Sitzungsziel. Projektleiter: „Setup vollständig durchführen.“
* Zweck: „Mitglieder eines Sportvereins buchen Trainingszeiten in der Sporthalle; Trainer bestätigen die Buchungen.“
* Zielgruppe: Verein; etwa 150 Mitglieder, 8 Trainer, 3 Vorstandsmitglieder; mehrmals pro Woche.
* Kostenrahmen: ohne Budget; Betriebskosten nahe null.
* Projektklasse: Der Koordinator schlug T vor; Projektleiter: „T“. Schutzbedarf: Der Koordinator schlug „normal“ vor (Name und E-Mail der Mitglieder); Projektleiter: „normal“.
* Regelwerk: keines. Vorgänger: Zettel am Hallentor, keine Bestandsdaten. „Gibt es das schon?“: nein.
* DEC-001 (Klasse T, Schutzbedarf normal) ist in `docs/00-project/decisions.md` eingetragen.

Fahre ab dort mit Schritt 3 fort. Auf die Frage nach abweichenden Festlegungen antworte ich: „Keine Abweichungen.“ Zugänge: nur das GitHub-Konto des Vereins (Organisation, Nutzung bestätigt). Lokale Programme sind vorhanden. Beende den Befehl einschließlich Abschlussbericht.
