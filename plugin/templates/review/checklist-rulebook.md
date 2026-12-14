---
status: draft
version: 0.1.0
date: 2026-12-14
---

# Prüfliste Abgleich mit dem Regelwerk

Prüfliste mit Kürzel RW für den Prüfbericht (`review-report.md`): Der Prüfer arbeitet jeden Punkt ab; der Bericht nennt je Punkt „geprüft, ohne Befund“ oder den Befund. Der Prüfer ergänzt keine eigenen Punkte; Auffälliges außerhalb der Liste steht nur als Hinweis „außerhalb der Prüfliste“ im Rahmen der fünf Hinweise.

## Inhalt

1. [Hinweise zur Anwendung](#1-hinweise-zur-anwendung)
2. [Prüfpunkte](#2-prüfpunkte)
3. [Gemeinsame Punkte](#3-gemeinsame-punkte)
4. [Änderungsprotokoll](#4-änderungsprotokoll)

## 1. Hinweise zur Anwendung

Prüft `rules-expert`. Gegenstand: Regeln von AppTrellis und des Regelwerks; Ergebnis steht in `docs/00-project/rule-decisions.md`.

* Befund nur, wenn Fundstelle, verletzte Anforderung oder Regel und konkrete Folge benannt werden können (Befundschwelle).
* Nicht zutreffende Punkte (Spalte Geltung) heißen „entfällt“ mit Grund; sie zählen nicht als geprüft.

## 2. Prüfpunkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| RW-1 | Regel für Regel gegenübergestellt | Konzept, Regelwerk einer Organisation | alle |
| RW-2 | Jede Abweichung als strenger/lockerer/Widerspruch eingeordnet | Konzept, Regelwerk einer Organisation | alle |
| RW-3 | Bei Widerspruch beide Regeln im Wortlaut | Konzept, Regelwerk einer Organisation | alle |
| RW-4 | Fassung vermerkt | Konzept, Regelwerk einer Organisation | alle |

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
