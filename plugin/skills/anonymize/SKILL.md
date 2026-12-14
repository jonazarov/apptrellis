---
name: anonymize
description: "Anonymisiert Screenshots und Daten aus raw/ (nicht im Repo) so, dass nur Fassungen ohne echte Personendaten unter docs/01-functional/ ins Repo gelangen. In allen Phasen nutzbar (Phase 1: Quellen der fachlichen Spezifikation; Phase 4: Testdaten für die Migration)."
argument-hint: "[optional: Dateien in raw/ oder Zweck]"
disable-model-invocation: true
---
<!-- spec: CMD-03 -->
# /apptrellis:anonymize (alle Phasen)

Du bist der Koordinator. Anonymisiere Screenshots und Daten, die der Projektleiter in `raw/` abgelegt hat, so, dass nur Fassungen ohne echte Personendaten ins Repo gelangen (Mindestregel 7). Angaben des Projektleiters beim Aufruf: $ARGUMENTS

## Auslöser und Voraussetzungen

* Aufruf in der Regel auf Verweis aus `idea`, `setup` oder `migrate`, wenn der Projektleiter Daten oder Screenshots einbringen will.
* Voraussetzungen: Der Ordner `raw/` existiert und steht in `.gitignore`; mindestens eine Datei liegt dort; Zusatzpakete für Bilder und Excel-Dateien (Texterkennung u.a.) sind vorhanden. Fehlt etwas, melde es, statt zu raten: fehlende Datei (der Projektleiter legt sie ab), fehlendes Paket (Installation nur nach Rückfrage; Mindestregel 8), fehlender Eintrag in `.gitignore` (vor jeder Weiterarbeit beheben; der Befehl endet sonst mit einer Meldung).
* Ohne Einordnung oder Projektkonfiguration verweise auf `/apptrellis:setup`.

## Gemeinsame Startschritte

1. **Python prüfen.** Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nimm nur einen, der tatsächlich startet und Version 3.10 oder höher meldet (`<interpreter> -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"`; Platzhalter wie der Microsoft-Store-Eintrag unter Windows zählen nicht). Im Folgenden steht `python` für diesen Interpreter. Prüfe außerdem die Zusatzpakete der Anonymisierung (`openpyxl` für Excel-Dateien; `pytesseract` samt Tesseract-Programm für Bilder; Hinweise in `python "${CLAUDE_PLUGIN_ROOT}/tools/anonymize_data.py" --help` und `.../redact_image.py --help`). Fehlt Python, brich den Befehl mit Hinweis auf `/apptrellis:setup` ab; fehlt ein Zusatzpaket, melde es und frage vor jeder Installation nach.
2. **Pflichtdateien lesen** (vollständig): `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`; Projekt: `apptrellis.yaml`, `docs/00-project/project-profile.md`, Status der Dokumente (`python "${CLAUDE_PLUGIN_ROOT}/tools/document_status.py" list`), `docs/00-project/open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md` und, falls vorhanden, `docs/00-project/rulebook-profile.md`.
3. **Fehlendes melden**, statt Annahmen zu treffen. Werte das Regelwerk-Profil aus: Darf das Modell echte Personendaten sehen?

Die Projektkonfiguration wird gelesen; der Ablauf hängt nicht von der Variante ab.

## Ablauf

1. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze (aktuelle Phase des Projekts, Ziel: Anonymisierung, vorhandener Stand; der Befehl gehört in keine feste Phase). Rückfrage nach dem Ziel, z.B. „Daten anonymisieren“, „Screenshots anonymisieren“, „alles aus `raw/`“.
2. **Voraussetzungen prüfen** (siehe oben) und die Dateien in `raw/` auflisten (nur Namen und Art, nicht den Inhalt); Rückfrage mit Optionen, welche verarbeitet werden, und wofür sie dienen (Spezifikation, Migration). Öffne keine Originaldaten; lies in `raw/` nur über die Skripte.
3. **Daten (CSV, Excel, Datenbankauszug).** Beauftrage den Fachexperten `anonymizer` (mittel):
   1. Ein Skript liest nur Spaltenköpfe und Datentypen (`python "${CLAUDE_PLUGIN_ROOT}/tools/inspect_structure.py" <datei>`); der Fachexperte sieht nur die Struktur, keine Werte, und berichtet nur Spaltenköpfe und Datentypen.
   2. Er baut die Zuordnung Spalte → Art des Ersatzwerts (z.B. Name, Datum, Ort, Kennung); du legst sie dem Projektleiter zur Bestätigung vor.
   3. Er startet das lokale Skript (`python "${CLAUDE_PLUGIN_ROOT}/tools/anonymize_data.py" <quelle> --mapping <zuordnung> --out <ziel> --pseudonyms <tabelle>`): Die Werte werden durch synthetische ersetzt; Beziehungen bleiben erhalten (derselbe Wert erhält überall dasselbe Pseudonym, über alle Dateien eines Laufs).
   4. Das Ergebnis liegt unter `docs/01-functional/attachments/`; die Zuordnungstabelle der Pseudonyme bleibt in `raw/` und wird nur über das Skript geschrieben; sie verlässt `raw/` nie.
