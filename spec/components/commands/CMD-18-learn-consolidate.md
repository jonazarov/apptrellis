---
status: approved
version: 1.4.0
date: 2026-12-14
---

# CMD-18 `/apptrellis:learn-consolidate`

Ziel in `plugin/`: `skills/learn-consolidate/SKILL.md`

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Ablauf](#ablauf)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Modellklasse und Werkzeuge](#modellklasse-und-werkzeuge)
9. [Abnahme](#abnahme)
10. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)
11. [Änderungsprotokoll](#änderungsprotokoll)

## Zweck

Die im Plugin-Repo gesammelten Erkenntnisse zur Arbeitsweise zusammenführen: Gleiches vereinen, Widersprüchliches benennen, je Erkenntnis einen Vorschlag machen (Regel oder Vorlage ändern, als Möglichkeit erhalten, verwerfen). Ein Mensch entscheidet. Übernommene Änderungen folgen dem Änderungsweg „Documentation first“.

## Quellen

* Konzept: „Lernen aus der Zusammenarbeit“ (Konsolidieren: Mensch entscheidet; Änderungen erreichen die Projekte über den Abgleich der Grundlagen); „Weiterentwicklung von AppTrellis“; Mindestregeln 4, 5 sinngemäß für Entscheidungen.
* KI-Umsetzung: 3.1 (`learnings/`, `plugin/CHANGELOG.md`), 3.2 (Regel „Arbeitsweise lernen“), 3.3 (`learn-consolidate`, letzter Absatz), 3.8 (Änderungsweg, Abgleich, Evals), 8 (Aktualisierung, Version).
* Plattformbegriff „Pull Request anlegen“ (nur auf Wunsch).

## Auslöser und Voraussetzungen

* Auslöser: Befehl des Plugin-Betreibers (Projektleiter des Plugin-Repos).
* Der Befehl läuft nur im Plugin-Repo. Erkennung: Wurzelordner enthält `spec/`, `plugin/` und `.claude-plugin/marketplace.json`. Andernfalls wird er abgelehnt, mit Hinweis (z.B. auf `/apptrellis:learn-promote`); es wird nichts angenommen.
* Voraussetzung: Eingang `plugin/learnings/inbox/` enthält Erkenntnisse. Ist er leer, melden und beenden.
* Die Projekt-Startschritte (Projektkonfiguration, `ways-of-working.md` des Projekts) entfallen im Plugin-Repo; stattdessen werden die Stände von `spec/` gelesen (Annahme A1).

## Eingaben

* Start (KI-Umsetzung 3.3, letzter Absatz): `python plugin/tools/brief.py start learn-consolidate` (TOL-09; im Plugin-Repo ist die Plattformvariable für das Plugin-Verzeichnis nicht gesetzt) prüft Voraussetzungen (Zeilen `STOP`, `HINWEIS`) und nennt die Leseliste mit absoluten Pfaden; einen Projektstand gibt es hier nicht (Lesetabelle `rules/reading.yaml`: `config: none`). Angepasst auf das Plugin-Repo (A1) liest der Koordinator zusätzlich: Einordnung = `spec/concept.md` und `spec/implementation.md`; Status der Dokumente = Köpfe der Dateien unter `spec/`; Entscheidungen = `spec/decisions.md`; offene Fragen und Lücken = `spec/evolution.md`; fehlende Voraussetzungen melden, statt Annahmen zu treffen.
* Pflichtlektüre: die Leseliste aus der Ausgabe (`rules/core-rules.md`, `rules/conversation.md`), alle Dateien unter `plugin/learnings/` (Eingang und bisherige Ergebnisse) und `spec/traceability.md`. Gezielt, sobald eine Erkenntnis es berührt: die betroffene Bestandteil-Spezifikation und ihre Plugin-Datei; aus Konzept und KI-Umsetzung nur der Abschnitt, den die Bestandteil-Spezifikation unter „Quellen“ nennt; `spec/decisions.md` und `spec/evolution.md` per Suche. `spec/components/README.md` vor der ersten Änderung an `spec/`. Konzept und KI-Umsetzung werden nicht vollständig gelesen. Vor dem optionalen Prüfauftrag und beim Umgang mit einem Prüfbericht: `rules/findings.md`.
* Nachschlagen: `plugin/CHANGELOG.md`, `plugin/evals/README.md`.
* Angaben des Projektleiters: Entscheidung je Erkenntnis bzw. je Gruppe.

## Ablauf

1. **Startschritte.** Umgebung prüfen (Plugin-Repo, Eingang nicht leer), dann Start über `tools/brief.py` ausführen.
2. **Lesen und gruppieren.** Alle Erkenntnisse im Eingang und die bisherigen Ergebnisse der Konsolidierung vollständig lesen. Gleiches oder Überschneidendes wird vereint; Widersprüche (zwischen Erkenntnissen und zu bestehenden Regeln, Vorlagen oder Mindestregeln) werden benannt, mit Fundstelle beider Seiten. Erkenntnisse, die gegen eine Mindestregel verstoßen, werden nie als Regel vorgeschlagen.
3. **Auf Projektbezug prüfen.** Enthält eine Erkenntnis erkennbar Projektinhalte oder Personendaten, wird sie nicht übernommen, sondern dem Betreiber zur Bereinigung gemeldet.
4. **Vorschlag je Erkenntnis.** Je vereinte Erkenntnis: Vorschlag (a) Regel oder Vorlage ändern, mit Benennung der betroffenen Bestandteile (Befehl, Fachexperte, Regeldatei, Vorlage), (b) als Möglichkeit erhalten, (c) verwerfen; mit Begründung und Empfehlung. Entscheidungsvorlage in einer Datei unter `plugin/learnings/` (Annahme A2), im Gespräch wird darauf verwiesen.
5. **Entscheidung.** Rückfrage mit Optionen je Erkenntnis oder Gruppe (übernehmen / als Möglichkeit erhalten / verwerfen / eigene Antwort); der Betreiber entscheidet, ein Mensch immer. Nichts wird ohne Entscheidung umgesetzt. Entscheidungen mit Alternativen stehen in `spec/decisions.md` (`DEC`).
6. **Umsetzen (Documentation first).** Für jede übernommene Änderung in dieser Reihenfolge: erst `spec/` (betroffene Bestandteil-Spezifikation unter `spec/components/`, bei Bedarf `spec/concept.md` bzw. `spec/implementation.md`, jeweils neue Version und Änderungsprotokoll), dann `plugin/` und `docs/` (deutsch und englisch), dazu `plugin/CHANGELOG.md` (je Version: was sich ändert, was bestehende Projekte nachholen müssen) und `spec/traceability.md`; ein Fehler im Plugin wird mit Beleg korrigiert: Unit-Test, wenn ein Hook oder Werkzeug ihn verhindert, sonst genau ein Prüffall unter `plugin/evals/<ID>/<fall>/` (KI-Umsetzung 3.8, DEC-002). Die Version in `plugin/.claude-plugin/plugin.json` wird erhöht.
7. **Abgleich.** Das Abgleich-Skript (Spezifikation ↔ Plugin) ausführen; fehlende oder verwaiste Teile beheben.
8. **Ergebnis der Konsolidierung festhalten.** Je Erkenntnis der Status (übernommen / als Möglichkeit erhalten / verworfen) und Verweis auf die Änderung, in den Ergebnisdateien unter `plugin/learnings/` (Annahme A2). Verarbeitete Eingangsdateien werden als verarbeitet gekennzeichnet; nichts geht verloren (Annahme A3).
9. **Vorlage.** Die Änderungen werden dem Betreiber als Zusammenfassung gezeigt. Auf Wunsch und nach ausdrücklicher Zustimmung legt der Befehl einen Pull Request an („Pull Request anlegen“). Kein Commit und kein Merge von sich aus.
10. **Abschluss.** Folge-Befehle je mit Zweck: Pull Request (auf Wunsch); Hinweis, dass Projekte die Änderungen über `/apptrellis:sync` erhalten.

Rückfragen und Freigaben: Entscheidung je Erkenntnis (5), Anlegen eines Pull Requests (9).

## Ergebnisse

* Aktualisierte Ergebnisdateien der Konsolidierung unter `plugin/learnings/` (Zusammenführung, Entscheidungen, Möglichkeiten, verworfene).
* Geänderte Spezifikation, Plugin-Dateien, Dokumentation, `plugin/CHANGELOG.md`, `spec/traceability.md`, Unit-Tests oder Prüffälle zu Fehlern, erhöhte Version.
* Einträge in `spec/decisions.md`.
* Rückbericht an den Koordinator: Zahl und Art der Entscheidungen, geänderte Bestandteile, Version.

## Regeln und Grenzen

* Geltende Regeln: `rules/core-rules.md`, `rules/conversation.md`, `rules/findings.md` (Koordinator), `rules/review.md` (Prüfer).
* Läuft nur im Plugin-Repo; in einem Projekt wird er abgelehnt.
* Ein Mensch entscheidet; der Koordinator schlägt nur vor. Keine Regeländerung ohne Entscheidung.
* Änderungsweg: erst `spec/`, dann `plugin/`, `docs/` und `plugin/CHANGELOG.md`; Spezifikation, Plugin und Dokumentation ändern sich im selben Pull Request.
* Erkenntnisse mit Projektinhalten, Namen oder Personendaten werden nicht übernommen. Mindestregeln werden durch Erkenntnisse nie abgeschwächt.
* Kein Merge, kein Release-Tag, kein Push ohne ausdrückliche Zustimmung.

## Modellklasse und Werkzeuge

Beauftragte Fachexperten: keine festgelegt (Annahme A4); optional `independent-reviewer` (hoch, nur Bericht) für die Prüfung geänderter Spezifikationen. Werkzeuge: Datei lesen und schreiben, Befehl ausführen (Abgleich-Skript, Git), Rückfrage mit Optionen, „Pull Request anlegen“ (nur auf Wunsch).

## Abnahme

* Der Befehl lehnt in einem Projekt-Repo ab und ändert nichts.
* Bei leerem Eingang wird gemeldet und beendet.
* Gleiche Erkenntnisse werden vereint, Widersprüche mit beiden Fundstellen benannt; je Erkenntnis liegt ein Vorschlag (Regel/Vorlage ändern, erhalten, verwerfen) mit Begründung vor.
* Keine Änderung entsteht ohne Entscheidung eines Menschen.
* Jede übernommene Änderung berührt zuerst `spec/` (neue Version, Änderungsprotokoll), dann `plugin/` und `docs/`; `plugin/CHANGELOG.md` und Version sind erhöht; das Abgleich-Skript meldet nichts Fehlendes oder Verwaistes.
* Keine übernommene Erkenntnis enthält Projektinhalte oder Personendaten oder schwächt eine Mindestregel ab.
* Kein Merge und kein Release-Tag.

## Annahmen und offene Punkte

* A1: Die gemeinsamen Startschritte sind für das Plugin-Repo auf `spec/` übertragen.
* A2: Entscheidungsvorlage und Ergebnisdateien liegen unter `plugin/learnings/` (KI-Umsetzung 3.1: „Ergebnis der Konsolidierung“); Dateinamen und -format sind noch festzulegen.
* A3: Eingangsdateien werden gekennzeichnet, nicht gelöscht.
* A4: Ein Fachexperte für die Konsolidierung ist nicht vorgesehen; der Koordinator führt zusammen.
* O1: Wie die Änderung bei „Regel oder Vorlage ändern“ den betroffenen Bestandteil aus der Erkenntnis ableitet (Zuordnung Erkenntnis → Bestandteil), ist festzulegen.
* O2: Ob einzelne Konsolidierungsläufe einen eigenen Pull Request erhalten oder mehrere Änderungen gemeinsam, ist nicht festgelegt.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-04 (`plugin/CHANGELOG.md`) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09; im Plugin-Repo `plugin/tools/brief.py`), Leseliste nach `rules/reading.yaml` (ohne `coordination.md`, `review.md` nur noch für den Prüfer), Prüfauftrag nach `rules/findings.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Spezifikation wird gezielt über `spec/traceability.md` gelesen, nicht vollständig |
| 1.3.0 | 2026-12-14 | Schlank bleiben (PKG-05): eine Stelle je Angabe, `scripts/check_budget.py` nach dem Abgleich; erst Hook oder Werkzeug, dann Text |
| 1.4.0 | 2026-12-14 | DEC-002: Fehler im Plugin mit Beleg korrigieren (Unit-Test oder genau ein Prüffall); keine allgemeine Pflege von Evals |
