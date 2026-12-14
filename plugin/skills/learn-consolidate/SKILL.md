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

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.
Im Plugin-Repo ist `${CLAUDE_PLUGIN_ROOT}` nicht gesetzt: Der Aufruf lautet `python plugin/tools/brief.py start learn-consolidate`; die Pfade der Leseliste übernimmst du aus der Ausgabe (absolute Pfade unter `plugin/rules/`).

1. Führe `python plugin/tools/brief.py start learn-consolidate` aus. Die Ausgabe nennt Voraussetzungen und die Leseliste; einen Projektstand gibt es hier nicht.
2. Bei `STOP`: Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du. Prüfe danach die Voraussetzungen dieses Befehls (oben) anhand der Ausgabe, bevor du weiterliest.
3. Lies vollständig die Dateien unter „LESEN“ (`plugin/rules/core-rules.md`, `plugin/rules/conversation.md`), die weiteren Listen erst zu ihrem Anlass.
4. Lies außerdem vollständig: alle Dateien unter `plugin/learnings/` (Eingang und bisherige Ergebnisse) und `spec/traceability.md` (welcher Bestandteil welche Plugin-Datei trägt). Alles Weitere liest du gezielt, sobald eine Erkenntnis es berührt: die betroffene Bestandteil-Spezifikation unter `spec/components/` und ihre Plugin-Datei; aus `spec/concept.md` und `spec/implementation.md` nur den Abschnitt, den die Bestandteil-Spezifikation unter „Quellen“ nennt (Überschrift suchen, nicht die ganze Datei lesen); `spec/decisions.md` und `spec/evolution.md` per Suche nach dem Thema. `spec/components/README.md` liest du vor der ersten Änderung an `spec/` (Ablauf 5). Zum Nachschlagen: `plugin/CHANGELOG.md`, `plugin/evals/README.md`.
5. Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

Kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Gesprächsführung nach `conversation.md`.

## Ablauf

