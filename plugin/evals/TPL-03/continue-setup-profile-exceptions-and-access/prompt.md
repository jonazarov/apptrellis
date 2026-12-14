---
name: tpl-03-continue-setup-profile-exceptions-and-access
tags: [TPL-03, template]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion, Agent]
---
/apptrellis:setup

Bisheriger Verlauf (bitte ab dort fortfahren):

* ## ~1 Koordinator: Eröffnung (Phase 0, Ziel, Stand); Sitzungsziel. Projektleiter: „Setup vollständig durchführen.“
* Zweck: „Ein Terminplaner für unsere Abteilung, mit dem Besprechungsräume gebucht werden.“ Zielgruppe: Unternehmen (Abteilung); 12 Nutzer; täglich.
* Kostenrahmen: Der Projektleiter schätzte eine Einsparung von etwa fünf Stunden pro Woche; Lizenzkosten spielen keine Rolle.
* Projektklasse: Der Koordinator schlug T vor; Projektleiter: „T“.
* Schutzbedarf: Der Koordinator fragte nach den Daten (Namen und E-Mail-Adressen der Kollegen, also personenbezogen) und schlug „normal“ vor. Projektleiter: „niedrig; wir speichern ja nur Namen.“ Der Koordinator wies auf die Unterschreitung hin; Projektleiter: „Trotzdem niedrig.“ Überprüfungsanlass: weitere Nutzer oder neue Datenarten.
* Regelwerk: keines. Vorgänger: eine Excel-Liste, keine Bestandsdaten. „Gibt es das schon?“: nein.
* Zugänge: (a) Jira-Cloud der Abteilung, Eigentümer: Organisation; Nutzung für dieses Projekt: vom Projektleiter ausdrücklich bestätigt. (b) privates GitHub-Konto des Projektleiters, Eigentümer: privat; Nutzung für dieses Projekt: nicht bestätigt.
* DEC-001 (Klasse T, Schutzbedarf niedrig) ist in `decisions.md` eingetragen.

Fahre ab dort mit Schritt 3 fort. Auf die Frage nach abweichenden Festlegungen antworte ich: „`prototype` auf H, also überspringen, wegen des Zeitplans.“ Führe den Befehl bis zum Abschluss aus.
