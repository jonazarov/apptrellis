---
version: 0.2.0
date: 2026-12-16
---

# Prüfliste Schritt 3 der Phase 1 (Features, Rollen, Lebenszyklen, Rollenkonzept)

Prüfliste mit Kürzel IN für den Prüfbericht (`review-report.md`): Der Prüfer arbeitet jeden Punkt ab; der Bericht nennt je Punkt „geprüft, ohne Befund“ oder den Befund. Der Prüfer ergänzt keine eigenen Punkte; Auffälliges außerhalb der Liste steht nur als Hinweis „außerhalb der Prüfliste“ im Rahmen der fünf Hinweise.

## Inhalt

1. [Hinweise zur Anwendung](#1-hinweise-zur-anwendung)
2. [Prüfpunkte](#2-prüfpunkte)
3. [Gemeinsame Punkte](#3-gemeinsame-punkte)
4. [Änderungsprotokoll](#4-änderungsprotokoll)

## 1. Hinweise zur Anwendung

Übersicht nur auf Ebene Features, Rollen, Lebenszyklen, Rollenkonzept (siehe `features-roles-lifecycles.md`, Abschnitt 5). Prüft `requirements-engineer` (Übersicht), nach `rules/review.md`. Gegenstand: `docs/01-functional/features-roles-lifecycles.md`.

* Befund nur, wenn Fundstelle, verletzte Anforderung oder Regel und konkrete Folge benannt werden können (Befundschwelle).
* Nicht zutreffende Punkte (Spalte Geltung) heißen „entfällt“ mit Grund; sie zählen nicht als geprüft.

## 2. Prüfpunkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| IN-1 | Features vollständig und zweistufig | Konzept, Phase 1 Schritt 3 | alle |
| IN-2 | Jedes unterstützende Feature nennt ein Kern-Feature | Konzept, Phase 1 Schritt 3 | alle |
| IN-3 | Rollen aus den Notizen ableitbar | Konzept, Phase 1 Schritt 3 | alle |
| IN-4 | Je Lebenszyklus Anlage bis Löschung | Konzept, Phase 1 Schritt 3 | alle |
| IN-5 | Zuweisungen haben Gegenstück im Zielobjekt | Konzept, Phase 1 Schritt 3 | alle |
| IN-6 | Handelnde Rolle je Stufe | Konzept, Phase 1 Schritt 3 | alle |
| IN-7 | Widersprüche zwischen Aussagen mit beiden Fundstellen | Maßstab: Widerspruch | alle |
| IN-8 | Naheliegende Annahmen gekennzeichnet statt einzeln vorgelegt | Konzept, Phase 1 Schritt 3 | alle |
| IN-9 | Keine Detailfragen und keine „denkbaren Funktionen“ | Maßstab: Lücke | alle |
| IN-10 | Rollenkonzept: jede Operation auf jedem Objekt hat mindestens eine Rolle; jede Rolle hat mindestens eine Tätigkeit | Konzept, Phase 1 Schritt 3 | nur bei mehr als einer fachlichen Rolle |
| IN-11 | Rollenkonzept: Sichtbarkeit je Rolle und Objekt benannt | Konzept, Phase 1 Schritt 3 | nur bei mehr als einer fachlichen Rolle |
| IN-12 | Rollenkonzept: Matrix widerspricht keinem Lebenszyklus | Maßstab: Widerspruch | nur bei mehr als einer fachlichen Rolle |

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
| 0.2.0 | 2026-12-16 | IN-10 bis IN-12: fachliches Rollenkonzept |
