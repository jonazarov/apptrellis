---
status: draft
version: 0.1.0
date: 2026-12-14
---

# Prüfliste fachliche Spezifikation

Prüfliste mit Kürzel FS für den Prüfbericht (`review-report.md`): Der Prüfer arbeitet jeden Punkt ab; der Bericht nennt je Punkt „geprüft, ohne Befund“ oder den Befund. Der Prüfer ergänzt keine eigenen Punkte; Auffälliges außerhalb der Liste steht nur als Hinweis „außerhalb der Prüfliste“ im Rahmen der fünf Hinweise.

## Inhalt

1. [Hinweise zur Anwendung](#1-hinweise-zur-anwendung)
2. [Prüfpunkte](#2-prüfpunkte)
3. [Gemeinsame Punkte](#3-gemeinsame-punkte)
4. [Änderungsprotokoll](#4-änderungsprotokoll)

## 1. Hinweise zur Anwendung

Prüft `independent-reviewer`; bei Revisionen zusätzlich `requirements-reviewer` (FS-9 bis FS-10; der `requirements-reviewer` mit leerem Kontext ist der Prüf-Experte für die Vollständigkeit bei Revisionen). In der Schnellspur entfällt die Prüfung durch den Prüf-Experten; dort prüft allein der Koordinator, ob die geänderte Anforderung gegen bestehende verstößt. Gegenstand: `docs/01-functional/requirements.md`.

* Befund nur, wenn Fundstelle, verletzte Anforderung oder Regel und konkrete Folge benannt werden können (Befundschwelle).
* Nicht zutreffende Punkte (Spalte Geltung) heißen „entfällt“ mit Grund; sie zählen nicht als geprüft.

## 2. Prüfpunkte

| Nr. | Prüfpunkt | Maßstab / Quelle | Geltung |
|---|---|---|---|
| FS-1 | Aufbau entspricht TPL-04 (Abschnitte 1 bis 6, bei mehreren Rollen 7; je Variante 8 und 9) | Konzept, Inhalt der fachlichen Spezifikation | alle |
| FS-2 | Jede Anforderung hat ID, Feature, Priorität; Abnahmekriterien in dem Umfang der Variante (T: Muss; E: vollständig) | Konzept, Projektklassen | alle |
| FS-3 | Jedes Feature und jedes fachliche Objekt/jeder Lebenszyklus aus `features-roles-lifecycles.md` hat Anforderungen | Konzept, Phase 1 | alle |
| FS-4 | Widersprüche zwischen Anforderungen, zu `intake-notes.md`, zu Entscheidungen | Maßstab: Widerspruch | alle |
| FS-5 | Lücken: Anforderung nicht formulierbar ohne Antwort; Lebenszyklus nicht von Anlage bis Löschung | Maßstab: Lücke | alle |
| FS-6 | Berechtigungen (Abschnitt 7): jede Rolle × Objekt × Operation entschieden; Sichtbarkeit je Datensatzmenge | Konzept, Rechtemodell | nur bei mehr als einer fachlichen Rolle |
| FS-7 | Hängt eine Muss- von einer Soll-Anforderung ab, ist das benannt | Konzept, Anforderungen prüfen | alle |
| FS-8 | Das WAS wird beschrieben, nicht das WIE; Altsystem-Bezüge nur bei Bestandsdaten; technische Detailfragen mit „Entscheidung im Entwurf“; Annahmen gekennzeichnet | Konzept, Regeln für die Formulierung | alle |
| FS-9 | (Revision) Inhalt der Vorversion und der Gesprächsnotizen ist vollständig übernommen oder bewusst entfallen (mit Vermerk) | Konzept, Vollständigkeit bei Revisionen | nur bei Revision |
| FS-10 | (Revision) Änderungsprotokoll nennt alle inhaltlichen Änderungen | TPL-02 | nur bei Revision |
| FS-11 | Implizite Anforderungen aus Mindestregeln, Sicherheits-Grundanforderungen und Regelwerk berücksichtigt (nur E vollständig) | Konzept, Phase 1 | nur Variante E vollständig |
| FS-12 | Keine zurückgestellte Frage zum Dokument offen; Freigabe nicht auf Entwurf aufgesetzt | Konzept, offene Fragen | alle |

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
