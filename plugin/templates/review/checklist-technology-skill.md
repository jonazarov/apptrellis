---
status: draft
version: 0.2.0
date: 2026-12-15
---

# Prüfliste Technologie-Skill

Prüfliste mit Kürzel TK für den Prüfbericht (`review-report.md`): Der Prüfer arbeitet jeden Punkt ab; der Bericht nennt je Punkt „geprüft, ohne Befund“ oder den Befund. Der Prüfer ergänzt keine eigenen Punkte; Auffälliges außerhalb der Liste steht nur als Hinweis „außerhalb der Prüfliste“ im Rahmen der fünf Hinweise.

## Inhalt

1. [Hinweise zur Anwendung](#1-hinweise-zur-anwendung)
2. [Prüfpunkte](#2-prüfpunkte)
3. [Gemeinsame Punkte](#3-gemeinsame-punkte)
4. [Änderungsprotokoll](#4-änderungsprotokoll)

## 1. Hinweise zur Anwendung

Prüft `independent-reviewer` mit leerem Kontext: bei `tech-add`, vor `tech-promote` und bei der ersten Nutzung eines Skills im Status `draft` in einem Projekt. Maßstab ist die Vorlage `templates/technology-skill/SKILL.md`.

* Befund nur, wenn Fundstelle, verletzte Anforderung oder Regel und konkrete Folge benannt werden können (Befundschwelle).
* Der Prüfer prüft Belege stichprobenartig an der genannten Quelle; ist eine Quelle nicht abrufbar, ist das ein Hinweis, kein wesentlicher Befund.

## 2. Prüfpunkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| TK-1 | Die sieben Pflichtabschnitte sind vorhanden und in der Reihenfolge der Vorlage; Abschnitte 5 bis 7 nennen bei Bedarf „entfällt“ mit Begründung oder verweisen auf die zuständige Technologie | Vorlage, Abschnitte 1 bis 7 | alle |
| TK-2 | Keine tagesaktuellen Angaben (Preise, Lizenzbedingungen, Versionsstände, Sicherheitshinweise) und keine Zusammenfassung der verlinkten Dokumentation; Abschnitt 2 nennt je Quelle Frage und Abrufdatum und enthält die Quellen für Preise, Versionen und Sicherheitshinweise; Aussagen aus der Dokumentation nennen ihre Quelle, nicht Belegtes ist als unsicher gekennzeichnet | Vorlage, Kopfkommentar, Abschnitte 1 und 2; KI-Umsetzung 3.5 | alle |
| TK-3 | Abschnitte 5 und 6 nennen konkrete, prüfbare Erkennungsmerkmale für den `drift-checker` (Einzelstücke am Baustein-Katalog vorbei, Zugriffe an der Zugriffsschicht vorbei) | Vorlage, Abschnitte 5 und 6 | alle mit Datenhaltung oder Oberfläche |
| TK-4 | Keine Projekt-, Organisations- oder Personendaten, keine Zugangsdaten oder Secrets | Mindestregeln 6, 7; Vorlage | alle |
| TK-5 | `description` nennt Technologie, Stichworte und Abgrenzung in höchstens 240 Zeichen | Vorlage, Kopf | alle |
| TK-6 | Abgrenzung zu verwandten Skills ist benannt (was gehört in welchen Skill) | Vorlage, Abschnitt 1 | alle |
| TK-7 | Jeder Punkt ist für sich lesbar (Fachexperten lesen nur einzelne Punkte) und hat höchstens 4.000 Zeichen; keine Aussage steht in zwei Punkten; nichts wiederholt Regeln des Plugins oder allgemeines Wissen über die Technologie, das ein Modell ohnehin hat | Vorlage; KI-Umsetzung 3.5 | alle |

## 3. Gemeinsame Punkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| GE-1 | Kopf, Status, Version, Datum und Änderungsprotokoll vorhanden und stimmig (TPL-02) | TPL-02 | alle |
| GE-2 | Keine echten Personendaten, keine Secrets, keine Zugangsdaten im Artefakt (Mindestregeln 6, 7) | Mindestregeln 6, 7 | alle |
| GE-3 | Mindestregeln und Regelentscheidungen eingehalten; Ausnahmen nur mit `EXC`/`DEC` (Mindestregeln 2, 9) | Mindestregeln 2, 9 | alle |

## 4. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (3g) |
| 0.1.1 | 2026-12-14 | TK-5 mit Grenze, TK-7 (Umfang und Dopplungen) |
| 0.2.0 | 2026-12-15 | TK-2: keine tagesaktuellen Angaben, Quellenverzeichnis mit Pflichtquellen |
