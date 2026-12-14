---
status: draft
version: 0.1.0
date: 2026-12-14
---

# Prüfliste Abgleich Dokumentation und Code

Prüfliste mit Kürzel AB für den Prüfbericht (`review-report.md`): Der Prüfer arbeitet jeden Punkt ab; der Bericht nennt je Punkt „geprüft, ohne Befund“ oder den Befund. Der Prüfer ergänzt keine eigenen Punkte; Auffälliges außerhalb der Liste steht nur als Hinweis „außerhalb der Prüfliste“ im Rahmen der fünf Hinweise.

## Inhalt

1. [Hinweise zur Anwendung](#1-hinweise-zur-anwendung)
2. [Prüfpunkte](#2-prüfpunkte)
3. [Gemeinsame Punkte](#3-gemeinsame-punkte)
4. [Änderungsprotokoll](#4-änderungsprotokoll)

## 1. Hinweise zur Anwendung

Prüft `drift-checker` vor jedem Release und auf Wunsch.

* Befund nur, wenn Fundstelle, verletzte Anforderung oder Regel und konkrete Folge benannt werden können (Befundschwelle).
* Nicht zutreffende Punkte (Spalte Geltung) heißen „entfällt“ mit Grund; sie zählen nicht als geprüft.

## 2. Prüfpunkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| AB-1 | Jede freigegebene `REQ` hat Umsetzung und Test, jeder Code ist auf eine `REQ` rückführbar | Nachverfolgbarkeit | alle |
| AB-2 | Anwendung entspricht dem dokumentierten Stand (Datenmodell, Konfiguration, Module, Mockups) | Konzept, Abgleich | alle |
| AB-3 | Kein Modul ist am Baustein-Katalog vorbei gebaut (Erkennungsmerkmale aus dem Technologie-Skill, Punkt 5) | Konzept, Baustein-Katalog | alle |
| AB-4 | Kein Modul greift an der Zugriffsschicht vorbei auf Daten zu (Erkennungsmerkmale aus dem Technologie-Skill, Punkt 6) | Konzept, Rechtemodell | alle |
| AB-5 | `permissions.yaml` und Tests stimmen überein; `check_config.py` ohne Befund | KI-Umsetzung 6 | alle |
| AB-6 | Release-Log (`docs/04-release/release-log.md`), Version und Eintrag in `plugin/CHANGELOG.md` (nur im Plugin-Repo) passen zum Stand | Konzept, Phase 5 | alle (CHANGELOG nur im Plugin-Repo) |
| AB-7 | Zu jeder Abweichung: Meldung an den Projektleiter, Zuordnung „Dokumentation oder Code nachziehen“ als Option | Konzept, Abgleich | alle |

## 3. Gemeinsame Punkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| GE-1 | Kopf, Status, Version, Datum und Änderungsprotokoll vorhanden und stimmig (TPL-02) | TPL-02 | alle |
| GE-2 | Keine echten Personendaten, keine Secrets, keine Zugangsdaten im Artefakt (Mindestregeln 6, 7) | Mindestregeln 6, 7 | alle |
| GE-3 | Mindestregeln und Regelentscheidungen eingehalten; Ausnahmen nur mit `EXC`/`DEC` (Mindestregeln 2, 9) | Mindestregeln 2, 9 | alle |

## 4. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
