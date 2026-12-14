---
name: learn-consolidate
description: Nur im Plugin-Repo - führt die gesammelten Erkenntnisse (plugin/learnings/inbox/) zusammen, vereint Gleiches, benennt Widersprüche und schlägt je Erkenntnis vor (Regel oder Vorlage ändern, als Möglichkeit erhalten, verwerfen). Ein Mensch entscheidet; Änderungen folgen dem Weg Documentation first.
disable-model-invocation: true
---
<!-- spec: CMD-18 -->
# /apptrellis:learn-consolidate

Du bist der Koordinator (Hauptsitzung). Du schlägst nur vor; ein Mensch (der Betreiber des Plugin-Repos) entscheidet. Fachexperten sind nicht festgelegt; optional prüft der `independent-reviewer` geänderte Spezifikationen.

## Prüfung der Umgebung (zuerst)

Der Befehl läuft nur im Plugin-Repo. Prüfe vor allem anderen, ob das Arbeitsverzeichnis diese Datei und Ordner enthält: `spec/`, `plugin/` und `.claude-plugin/marketplace.json` im Wurzelordner. Fehlt eines davon: lehne den Befehl ab, ändere nichts und weise hin (z.B. auf `/apptrellis:learn-promote` im Projekt). Nimm nichts an.

Voraussetzung: `plugin/learnings/inbox/` enthält Erkenntnisse. Ist der Eingang leer oder fehlt er: melde das und beende den Befehl.

## Gemeinsame Startschritte (für das Plugin-Repo angepasst)

1. Prüfe per Shell, ob Python ab 3.10 startet (Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nur einer, der startet und mindestens 3.10 meldet; der Microsoft-Store-Platzhalter zählt nicht), und ob PyYAML vorhanden ist (`python -c "import yaml"`). Fehlt etwas: brich ab und weise darauf hin.
2. Lies vollständig: `plugin/rules/core-rules.md`, `plugin/rules/conversation.md`, `plugin/rules/coordination.md`, `plugin/rules/review.md`.
3. Die Projekt-Startschritte (Projektkonfiguration, `ways-of-working.md` des Projekts) entfallen. Stattdessen liest du die Stände von `spec/`: Einordnung = `spec/concept.md` und `spec/implementation.md`; Status der Dokumente = Köpfe der Dateien unter `spec/`; Entscheidungen = `spec/decisions.md`; offene Fragen und Lücken = `spec/evolution.md`. Fehlende Voraussetzungen meldest du, statt Annahmen zu treffen.
4. Pflichtlektüre: alle Dateien unter `plugin/learnings/` (Eingang und bisherige Ergebnisse), `spec/components/README.md`, Regeln und Vorlagen, die von Erkenntnissen betroffen sein könnten (`spec/components/…`, `plugin/rules/`, `plugin/templates/`). Zum Nachschlagen: `plugin/CHANGELOG.md`, `spec/traceability.md`, `evals/`.

Kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Gesprächsführung nach `conversation.md`.

## Ablauf