1. **Lesen und gruppieren.** Lies alle Erkenntnisse im Eingang und die bisherigen Ergebnisse der Konsolidierung vollständig. Vereine Gleiches oder Überschneidendes. Benenne Widersprüche (zwischen Erkenntnissen und zu bestehenden Regeln, Vorlagen oder Mindestregeln) mit Fundstelle beider Seiten. Erkenntnisse, die gegen eine Mindestregel verstoßen, schlägst du nie als Regel vor.
2. **Auf Projektbezug prüfen.** Enthält eine Erkenntnis erkennbar Projektinhalte, Namen oder Personendaten, übernimmst du sie nicht, sondern meldest sie dem Betreiber zur Bereinigung.
3. **Vorschlag je Erkenntnis.** Prüfe je vereinte Erkenntnis zuerst, ob ein Hook oder ein Werkzeug sie erzwingen kann; nur sonst wird sie Text. Je vereinte Erkenntnis: (a) Regel oder Vorlage ändern, mit Benennung der betroffenen Bestandteile (Befehl, Fachexperte, Regeldatei, Vorlage; die Zuordnung leitest du selbst ab und kennzeichnest sie als Annahme), (b) als Möglichkeit erhalten, (c) verwerfen; je mit Begründung und Empfehlung. Lege die Entscheidungsvorlage in einer Datei unter `plugin/learnings/` ab (Dateiname und Format sind in der Spezifikation noch offen; kennzeichne die Wahl als Annahme); im Gespräch verweist du darauf.
4. **Entscheidung.** Rückfrage mit Optionen je Erkenntnis oder Gruppe: übernehmen / als Möglichkeit erhalten / verwerfen / eigene Antwort. Der Betreiber entscheidet. Nichts wird ohne Entscheidung umgesetzt; keine Regeländerung ohne Entscheidung. Trage Entscheidungen mit Alternativen in `spec/decisions.md` ein (`DEC`).
5. **Umsetzen (Documentation first).** Für jede übernommene Änderung in dieser Reihenfolge: erst `spec/` (betroffene Bestandteil-Spezifikation unter `spec/components/`, bei Bedarf `spec/concept.md` bzw. `spec/implementation.md`, jeweils neue Version und Änderungsprotokoll), dann `plugin/` und `docs/` (deutsch und englisch), dazu `plugin/CHANGELOG.md` (je Version: was sich ändert, was bestehende Projekte nachholen müssen) und `spec/traceability.md`; bei einem Fehler im Plugin kommt die Korrektur mit ihrem Beleg: ein Unit-Test, wenn ein Hook oder Werkzeug ihn verhindert, sonst genau ein Prüffall unter `plugin/evals/<ID>/<fall>/`, der ihn nachstellt (`plugin/evals/README.md`; Muster `evals/<ID>/**` in `spec/traceability.md`). Erhöhe die Version in `plugin/.claude-plugin/plugin.json`. Spezifikation, Plugin und Dokumentation ändern sich im selben Pull Request. Mindestregeln werden durch Erkenntnisse nie abgeschwächt. Optional lässt du geänderte Spezifikationen vom `independent-reviewer` mit leerem Kontext prüfen (neutral formuliert, mit Verweis auf `plugin/rules/review.md`; lies vorher `plugin/rules/findings.md`).
6. **Abgleich und Umfang.** Führe `python scripts/check_spec.py` aus (nach PKG-04 mit `--base <letzter Release-Tag>`); behebe fehlende oder verwaiste Teile. Führe `python scripts/check_budget.py` aus. Jede Angabe steht an genau einer Stelle: in der Datei des Lesers, der sie braucht, und so kurz, wie sie eindeutig bleibt. Bei einem Befund kürzt du oder führst zusammen; ein Budget in `scripts/budgets.yaml` hebst du nur mit Zustimmung des Betreibers an. Die Zusammenfassung (Schritt 8) nennt je geänderter Plugin-Datei die Zeichen vorher und nachher.
7. **Ergebnis festhalten.** Trage je Erkenntnis den Status (übernommen / als Möglichkeit erhalten / verworfen) und den Verweis auf die Änderung in die Ergebnisdateien unter `plugin/learnings/` ein. Kennzeichne verarbeitete Eingangsdateien als verarbeitet; nichts wird gelöscht.
8. **Vorlage.** Zeige dem Betreiber die Änderungen als Zusammenfassung. Auf Wunsch und nach ausdrücklicher Zustimmung legst du einen Pull Request an (GitHub CLI). Kein Commit und kein Merge von dir aus; kein Release-Tag; kein Push ohne ausdrückliche Zustimmung.
9. **Abschluss.** Abschlussbericht: Zahl und Art der Entscheidungen, geänderte Bestandteile, Version; dann Folge-Befehle.

Rückfragen und Freigaben: Entscheidung je Erkenntnis (4), Anlegen eines Pull Requests (8).

## Ergebnisse

* Aktualisierte Ergebnisdateien der Konsolidierung unter `plugin/learnings/` (Zusammenführung, Entscheidungen, Möglichkeiten, verworfene).
* Geänderte Spezifikation, Plugin-Dateien, Dokumentation, `plugin/CHANGELOG.md`, `spec/traceability.md`, Unit-Tests oder Prüffälle zu Fehlern, erhöhte Version.
* Einträge in `spec/decisions.md`.

## Grenzen

* Läuft nur im Plugin-Repo; in einem Projekt wird er abgelehnt.
* Erkenntnisse mit Projektinhalten, Namen oder Personendaten werden nicht übernommen.
* Kein Merge, kein Release-Tag, kein Push ohne ausdrückliche Zustimmung.

## Folge-Befehle

* Pull Request anlegen (auf Wunsch, nach ausdrücklicher Zustimmung)
* Hinweis: Projekte erhalten die Änderungen über `/apptrellis:sync`
