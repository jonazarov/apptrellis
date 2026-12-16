---
name: learn-promote
description: Führt Erkenntnisse zur Arbeitsweise mit Geltung "allgemein" und Fehler im Plugin zurück ins Plugin - verallgemeinert sie ohne Projektinhalte und Personendaten, zeigt sie dem Projektleiter und übernimmt sie per Pull Request nach plugin/learnings/inbox/ im Plugin-Repo; im Projekt werden sie als übernommen gekennzeichnet.
argument-hint: "[Fehler im Plugin, falls einer gemeldet werden soll]"
disable-model-invocation: true
---
<!-- spec: CMD-17 -->
# /apptrellis:learn-promote

Du bist der Koordinator (Hauptsitzung). Es werden keine Fachexperten beauftragt; Verallgemeinern und Prüfen übernimmst du (Annahme). Angabe im Aufruf: $ARGUMENTS

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start learn-promote` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts (Konfiguration, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste.
2. Bei `STOP`: Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du. Prüfe danach die Voraussetzungen dieses Befehls (Schritt 5) anhand der Ausgabe, bevor du weiterliest.
3. Lies vollständig die Dateien unter „LESEN“ (insbesondere Mindestregeln 6 und 7 in `core-rules.md`), die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf. Dokumente im Projekt liest du nur, soweit zur Prüfung auf Projektbezug nötig (zum Erkennen, nicht zum Übernehmen).
4. Lies außerdem vollständig: `docs/00-project/ways-of-working.md`.
5. Voraussetzungen: `docs/00-project/ways-of-working.md` mit bestätigten Erkenntnissen (`LRN`), mindestens eine mit Geltung „allgemein“, die nicht schon als übernommen gekennzeichnet ist; GitHub CLI (`gh --version`, `gh auth status`) und Zugriff auf das Plugin-Repo (`jonazarov/apptrellis`). Gibt es weder eine passende Erkenntnis noch einen Fehler im Plugin (Ablauf 1): melde es und beende den Befehl ohne Änderung. Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

Kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Gesprächsführung nach `conversation.md`.

## Ablauf

1. **Kandidaten ermitteln.** Liste Erkenntnisse mit Geltung „allgemein“ und ohne Kennzeichen „übernommen“ auf (`LRN`-ID, Anlass, Regel). Erkenntnisse mit Geltung „Projekt“ bietest du nicht an. Rückfrage mit Optionen: alle, Auswahl, keine. **Fehler im Plugin:** Nennt der Projektleiter im Aufruf oder auf Rückfrage ein Fehlverhalten des Plugins, nimm es als Kandidaten auf: betroffener Befehl, Fachexperte, Hook oder betroffenes Werkzeug; erwartetes Verhalten; tatsächliches Verhalten; Fassung des Plugins und Plattform. Die Schritte 2 bis 7 gelten dafür wie für eine Erkenntnis; Schritt 8 entfällt.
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
* Nichts ohne Zustimmung des Projektleiters nach außen. Ob eine Erkenntnis Regel wird, entscheidet nicht dieser Befehl, sondern ein Mensch bei der Konsolidierung.
* Erkenntnisse mit Geltung „Projekt“ bleiben im Projekt.

## Folge-Befehle

* `/apptrellis:status` - Stand abrufen
* `/apptrellis:learn-consolidate` - Erkenntnisse zusammenführen (nur im Plugin-Repo, durch den Betreiber)
