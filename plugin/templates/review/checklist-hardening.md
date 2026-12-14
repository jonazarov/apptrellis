---
status: draft
version: 0.1.0
date: 2026-12-14
---

# Prüfliste Härtungsprüfung

Prüfliste mit Kürzel HD für den Prüfbericht (`review-report.md`): Der Prüfer arbeitet jeden Punkt ab; der Bericht nennt je Punkt „geprüft, ohne Befund“ oder den Befund. Der Prüfer ergänzt keine eigenen Punkte; Auffälliges außerhalb der Liste steht nur als Hinweis „außerhalb der Prüfliste“ im Rahmen der fünf Hinweise.

## Inhalt

1. [Hinweise zur Anwendung](#1-hinweise-zur-anwendung)
2. [Prüfpunkte](#2-prüfpunkte)
3. [Gemeinsame Punkte](#3-gemeinsame-punkte)
4. [Änderungsprotokoll](#4-änderungsprotokoll)

## 1. Hinweise zur Anwendung

Prüft `independent-reviewer` in Phase 5 nach Nutzertest; die Hinweisgrenze (höchstens fünf Hinweise) entfällt. Die Härtungsprüfung gehört zur Abnahme: Pflicht bei T und E sowie ab Schutzbedarf `normal`, bei H auf Wunsch. Gegenstand: Anwendung (lokal/Test-System), Konfiguration.

* Befund nur, wenn Fundstelle, verletzte Anforderung oder Regel und konkrete Folge benannt werden können (Befundschwelle).
* Nicht zutreffende Punkte (Spalte Geltung) heißen „entfällt“ mit Grund; sie zählen nicht als geprüft.

## 2. Prüfpunkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| HD-1 | Rechte werden auf dem Server und je Objekt geprüft; Standard verboten (Stichprobe je Rolle und Objekt, auch direkte Aufrufe) | Sicherheits-Grundanforderungen | alle |
| HD-2 | Sichtbarkeitsbereiche auf allen Wegen (Liste, Suche, Export, Statistik, Schnittstelle) | Rechtemodell | alle |
| HD-3 | Sitzungen haben ein Ende; Abmelden beendet die Sitzung serverseitig | Sicherheits-Grundanforderungen | alle |
| HD-4 | Passwortspeicherung mit vorgesehenem Verfahren; Fehlversuche gebremst | Sicherheits-Grundanforderungen | alle |
| HD-5 | Eingaben serverseitig geprüft; schreibende Anfragen gegen Fälschung geschützt | Sicherheits-Grundanforderungen | alle |
| HD-6 | Fehlermeldungen ohne Interna; Debug im Betrieb aus | Sicherheits-Grundanforderungen | alle |
| HD-7 | Sicherheitsereignisse protokolliert (Anmeldung, Rechteänderungen, Admin-Aktionen, Exporte) | Sicherheits-Grundanforderungen | alle |
| HD-8 | Keine Testkonten in Produktion; Produktiv-Secrets nicht identisch mit Entwicklungswerten | Konzept, Go-live-Punkte | alle |
| HD-9 | Regelwerk-Vorgaben (sofern zugeschaltet) eingehalten | Konzept, Phase 5 | nur mit Regelwerk |
| HD-10 | Offene Lücken und Ausnahmen (`gaps-and-exceptions.md`) für den Go-live bewertet; Fristen | Mindestregel 9 | alle |
| HD-11 | Befunde des Nutzertests, die Härtungsthemen sind, sind behoben | Konzept, Phase 5 Reihenfolge | alle |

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
