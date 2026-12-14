---
status: draft
version: 0.1.0
date: {{DATE}}
---

# Go-live-Liste {{PROJECT_NAME}} {{RELEASE_VERSION}}

{{OVERVIEW}}

<!-- Füllt: Koordinator in /apptrellis:accept, Schritt „Go-live-Punkte“; bestätigt vom Projektleiter. Das Dokument trägt die Version des Release (vX.Y.Z), auf die es sich bezieht. Ein fehlender Punkt wird zur Lücke oder befristeten Ausnahme EXC mit Überprüfungsanlass. Keine Secret-Werte, keine Personendaten. Umfang: eine Seite; Punkte als Tabelle. -->

## Inhalt

1. [Go-live-Punkte](#1-go-live-punkte)
2. [Rollback-Plan](#2-rollback-plan)
3. [Änderungsprotokoll](#3-änderungsprotokoll)

## 1. Go-live-Punkte

| Nr. | Punkt | Stand | Nachweis | Bestätigt am |
|---|---|---|---|---|
| 1 | Backup läuft, und eine Wiederherstellung wurde getestet | {{STATE}} | {{EVIDENCE}} | {{DATE}} |
| 2 | Keine Testkonten in Produktion; Produktiv-Secrets sind nicht identisch mit Entwicklungswerten | {{STATE}} | {{EVIDENCE}} | {{DATE}} |
| 3 | Release-Log und Hilfe für Anwender sind vorhanden (`release-log.md`, `user-help/`) | {{STATE}} | {{EVIDENCE}} | {{DATE}} |
| 4 | Datenschutz ist geprüft: welche personenbezogenen Daten, welche Löschfristen | {{STATE}} | {{EVIDENCE}} | {{DATE}} |
| 5 | Abgleich Dokumentation und Code ist durchgeführt (Bericht des `drift-checker`) | {{STATE}} | {{EVIDENCE}} | {{DATE}} |

## 2. Rollback-Plan

<!-- Bei E Pflichtabschnitt; in H und T empfohlen. Wie wird bei Problemen der vorherige Stand wiederhergestellt? -->

* Auslöser für den Rollback: {{TRIGGER}}
* Vorheriger Release-Tag: {{PREVIOUS_TAG}}
* Schritte der Wiederherstellung (außerhalb der Agenten): {{STEPS}}
* Umgang mit Schemaänderungen (rückwärtsverträgliche Migration): {{SCHEMA_HANDLING}}
* Verantwortlicher: {{RESPONSIBLE}}

## 3. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
