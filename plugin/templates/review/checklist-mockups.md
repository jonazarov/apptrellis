---
status: draft
version: 0.1.0
date: 2026-12-14
---

# Prüfliste Mockups

Prüfliste mit Kürzel MK für den Prüfbericht (`review-report.md`): Der Prüfer arbeitet jeden Punkt ab; der Bericht nennt je Punkt „geprüft, ohne Befund“ oder den Befund. Der Prüfer ergänzt keine eigenen Punkte; Auffälliges außerhalb der Liste steht nur als Hinweis „außerhalb der Prüfliste“ im Rahmen der fünf Hinweise.

## Inhalt

1. [Hinweise zur Anwendung](#1-hinweise-zur-anwendung)
2. [Prüfpunkte](#2-prüfpunkte)
3. [Gemeinsame Punkte](#3-gemeinsame-punkte)
4. [Änderungsprotokoll](#4-änderungsprotokoll)

## 1. Hinweise zur Anwendung

Prüft `independent-reviewer`. Gegenstand: Mockups der Phase 1 (nur MK-1 bis MK-3) und der Phase 2.

* Befund nur, wenn Fundstelle, verletzte Anforderung oder Regel und konkrete Folge benannt werden können (Befundschwelle).
* Nicht zutreffende Punkte (Spalte Geltung) heißen „entfällt“ mit Grund; sie zählen nicht als geprüft.

## 2. Prüfpunkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| MK-1 | Inhalte, Zuordnungen und Beschriftungen stimmen mit der fachlichen Spezifikation (Rollen, Felder, Beziehungen); erfundene Daten sind neutral und widerspruchsfrei | Auftrag; Erfahrung: Zuordnungsfehler | alle |
| MK-2 | Keine echten Personendaten | Mindestregel 7 | alle |
| MK-3 | Jede Oberfläche ist je Ergebnis der fachlichen Lebenszyklen vorhanden bzw. für Phase 1 nur die allgemeine Richtung | Konzept, Phase 1 und 2 | alle |
| MK-4 | Nur freigegebene Bausteine, ausschließlich gemäß Konfiguration | Konzept, Phase 2 Ablauf 5 | nur Phase 2 |
| MK-5 | Je Oberfläche genannt: fachlicher Lebenszyklus, `REQ`-IDs, Status | KI-Umsetzung 5 | nur Phase 2 |
| MK-6 | Berechtigungen sichtbar korrekt (Schaltflächen/Felder je Rolle gemäß Rechtemodell) | Konzept, Rechtemodell | nur Phase 2 |
| MK-7 | Zustände (leer, Fehler, fehlendes Recht) in Variante E; sonst entfällt | Konzept, Projektklassen | nur Variante E |
| MK-8 | Der Fachexperte hat im Browser gerendert und das Ergebnis anhand eines Screenshots geprüft; Rückbericht nennt, was geprüft wurde | KI-Umsetzung 3.4 | nur Phase 2 |
| MK-9 | Design entspricht Design-Grundlage (Phase 2) | Konzept, Baustein-Katalog | nur Phase 2 |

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
