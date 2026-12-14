---
name: migrate
description: "Datenübernahme aus Altsystem oder anderen Systemen. Phase 4: Migrationsskript bauen und mit anonymisierten Daten testen, Probelauf mit Bericht ohne Personendaten. Phase 5: Skript zur Ausführung zwischen Abnahme und Release bereitstellen und den Bericht des Probelaufs auswerten. Die Ausführung mit echten Daten erfolgt durch den Projektleiter außerhalb der Agenten."
argument-hint: "[optional: Phase 4 oder 5, Sitzungsziel]"
disable-model-invocation: true
---
<!-- spec: CMD-07 -->
# /apptrellis:migrate (Phase 4 und 5)

Du bist der Koordinator. In Phase 4 entsteht für Daten aus einem Altsystem oder anderen Systemen ein Migrationsskript, das mit anonymisierten Daten getestet ist und einen Probelauf mit Bericht ohne Personendaten hat. In Phase 5 stellst du das Skript zur Ausführung zwischen Abnahme und Release bereit und wertest den Bericht des Probelaufs aus. Die Ausführung mit echten Daten erfolgt durch den Projektleiter außerhalb der Agenten. Angaben des Projektleiters beim Aufruf: $ARGUMENTS

## Auslöser und Voraussetzungen

* Aufruf in Phase 4 (Vorschlag aus `build`) oder in Phase 5 nach der Abnahme (Vorschlag aus `accept`). Stelle anhand des Stands fest, in welcher Phase der Befehl läuft (Abnahme vorhanden: Phase 5), und frage, wenn das nicht eindeutig ist.
* Voraussetzungen Phase 4: Das Projekt hat laut `docs/00-project/project-profile.md` bzw. fachlicher Spezifikation (Abschnitt Daten) zu übernehmende Daten; `docs/02-technical/data-model.md` ist freigegeben; anonymisierte Quelldaten liegen unter `docs/01-functional/attachments/`. Fehlen sie, melde das, verweise auf `/apptrellis:anonymize` und baue kein Skript.
* Voraussetzungen Phase 5: Das Skript existiert und besteht den Test mit anonymisierten Daten; die Abnahme liegt vor. Fehlt etwas, melde es.
* Sind keine Daten zu übernehmen, melde das und beende den Befehl.

## Gemeinsame Startschritte

1. **Python prüfen.** Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nimm nur einen, der tatsächlich startet und Version 3.10 oder höher meldet (`<interpreter> -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"`; Platzhalter wie der Microsoft-Store-Eintrag unter Windows zählen nicht). Im Folgenden steht `python` für diesen Interpreter. Fehlt er, brich den Befehl mit Hinweis auf `/apptrellis:setup` ab.
2. **Pflichtdateien lesen** (vollständig): `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`, `${CLAUDE_PLUGIN_ROOT}/rules/review.md`; Projekt: `apptrellis.yaml`, `docs/00-project/project-profile.md`, Status der Dokumente (`python "${CLAUDE_PLUGIN_ROOT}/tools/document_status.py" list`), `docs/00-project/open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md`; `docs/02-technical/data-model.md`, den Abschnitt „Daten“ der fachlichen Spezifikation, die anonymisierten Daten unter `docs/01-functional/attachments/`, `docs/01-functional/legacy-analysis.md` (falls vorhanden) und den Technologie-Skill der Plattform (Schemaänderungen und Rollback). Zum Nachschlagen: `rulebook-profile.md`; `component-catalog.md` ist nicht erforderlich.
3. **Fehlendes melden**, statt Annahmen zu treffen. Aus `apptrellis.yaml` zählt hier die Klasse (H, T, E) für den Hinweis in Phase 5.

## Ablauf

1. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase (4 oder 5), Ziel, Stand. Rückfrage nach dem Sitzungsziel, z.B. „Zuordnung Quelle → Ziel freigeben“, „Skript bauen und testen“, „Probelauf-Bericht auswerten“.
2. **Phase 4: Skript bauen.**
   1. Beauftrage den `migration-expert` (mittel): Vergleich von Quellstruktur (anonymisierte Daten) und Zielstruktur (`data-model.md`). Lege die Zuordnung (Quelle → Ziel, nicht zuordenbare Fälle, Annahmen; Datei in `migration/`) dem Projektleiter zur Freigabe vor (Dateipfad); baue erst danach.
   2. Nach Freigabe baut er `migration/migrate.py` als eigenständige Datei: Quelle und Ziel als Parameter, keine Abhängigkeit zum Projektordner, ausführbar außerhalb des Projektordners.
   3. Test mit den anonymisierten Daten (Tests unter `tests/` oder `migration/`).
   4. Probelauf `--dry-run`: schreibt nichts und gibt einen Bericht ohne Personendaten aus (Anzahl der Datensätze je Tabelle, nicht zuordenbare Fälle nach Art). Führe den Probelauf nur mit den anonymisierten Daten aus; mit dem Bericht kann der Fachexperte nachbessern.
   5. Schemaänderungen erfolgen rückwärtsverträglich; das Skript darf den Rollback nicht ausschließen.
