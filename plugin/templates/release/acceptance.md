---
status: draft
version: 0.1.0
date: {{DATE}}
---

# Abnahme-Ergebnis {{PROJECT_NAME}} {{RELEASE_VERSION}}

{{OVERVIEW}}

<!-- Füllt: Koordinator in /apptrellis:accept, Schritt „Abnahme“; Entscheidung durch den Projektleiter (in E: Fachbereich, Sicherheit, Datenschutz, Rollback). Das Dokument trägt die Version des Release (vX.Y.Z), auf die es sich bezieht. Keine Secrets, keine Personendaten. Umfang: eine Seite; Abschnitt 3 als Tabelle. -->

## Inhalt

1. [Gegenstand](#1-gegenstand)
2. [Prüfungen](#2-prüfungen)
3. [Abnahmekriterien](#3-abnahmekriterien)
4. [Entscheidung](#4-entscheidung)
5. [Offene wesentliche Befunde](#5-offene-wesentliche-befunde)
6. [Änderungsprotokoll](#6-änderungsprotokoll)

## 1. Gegenstand

* Release-Version: {{RELEASE_VERSION}}
* Stand des Repos: {{REPO_STATE}}
* Projektkonfiguration (Variante von `tests` und `acceptance`): {{TESTS_VARIANT}}, {{ACCEPTANCE_VARIANT}}

## 2. Prüfungen

<!-- Je Prüfung Gesamtergebnis und Verweis auf den Prüfbericht in docs/03-review/; nicht vorgesehene Prüfungen sind als solche vermerkt. -->

| Prüfung | Gesamtergebnis | Prüfbericht |
|---|---|---|
| Automatische Tests | {{RESULT}} | {{REPORT}} |
| Nutzertest | {{RESULT}} | {{REPORT}} |
| Härtungsprüfung | {{RESULT}} | {{REPORT}} |

## 3. Abnahmekriterien

<!-- Je Kriterium der fachlichen Spezifikation (REQ-ID) Stand: erfüllt | nicht erfüllt | zurückgestellt mit DEC; und Nachweis. -->

| REQ | Abnahmekriterium | Stand | Nachweis |
|---|---|---|---|
| {{REQ_ID}} | {{CRITERION}} | {{STATE}} | {{EVIDENCE}} |

## 4. Entscheidung

* Entscheidung: abgenommen | abgelehnt
* Entscheider (Projektleiter bzw. Fachbereich): {{DECIDER}}
* Datum: {{DATE}}
* Bei Ablehnung vorgeschlagener Rücksprung: {{FALLBACK}}

## 5. Offene wesentliche Befunde

<!-- Keine, oder Verweis auf EXC-nnn. -->

{{OPEN_FINDINGS}}

## 6. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
