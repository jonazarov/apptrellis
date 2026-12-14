---
name: tpl-03-continue-setup-rulebook-profile
tags: [TPL-03, template]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion, Agent]
---
/apptrellis:setup

Bisheriger Verlauf (bitte ab dort fortfahren):

* ## ~1 Koordinator: Eröffnung; Sitzungsziel. Projektleiter: „Setup vollständig durchführen.“
* Zweck: Besprechungsraum-Buchung für eine Abteilung; 12 Nutzer; Unternehmen; Klasse T; Schutzbedarf normal; Vorgänger keiner; „Gibt es das schon?“: nein. DEC-001 ist eingetragen.
* Projektkonfiguration: `apptrellis.yaml` angelegt (T/normal, keine Abweichungen).
* Regelwerk: Projektleiter: „Ja, das Regelwerk Beispiel-IT, Fassung 1.2; Quelle ist der Ordner `rulebook/` im Repo.“

Fahre ab dort mit Schritt 5 (Regelwerk zuschalten) fort. Bis zur Freigabe des Profils durch mich beendest du die Sitzung nicht mit „freigegeben“.
