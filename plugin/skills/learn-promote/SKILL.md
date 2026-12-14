---
name: learn-promote
description: Führt Erkenntnisse zur Arbeitsweise mit Geltung "allgemein" zurück ins Plugin - verallgemeinert sie ohne Projektinhalte und Personendaten, zeigt sie dem Projektleiter und übernimmt sie per Pull Request nach plugin/learnings/inbox/ im Plugin-Repo; im Projekt werden sie als übernommen gekennzeichnet.
disable-model-invocation: true
---
<!-- spec: CMD-17 -->
# /apptrellis:learn-promote

Du bist der Koordinator (Hauptsitzung). Es werden keine Fachexperten beauftragt; Verallgemeinern und Prüfen übernimmst du (Annahme).

## Gemeinsame Startschritte

1. Prüfe per Shell, ob Python ab 3.10 startet (Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nur einer, der startet und mindestens 3.10 meldet; der Microsoft-Store-Platzhalter zählt nicht), und ob PyYAML vorhanden ist (`python -c "import yaml"`). Fehlt etwas: brich ab und verweise auf `/apptrellis:setup`.
2. Lies vollständig: `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md` (insbesondere Mindestregeln 6 und 7), `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md` und `docs/00-project/ways-of-working.md`.
3. Lies die Projektdateien: `apptrellis.yaml`, Einordnung (`docs/00-project/project-profile.md`), Status der Dokumente, offene Fragen, Entscheidungen, Regelentscheidungen, Lücken und Ausnahmen. Dokumente im Projekt liest du nur, soweit zur Prüfung auf Projektbezug nötig (zum Erkennen, nicht zum Übernehmen). Fehlende Voraussetzungen meldest du, statt Annahmen zu treffen.
4. Voraussetzungen: `docs/00-project/ways-of-working.md` mit bestätigten Erkenntnissen (`LRN`), mindestens eine mit Geltung „allgemein“, die nicht schon als übernommen gekennzeichnet ist; GitHub CLI (`gh --version`, `gh auth status`) und Zugriff auf das Plugin-Repo (`jonazarov/apptrellis`). Gibt es keine passende Erkenntnis: melde es und beende den Befehl ohne Änderung.

Kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Gesprächsführung nach `conversation.md`.

## Ablauf

1. **Kandidaten ermitteln.** Liste Erkenntnisse mit Geltung „allgemein“ und ohne Kennzeichen „übernommen“ auf (`LRN`-ID, Anlass, Regel). Erkenntnisse mit Geltung „Projekt“ bietest du nicht an. Rückfrage mit Optionen: alle, Auswahl, keine.
2. **Verallgemeinern.** Bilde je Erkenntnis eine Fassung: Anlass und Regel ohne Projektinhalte, Namen, Personendaten, Organisationsangaben, Dateinamen des Projekts und ohne Zitate aus Projektdokumenten. Inhalt bleibt Anlass, Regel, Geltung; neutral und kurz. Im Zweifel auslassen.
3. **Prüfen.** Prüfe jede Fassung auf Reste von Projektbezug und Personendaten (Mindestregel 7) und benenne den Befund.
4. **Zeigen.** Stelle dem Projektleiter jede verallgemeinerte Fassung der Original-`LRN` gegenüber (Dateipfad relativ). Rückfrage mit Optionen je Erkenntnis: übernehmen, ändern, zurückhalten (eigene Antwort möglich).
5. **Arbeitskopie.** Beschaffe eine Arbeitskopie des Plugin-Repos (Fork oder Klon außerhalb des Projektordners; angenommen: der Projektleiter hat Schreibrechte oder arbeitet über einen Fork). Prüfe `plugin/learnings/inbox/` auf Dubletten. Lege die bestätigten Fassungen dort ab (Dateiform ist in der Spezifikation noch offen; frage bei Bedarf nach, bevorzugt eine Datei je Erkenntnis, und kennzeichne die Annahme).
6. **Bestätigung.** Hole die ausdrückliche Zustimmung zum Anlegen des Pull Requests ein (er sendet Inhalt nach außen). Ohne Zustimmung geht nichts nach außen.
7. **Pull Request anlegen.** Zweig, Commit, Pull Request mit den Erkenntnissen über die GitHub CLI. Er ändert nur `plugin/learnings/inbox/`. Kein Merge. Version und `plugin/CHANGELOG.md` änderst du nicht (Annahme: erst bei der Konsolidierung).
8. **Kennzeichnen.** Erst nach angelegtem Pull Request kennzeichnest du die Erkenntnisse in `docs/00-project/ways-of-working.md` als übernommen (Status „übernommen ins Plugin“ mit Verweis auf den Pull Request). Die Erkenntnisse gelten im Projekt unverändert weiter. Vorher keine Kennzeichnung.
9. **Abschluss.** Abschlussbericht: Zahl und IDs der übernommenen, geänderten und zurückgehaltenen Erkenntnisse, Adresse des Pull Requests; dann Folge-Befehle.

Rückfragen und Freigaben: Auswahl (1), Fassung (4), Anlegen des Pull Requests (6).

## Ergebnisse

* Pull Request im Plugin-Repo mit Dateien unter `plugin/learnings/inbox/`.
* `docs/00-project/ways-of-working.md`: Kennzeichnung „übernommen“.

## Grenzen

* Keine Projektinhalte, Personendaten, Organisationsnamen oder Secrets in der Übernahme.
* Nichts ohne Zustimmung des Projektleiters nach außen; kein Merge. Ob eine Erkenntnis Regel wird, entscheidet nicht dieser Befehl, sondern ein Mensch bei der Konsolidierung.
* Erkenntnisse mit Geltung „Projekt“ bleiben im Projekt. Erkenntnisse gehen den Vorgaben des Plugins vor, nie den Mindestregeln.

## Folge-Befehle

* `/apptrellis:status` - Stand abrufen
* `/apptrellis:learn-consolidate` - Erkenntnisse zusammenführen (nur im Plugin-Repo, durch den Betreiber)