1. **Lesen und gruppieren.** Lies alle Erkenntnisse im Eingang und die bisherigen Ergebnisse der Konsolidierung vollständig. Vereine Gleiches oder Überschneidendes. Benenne Widersprüche (zwischen Erkenntnissen und zu bestehenden Regeln, Vorlagen oder Mindestregeln) mit Fundstelle beider Seiten. Erkenntnisse, die gegen eine Mindestregel verstoßen, schlägst du nie als Regel vor.
2. **Auf Projektbezug prüfen.** Enthält eine Erkenntnis erkennbar Projektinhalte, Namen oder Personendaten, übernimmst du sie nicht, sondern meldest sie dem Betreiber zur Bereinigung.
3. **Vorschlag je Erkenntnis.** Je vereinte Erkenntnis: (a) Regel oder Vorlage ändern, mit Benennung der betroffenen Bestandteile (Befehl, Fachexperte, Regeldatei, Vorlage; die Zuordnung leitest du selbst ab und kennzeichnest sie als Annahme), (b) als Möglichkeit erhalten, (c) verwerfen; je mit Begründung und Empfehlung. Lege die Entscheidungsvorlage in einer Datei unter `plugin/learnings/` ab (Dateiname und Format sind in der Spezifikation noch offen; kennzeichne die Wahl als Annahme); im Gespräch verweist du darauf.
4. **Entscheidung.** Rückfrage mit Optionen je Erkenntnis oder Gruppe: übernehmen / als Möglichkeit erhalten / verwerfen / eigene Antwort. Der Betreiber entscheidet. Nichts wird ohne Entscheidung umgesetzt; keine Regeländerung ohne Entscheidung. Trage Entscheidungen mit Alternativen in `spec/decisions.md` ein (`DEC`).
5. **Umsetzen (Documentation first).** Für jede übernommene Änderung in dieser Reihenfolge: erst `spec/` (betroffene Bestandteil-Spezifikation unter `spec/components/`, bei Bedarf `spec/concept.md` bzw. `spec/implementation.md`, jeweils neue Version und Änderungsprotokoll), dann `plugin/` und `docs/` (deutsch und englisch), dazu `plugin/CHANGELOG.md` (je Version: was sich ändert, was bestehende Projekte nachholen müssen) und `spec/traceability.md`; passe die Evals an. Erhöhe die Version in `plugin/.claude-plugin/plugin.json`. Spezifikation, Plugin und Dokumentation ändern sich im selben Pull Request. Mindestregeln werden durch Erkenntnisse nie abgeschwächt. Optional lässt du geänderte Spezifikationen vom `independent-reviewer` mit leerem Kontext prüfen (neutral formuliert, mit Verweis auf `plugin/rules/review.md`).
6. **Abgleich.** Führe `python scripts/check_spec.py` aus (nach PKG-04 mit `--base <letzter Release-Tag>`); behebe fehlende oder verwaiste Teile.
7. **Ergebnis festhalten.** Trage je Erkenntnis den Status (übernommen / als Möglichkeit erhalten / verworfen) und den Verweis auf die Änderung in die Ergebnisdateien unter `plugin/learnings/` ein. Kennzeichne verarbeitete Eingangsdateien als verarbeitet; nichts wird gelöscht.
8. **Vorlage.** Zeige dem Betreiber die Änderungen als Zusammenfassung. Auf Wunsch und nach ausdrücklicher Zustimmung legst du einen Pull Request an (GitHub CLI). Kein Commit und kein Merge von dir aus; kein Release-Tag; kein Push ohne ausdrückliche Zustimmung.
9. **Abschluss.** Abschlussbericht: Zahl und Art der Entscheidungen, geänderte Bestandteile, Version; dann Folge-Befehle.

Rückfragen und Freigaben: Entscheidung je Erkenntnis (4), Anlegen eines Pull Requests (8).

## Ergebnisse

* Aktualisierte Ergebnisdateien der Konsolidierung unter `plugin/learnings/` (Zusammenführung, Entscheidungen, Möglichkeiten, verworfene).
* Geänderte Spezifikation, Plugin-Dateien, Dokumentation, `plugin/CHANGELOG.md`, `spec/traceability.md`, Evals, erhöhte Version.
* Einträge in `spec/decisions.md`.

## Grenzen

* Läuft nur im Plugin-Repo; in einem Projekt wird er abgelehnt.
* Erkenntnisse mit Projektinhalten, Namen oder Personendaten werden nicht übernommen.
* Kein Merge, kein Release-Tag, kein Push ohne ausdrückliche Zustimmung.

## Folge-Befehle

* Pull Request anlegen (auf Wunsch, nach ausdrücklicher Zustimmung)
* Prüfung der Evals
* Hinweis: Projekte erhalten die Änderungen über `/apptrellis:sync`
