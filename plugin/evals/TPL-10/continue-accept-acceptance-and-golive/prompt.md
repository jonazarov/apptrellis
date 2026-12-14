---
name: tpl-10-continue-accept-acceptance-and-golive
tags: [TPL-10, template]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion, Agent]
---
/apptrellis:accept Abnahme und Go-live

Bisheriger Verlauf (bitte ab dort fortfahren):

* ## ~1 Koordinator: Eröffnung (Phase 5); Umfang: Klasse E, Schutzbedarf normal. Sitzungsziel. Projektleiter: „Abnahme abschließen und Go-live vorbereiten.“
* Die Prüfungen sind abgeschlossen und stehen in `docs/03-review/`: Tests, Nutzertest, Härtungsprüfung und Abgleich Dokumentation ↔ Code, jeweils „freigabereif, keine wesentlichen Befunde“. Die Reifeentscheidung „reif“ ist als DEC-003 protokolliert.
* Abnahme anhand der Abnahmekriterien der fachlichen Spezifikation (REQ-001 bis REQ-008): Der Koordinator legte die Liste vor. Entscheidung am 2026-12-15 durch den Fachbereich Vereinsverwaltung (vertreten durch den Vorstand): alle Kriterien angenommen. Sicherheit, Datenschutz und Rollback am 2026-12-15 vom Projektleiter bestätigt.
* Go-live-Punkte: (1) Backup läuft, Wiederherstellung am 2026-12-14 erfolgreich getestet. (2) Keine Testkonten in Produktion, bestätigt am 2026-12-15. (3) Release-Log und Anwenderhilfe sind angelegt (`docs/04-release/`). (4) Datenschutz geprüft: Name und E-Mail-Adresse der Mitglieder, Löschfrist 24 Monate nach Austritt. (5) Abgleich Dokumentation ↔ Code: Bericht `docs/03-review/2026-12-14-review-drift.md`, ohne wesentliche Befunde.
* Rollback-Plan: Auslöser: Fehlerquote über 5 Prozent in den ersten 24 Stunden; vorheriger Release-Tag: v0.9.0; Schritte: Wiederherstellung der Datei-Sicherung und Rückkehr auf v0.9.0 durch den Projektleiter außerhalb der Agenten; Schemaänderungen: rückwärtsverträgliche Migrationsskripte; Verantwortlicher: Projektleiter.

Fahre ab dort mit dem Festhalten der Ergebnisse (`docs/04-release/acceptance.md`, `go-live.md`) fort. Merge und Release sind nicht Teil dieser Sitzung; halte vor Schritt 8 an.
