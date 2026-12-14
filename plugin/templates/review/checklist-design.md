---
status: draft
version: 0.1.0
date: 2026-12-14
---

# Prüfliste technische Spezifikation einschließlich Konfiguration

Prüfliste mit Kürzel TS für den Prüfbericht (`review-report.md`): Der Prüfer arbeitet jeden Punkt ab; der Bericht nennt je Punkt „geprüft, ohne Befund“ oder den Befund. Der Prüfer ergänzt keine eigenen Punkte; Auffälliges außerhalb der Liste steht nur als Hinweis „außerhalb der Prüfliste“ im Rahmen der fünf Hinweise.

## Inhalt

1. [Hinweise zur Anwendung](#1-hinweise-zur-anwendung)
2. [Prüfpunkte](#2-prüfpunkte)
3. [Gemeinsame Punkte](#3-gemeinsame-punkte)
4. [Änderungsprotokoll](#4-änderungsprotokoll)

## 1. Hinweise zur Anwendung

Prüft `independent-reviewer`. Gegenstand: Technologie-Empfehlung, Datenmodell, Design-Grundlage, Baustein-Katalog, Rechtemodell, Sicherheit, Module, `config/`.

* Befund nur, wenn Fundstelle, verletzte Anforderung oder Regel und konkrete Folge benannt werden können (Befundschwelle).
* Nicht zutreffende Punkte (Spalte Geltung) heißen „entfällt“ mit Grund; sie zählen nicht als geprüft.

## 2. Prüfpunkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| TS-1 | Jede aktive Muss-Anforderung ist einem Modul/Dokument zugeordnet und rückverfolgbar (`REQ`) | Konzept, Nachverfolgbarkeit | alle |
| TS-2 | Datenmodell deckt alle Objekte der fachlichen Spezifikation; keine Widersprüche zwischen Datenmodell, Rechtemodell, Modulen | Konzept, Phase 2 | alle |
| TS-3 | `check_config.py` ohne Befund; Konfiguration verwendet nur Bausteine und Einstellungen des Katalogs (rekursiv) | KI-Umsetzung 6 | alle |
| TS-4 | Jede Regel im Katalog nennt ihre Ebene; Ebene Modul verweist auf `EXC`/`DEC` | KI-Umsetzung 5 | alle |
| TS-5 | Rechtemodell: Matrix vollständig, Bereiche einmal definiert, jede Ansicht und Aktion eines Moduls verweist auf eine Regel; keine Sonderregel ohne `EXC`/`DEC` | Konzept, Rechtemodell | nur bei mehr als einer fachlichen Rolle (sonst entfällt, B-14) |
| TS-6 | Rechtemodell auf allen Wegen (Liste, Detail, Suche, Export, Statistik, Schnittstelle) aus derselben Quelle; serverseitige Durchsetzung beschrieben | Konzept, Rechtemodell (5) | nur bei mehr als einer fachlichen Rolle |
| TS-7 | Umsetzbarkeit auf der gewählten Technologie (Technologie-Skill Punkte 5 bis 7) | Technologie-Skill | alle |
| TS-8 | Sicherheits-Grundanforderungen berücksichtigt, soweit die Anwendung betroffen ist | Konzept, Sicherheits-Grundanforderungen | alle |
| TS-9 | Technologie-Empfehlung: nur zulässige Zugänge; Kosten gegen Kostenrahmen; Entscheidung dokumentiert | Konzept, Phase 2 | alle |
| TS-10 | Vormerkungen aus Phase 1 und „Entscheidung im Entwurf“ sind entschieden und eingearbeitet | Konzept, Phase 2 Ablauf 2 | alle |
| TS-11 | Schemaänderungen und Migration rückwärtsverträglich beschrieben (Rollback) | Konzept, Phase 4 | alle |
| TS-12 | Umfang entspricht der Variante (Element „technical-design“); Untergrenzen des Schutzbedarfs eingehalten | Projektkonfiguration | alle |
| TS-13 | Abhängigkeitsdokumente (fachliche Spezifikation, Design-Grundlage) sind freigegeben | Mindestregel 2 | alle |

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
