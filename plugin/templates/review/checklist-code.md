---
status: draft
version: 0.1.0
date: 2026-12-14
---

# Prüfliste Code

Prüfliste mit Kürzel CD für den Prüfbericht (`review-report.md`): Der Prüfer arbeitet jeden Punkt ab; der Bericht nennt je Punkt „geprüft, ohne Befund“ oder den Befund. Der Prüfer ergänzt keine eigenen Punkte; Auffälliges außerhalb der Liste steht nur als Hinweis „außerhalb der Prüfliste“ im Rahmen der fünf Hinweise.

## Inhalt

1. [Hinweise zur Anwendung](#1-hinweise-zur-anwendung)
2. [Prüfpunkte](#2-prüfpunkte)
3. [Gemeinsame Punkte](#3-gemeinsame-punkte)
4. [Änderungsprotokoll](#4-änderungsprotokoll)

## 1. Hinweise zur Anwendung

Prüft `independent-reviewer` (vor Freigabe des Stands); die Tests selbst führt `tester` aus.

* Befund nur, wenn Fundstelle, verletzte Anforderung oder Regel und konkrete Folge benannt werden können (Befundschwelle).
* Nicht zutreffende Punkte (Spalte Geltung) heißen „entfällt“ mit Grund; sie zählen nicht als geprüft.

## 2. Prüfpunkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| CD-1 | Code entspricht dem freigegebenen Entwurf; jede Funktion hat `REQ`-Bezug; Abweichungen sind zuerst im Entwurf geändert | Konzept, Phase 4 | alle |
| CD-2 | Module konfigurieren nur; keine Oberflächen-Einzelstücke am Baustein-Katalog vorbei | Konzept, Baustein-Katalog | alle |
| CD-3 | Datenzugriffe laufen über die Zugriffsschicht; keine eigenen Rechteprüfungen in Modulen | Konzept, Rechtemodell | alle |
| CD-4 | Tests aus `permissions.yaml` vorhanden und grün: je Rolle, Objekt, Operation; je Bereich diesseits und jenseits der Grenze | Konzept, Rechtemodell | alle (entfällt ohne Rechtemodell) |
| CD-5 | Tests je Variante vorhanden (H: Grundfunktionen; T: zusätzlich Oberflächentests der Kernabläufe; E: zusätzlich Nutzertest/Härtung folgen in Phase 5) | Konzept, Projektklassen | alle |
| CD-6 | Sicherheits-Grundanforderungen im Code (Server-Prüfung der Eingaben, Sitzungsende, keine Interna in Fehlern, Debug aus, Protokollierung) | Konzept, Sicherheits-Grundanforderungen | alle |
| CD-7 | Keine Secrets, keine echten Personendaten, keine Testkonten für Produktion; Musterdaten synthetisch | Mindestregeln 6, 7; Konzept | alle |
| CD-8 | Neue Abhängigkeiten gemeldet und festgeschrieben; Prüfung durch Menschen vermerkt | Mindestregel 8 | alle |
| CD-9 | Schemaänderungen als rückwärtsverträgliche Migration | Konzept, Phase 4 | alle |
| CD-10 | Übernommener Prototyp-Code ist gegen Entwurf, Baustein-Katalog, Rechtemodell und Regeln geprüft und korrigiert (sonst entfällt) | Konzept, Phase 4 | nur bei übernommenem Prototyp-Code |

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