4. **Screenshots.**
   * Regelfall (das Regelwerk-Profil verbietet das Sehen echter Daten nicht, oder es gibt kein Regelwerk): Beauftrage den `mockup-builder` (mittel); er baut den Screenshot als schematisches Mockup mit erfundenen Daten nach und beschreibt ihn (Ablage unter `docs/01-functional/mockups/`); er rendert das Ergebnis im Browser und prüft es anhand eines Screenshots gegen den Auftrag. Das Original bleibt in `raw/`.
   * Verbietet das Regelwerk-Profil, dass das Modell echte Daten sieht: Der `anonymizer` startet ein lokales Skript, das den Text im Bild per Texterkennung unkenntlich macht (`python "${CLAUDE_PLUGIN_ROOT}/tools/redact_image.py" <bild>`); erst das Ergebnis wird dem Modell gezeigt und unter `docs/01-functional/attachments/` abgelegt. Öffne das Original nie.
   * Screenshots, die im Gespräch eingefügt wurden, liegen dem Modell bereits vor; gilt das Verbot, weise darauf hin, Bilder nur über `raw/` einzugeben.
5. **Ergebnis prüfen.** Zeige dem Projektleiter die Dateipfade der anonymisierten Fassungen (relativ zum Projektverzeichnis) und frage nach ausdrücklicher Bestätigung, dass sie weiterverwendet werden dürfen. Arbeite nur mit den anonymisierten Fassungen weiter.
6. **Vermerk.** Je verarbeiteter Datei ein kurzer Eintrag in `docs/01-functional/intake-notes.md` (Art, Zweck, Ablageort der anonymisierten Fassung; keine Inhalte aus dem Original).
7. **Abschluss.** Rückbericht: Liste der verarbeiteten Dateien (Art, Ergebnisort), Hinweise. Nenne als Folge-Befehle mit Zweck:
   * `/apptrellis:idea`: Phase 1 fortsetzen
   * `/apptrellis:migrate`: Migrationsskript aus anonymisierten Daten (Phase 4)
   * `/apptrellis:status`: Stand abrufen

## Aufträge an Fachexperten

Jeder Auftrag enthält: Auftrag; Pflichtlektüre (`${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `docs/00-project/ways-of-working.md`, bei Regelwerk `docs/00-project/rulebook-profile.md`) getrennt von Nachschlagedateien; geltende Regeln einschließlich Regelentscheidungen und Ausnahmen; Projektkonfiguration; die Abschnitte „Anforderung oder Entscheidung“ und „Arbeitsweise lernen“ aus `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`; den Hinweis „Rückbericht nennt die gelesenen Dateien“. Gib einen Auftrag ohne gelistete Pflichtdatei zurück und nimm keinen Rückbericht ohne diese Liste an. Mockups werden vom Fachexperten im Browser gerendert und geprüft; der Rückbericht nennt, was geprüft wurde.

## Ergebnisse

* `docs/01-functional/attachments/`: anonymisierte Daten und Bilder, je Datei mit Herkunftsangabe (ohne Inhalt des Originals).
* `docs/01-functional/mockups/`: nachgebaute Screenshots (Regelfall), mit Status.
* `raw/`: Originale und Zuordnungstabelle der Pseudonyme; nie im Repo.
* `docs/01-functional/intake-notes.md`: Vermerke.

## Regeln und Grenzen

* Mindestregel 7: Echte Personendaten gelangen nie ins Repo, in den Prototyp oder in Tests. Der Hook, der das Hinzufügen von Dateien aus `raw/` zu Git verhindert, ist die technische Absicherung; `raw/` bleibt in `.gitignore`.
* Bei Daten sieht das Modell nur die Struktur.
* Der Befehl führt nur lokale Skripte aus; Zusatzpakete werden nicht ohne Rückfrage installiert (Mindestregel 8).
* Es gelten `core-rules.md` und `conversation.md`.