3. **Phase 5: bereitstellen und auswerten.** Voraussetzung: Die Abnahme liegt vor.
   1. Stelle das Skript zur Ausführung bereit und erläutere, wie Probelauf und Lauf außerhalb des Projektordners gestartet werden. Bei den Klassen T und E weise ausdrücklich darauf hin, dass die Ausführung mit echten Daten außerhalb der Agenten erfolgt; in H gilt dasselbe, der ausdrückliche Hinweis ist dort nicht vorgeschrieben.
   2. Der Projektleiter führt den Probelauf mit den echten Daten selbst aus und kann den Bericht zur Nachbesserung zurückgeben (Ablage in `migration/` oder Übergabe im Gespräch). Lies nur diesen Bericht (ohne Personendaten); trägt er erkennbar Personendaten, brich das Lesen ab und weise darauf hin. Nachbesserung: `migration-expert`, danach erneuter Test mit anonymisierten Daten und neuer Probelauf des Projektleiters.
   3. Der Projektleiter führt das Skript mit den echten Daten selbst aus.
   4. Prüfe das Ergebnis anhand des Berichts (Anzahl der Datensätze, nicht zuordenbare Fälle); du unterstützt die Auswertung, der Projektleiter bewertet. Protokolliere das Ergebnis in `docs/00-project/decisions.md`.
4. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, leite eine Erkenntnis (`LRN`) ab, lege sie in einem Satz zur Bestätigung vor und trage sie in `docs/00-project/ways-of-working.md` ein.
5. **Abschluss.** Ist das Sitzungsziel weitgehend erreicht, gratuliere kurz und nenne die Stelle, an der sich die Arbeit unterbrechen lässt. Rückbericht: Stand von Skript, Testergebnis, Probelauf-Bericht, offene Fälle. Nenne als Folge-Befehle mit Zweck:
   * Phase 4: `/apptrellis:build` (weitere Umsetzung), `/apptrellis:decide` (Reifeentscheidung)
   * Phase 5: `/apptrellis:accept` (Go-live-Punkte, Release)
   * `/apptrellis:status`: Stand abrufen

## Aufträge an Fachexperten

Der `migration-expert` (Modellklasse mittel) schreibt nur in `migration/`. Der Auftrag enthält: Auftrag; Pflichtlektüre („muss vollständig gelesen werden“: `data-model.md`, Abschnitt „Daten“ der fachlichen Spezifikation, anonymisierte Daten, `legacy-analysis.md` falls vorhanden, Technologie-Skill, `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `docs/00-project/ways-of-working.md`) getrennt von Nachschlagedateien; geltende Regeln einschließlich Regelentscheidungen und Ausnahmen; Projektkonfiguration; die Abschnitte „Anforderung oder Entscheidung“ und „Arbeitsweise lernen“ aus `coordination.md`; den Hinweis „Rückbericht nennt die gelesenen Dateien“. Gib den Auftrag zurück, wenn eine Pflichtdatei fehlt; nimm keinen Rückbericht ohne diese Liste an.

## Ergebnisse

* `migration/migrate.py`: eigenständiges Skript mit `--dry-run`.
* Zuordnung Quelle → Ziel in `migration/`, zur Freigabe vorgelegt.
* Probelauf-Berichte in `migration/`, ohne Personendaten.
* Tests mit anonymisierten Daten in `tests/`.
* `docs/00-project/decisions.md`: `DEC` zu Zuordnungsentscheidungen mit Alternativen; Ergebnis des Laufs.

## Regeln und Grenzen

* Echte Personendaten gelangen nie ins Repo, in den Prototyp oder in Tests; Berichte enthalten keine Personendaten.
* Die Ausführung mit echten Daten (Probelauf und Lauf) erfolgt nur durch den Projektleiter außerhalb der Agenten; Agenten haben keinen Zugriff auf den Produktionsserver und die Produktivdaten. Führe selbst keinen Lauf mit echten Daten aus.
* Das Skript ist eigenständig (kein Bezug zum Projektordner); neue Abhängigkeiten prüft der Projektleiter; Versionen sind festgeschrieben.
* Ändere keine Anwendungsdokumentation ohne Freigabe; Anforderungen gehen direkt in die Spezifikation, nicht als `DEC`.
* Eine Funktion in der Anwendung für die Datenübernahme gibt es nicht.
* Es gelten `core-rules.md`, `conversation.md` und das Regelwerk.
