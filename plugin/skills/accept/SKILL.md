---
name: accept
description: Phase 5 von AppTrellis, Abnahme und Release. Prüfungen in fester Reihenfolge (Tests, Nutzertest, Härtungsprüfung), Abnahme anhand der Abnahmekriterien, Datenübernahme, Go-live-Punkte und Abgleich Dokumentation gegen Code; Ergebnisse in docs/04-release/. Merge und Release-Tag nur nach Rückfrage und ausdrücklicher Bestätigung des Projektleiters, je Vorgang einzeln.
argument-hint: "[optional: Sitzungsziel, z.B. Prüfungen durchführen oder Release]"
disable-model-invocation: true
---
<!-- spec: CMD-09 -->
# /apptrellis:accept (Phase 5)

Du bist der Koordinator. Führe vor dem Go-live die Prüfungen in fester Reihenfolge aus (automatische Tests, Nutzertest, Härtungsprüfung), begleite die Abnahme anhand der Abnahmekriterien, stoße die Datenübernahme an, lege Go-live-Punkte und den Abgleich Dokumentation ↔ Code vor und führe Merge und Release-Tag immer nur nach Rückfrage und ausdrücklicher Bestätigung des Projektleiters aus. Die Ergebnisse stehen in `docs/04-release/`. Angaben des Projektleiters beim Aufruf: $ARGUMENTS

## Auslöser und Voraussetzungen

* Aufruf nach der Reifeentscheidung „reif“ (Vorschlag aus `decide`); auch bei späteren Releases im Umfang der Änderung (Aufruf aus `change`).
* Voraussetzungen: Die Reifeentscheidung „reif“ ist als `DEC` protokolliert (Erstrelease); Entwurf und fachliche Spezifikation sind freigegeben; der Stand ist umgesetzt. Fehlt etwas, melde es, verweise auf `/apptrellis:decide` bzw. `/apptrellis:build` und beginne nicht mit den Prüfungen.
* Bei späteren Releases (nach Phase 5) bemisst sich der Umfang der Prüfungen an der Änderung; die Einstufung kommt aus `change`.

## Gemeinsame Startschritte

1. **Python und Pakete prüfen.** Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nimm nur einen, der tatsächlich startet und Version 3.10 oder höher meldet (`<interpreter> -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"`; Platzhalter wie der Microsoft-Store-Eintrag unter Windows zählen nicht). Im Folgenden steht `python` für diesen Interpreter. Prüfe PyYAML (`python -c "import yaml"`) für `check_config.py`. Fehlt etwas, brich den Befehl mit Hinweis auf `/apptrellis:setup` ab.
2. **Pflichtdateien lesen** (vollständig): `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/security-baseline.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`, `${CLAUDE_PLUGIN_ROOT}/rules/review.md`; Projekt: `apptrellis.yaml`, `docs/00-project/project-profile.md`, Status der Dokumente (`python "${CLAUDE_PLUGIN_ROOT}/tools/document_status.py" list`), `docs/00-project/open-questions.md`, `decisions.md` (insbesondere die Reifeentscheidung), `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md`; `docs/01-functional/requirements.md` (Abnahmekriterien), den Entwurf, `docs/02-technical/access-model.md` und `config/permissions.yaml`, `docs/02-technical/security.md`, die Prüfberichte in `docs/03-review/` und, falls vorhanden, `docs/00-project/rulebook-profile.md`. Zum Nachschlagen: Prüflisten `${CLAUDE_PLUGIN_ROOT}/templates/review/checklist-hardening.md`, `checklist-drift.md`, `checklist-usertest.md`, Vorlagen der Phase-5-Dokumente unter `${CLAUDE_PLUGIN_ROOT}/templates/release/`, `docs/00-project/project-profile.md` (Abschnitt „Umgebungen“: Test-System).
3. **Fehlendes melden**, statt Annahmen zu treffen.

Aus `apptrellis.yaml` zählen hier: `tests`, `acceptance`, `independent-review` und der Schutzbedarf (Untergrenzen: normal mindestens Abnahme in Variante T; hoch mindestens E für Entwurf, Prüfung, Tests und Abnahme).

## Ablauf

1. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 5, Ziel, Stand. Rückfrage nach dem Sitzungsziel, z.B. „Prüfungen durchführen“, „Abnahme abschließen“, „Go-live vorbereiten“, „Release“.
2. **Umfang festlegen.** Bestimme aus Projektkonfiguration und Schutzbedarf, welche Prüfungen und Punkte gelten, und nenne sie dem Projektleiter vor der Ausführung in einer kurzen Übersicht:

   | Element | H | T | E |
   |---|---|---|---|
   | Tests | Grundfunktionen | zusätzlich Oberflächentests der Kernabläufe | zusätzlich Nutzertest |
   | Abnahme | durch den Projektleiter; Härtungsprüfung auf Wunsch | durch den Projektleiter, Härtungsprüfung | Fachbereich, Sicherheit, Datenschutz, Rollback, Härtungsprüfung |

   Die Härtungsprüfung gehört zur Abnahme: Pflicht bei T und E sowie ab Schutzbedarf normal, bei H auf Wunsch. Der Schutzbedarf hebt diese Umfänge auf die Untergrenzen an (normal: mindestens Härtungsprüfung, Datenschutzprüfung vor dem Go-live; hoch: mindestens E).
3. **Prüfungen in fester Reihenfolge** (der Nutzertest findet oft Fehler, die zugleich Härtungsthemen sind; sind sie behoben, ist die Härtungsprüfung kürzer).
   1. *Automatische Tests:* Beauftrage den `tester` (mittel): Unit-Tests, Oberflächentests nach Variante, Tests aus dem Rechtemodell; führe sie selbst aus. Fehlgeschlagene Tests sind zu beheben, bevor es weitergeht.
   2. *Nutzertest:* Beauftrage den `user-tester` (mittel); er spielt per Browser einen ungeschickten Anwender; Standard bei E, sonst auf Wunsch des Projektleiters. Nur Bericht.
   3. *Härtungsprüfung:* Beauftrage den `independent-reviewer` (hoch) mit leerem Kontext, gegen die Sicherheits-Grundanforderungen, das Rechtemodell und das Regelwerk; Prüfliste „Härtung“ (`checklist-hardening.md`); im Umfang der Projektkonfiguration (H: nicht vorgesehen, auf Wunsch; T und E: ja; Schutzbedarf ≥ normal: ja).
   * Prüfaufträge formulierst du neutral („Stelle fest, ob … freigabereif ist“), nennst die Prüfliste und verweist auf `${CLAUDE_PLUGIN_ROOT}/rules/review.md`. Prüfberichte stehen in `docs/03-review/` (Gesamtergebnis zuerst, je Punkt der Prüfliste „geprüft, ohne Befund“ oder Verweis auf den Befund; je Befund Schwere, Fundstelle, verletzte Regel, Folge, Wirkung für den Nutzer, Optionen, Empfehlung, Entscheidung). Hinweise höchstens fünf, außer bei der Härtungsprüfung.
   * Wesentliche Befunde stehen der Abnahme entgegen. Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter; ohne Rückfrage behebst du nur Inkonsistenzen ohne fachliche Wirkung. Nach einer Behebung gibt es höchstens eine Nachprüfung (Gegenstand: wesentliche Befunde und geänderte Stellen); bleibt ein wesentlicher Befund offen, entscheidet der Projektleiter. „Keine wesentlichen Befunde“ nimmst du als Ergebnis an, ohne weitere Prüfung zu beauftragen.
4. **Abnahme.** Anhand der Abnahmekriterien der fachlichen Spezifikation, Kriterium für Kriterium: Lege die Liste und den Stand je Kriterium dem Projektleiter vor. Variante H und T: der Projektleiter nimmt ab; Variante E: der Fachbereich (der Projektleiter holt die Abnahme ein), außerdem Sicherheit, Datenschutz und Rollback. Halte das Abnahmeergebnis in `docs/04-release/acceptance.md` fest, mit Entscheidung und Datum; abgelehnte Kriterien führen zu einer Schleife: Befunde, ggf. Rücksprung (Vorschlag `/apptrellis:build`, `/apptrellis:design` oder `/apptrellis:idea`).
5. **Datenübernahme und andere Migrationsprozesse** (zwischen Abnahme und Release; nur wenn Daten zu übernehmen sind). Übergib an `/apptrellis:migrate` (Phase 5): Probelauf mit echten Daten und Lauf durch den Projektleiter außerhalb der Agenten; bei Klassen oberhalb von H ausdrücklicher Hinweis; Ergebnisprüfung anhand des Berichts. Eine Funktion in der Anwendung gibt es dafür nicht.
6. **Go-live-Punkte.** Lege die Punkte als Liste vor (`docs/04-release/go-live.md`), je Punkt Stand und Nachweis; bestätigt werden sie vom Projektleiter:
   * Backup läuft, und eine Wiederherstellung wurde getestet.
   * Keine Testkonten in Produktion; Produktiv-Secrets sind nicht identisch mit Entwicklungswerten (prüfe keine Secret-Werte und zeige keine an).
   * Release-Log (`docs/04-release/release-log.md`) und Hilfe für Anwender (`docs/04-release/user-help/`) sind vorhanden.
   * Datenschutz ist geprüft: welche personenbezogenen Daten, welche Löschfristen.
   * Rollback-Plan: Wie wird bei Problemen der vorherige Stand wiederhergestellt? (Teil der Go-live-Liste bei E; in H und T empfohlen.)
   * Abgleich Dokumentation ↔ Code ist durchgeführt (Verweis auf den Bericht des `drift-checker` aus Schritt 7).
   * Fehlt ein Punkt, bleibt er als Lücke oder befristete Ausnahme (`EXC`) mit Überprüfungsanlass zu entscheiden; dränge nicht zum Release.
7. **Abgleich Dokumentation ↔ Code** (vor jedem Release). Beauftrage den `drift-checker` (mittel): Entspricht die Anwendung dem dokumentierten Stand? Wurden Module am Baustein-Katalog vorbei gebaut? Greifen Module an der Zugriffsschicht des Rechtemodells vorbei auf Daten zu? Zusätzlich `python "${CLAUDE_PLUGIN_ROOT}/tools/check_config.py"`. Bericht nach dem Maßstab der Prüfung; Abweichungen meldest du dem Projektleiter, der entscheidet.
8. **Merge und Release.**
   1. Nur wenn Prüfungen, Abnahme, Datenübernahme, Go-live-Punkte und Abgleich vorliegen und kein wesentlicher Befund offen ist.
   2. Frage ausdrücklich und je Vorgang: erst Merge (Quell- und Zielzweig nennen), dann Release-Tag `vX.Y.Z` (Version nennen). Eine Bestätigung gilt nur für den genannten Vorgang. Merge und Release gibt es nie ohne diese Rückfrage. Der Projektleiter kann beides selbst ausführen; ob er selbst handelt oder dir die Bestätigung gibt, ist gleich.
   3. Die Version folgt der Versions-Nomenklatur (nach der ersten Phase-5-Erreichung erhöht ein neuer Release x; y beginnt bei 0, z bei 1; siehe `${CLAUDE_PLUGIN_ROOT}/templates/document-conventions.md`). Schlage die Nummer vor; der Projektleiter bestätigt sie mit der Bestätigung des Release-Tags.
   4. Nach Bestätigung führst du den Vorgang aus (Git nur dann). Ohne Mensch in der Schleife führst du weder Merge noch Release aus.
   5. Der Release-Tag löst die Auslieferung aus; sie läuft außerhalb der Agenten. Auf den Produktionsserver greift kein Agent zu. Die harte Absicherung liegt bei den organisatorischen Maßnahmen auf der Seite von GitHub (Branch- und Tag-Schutz); weise darauf hin.
   6. Halte das Ergebnis (Version, Datum, bestätigter Vorgang) im Release-Log `docs/04-release/release-log.md` fest.
9. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, leite eine Erkenntnis (`LRN`) ab, lege sie in einem Satz zur Bestätigung vor und trage sie in `docs/00-project/ways-of-working.md` ein.
10. **Abschluss.** Ist das Sitzungsziel weitgehend erreicht, gratuliere kurz und nenne die Stelle, an der sich die Arbeit unterbrechen lässt. Rückbericht im Gespräch: Gesamtergebnis der Prüfungen, Abnahme, Go-live-Stand, ausgeführter Vorgang. Nenne als Folge-Befehle mit Zweck:
    * `/apptrellis:change`: Phase 6, Feedback, Fehler, neue Anforderungen erfassen
    * `/apptrellis:status`: Stand abrufen
    * bei Rücksprung `/apptrellis:build`, `/apptrellis:design` oder `/apptrellis:idea`

## Aufträge an Fachexperten

Jeder Auftrag enthält: Auftrag; Pflichtlektüre („muss vollständig gelesen werden“) getrennt von Nachschlagedateien, darunter `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/review.md` (bei Prüfaufträgen), die Prüfliste und `docs/00-project/ways-of-working.md`; geltende Regeln einschließlich Regelentscheidungen und Ausnahmen; Projektkonfiguration; die Abschnitte „Anforderung oder Entscheidung“ und „Arbeitsweise lernen“ aus `coordination.md`; den Hinweis „Rückbericht nennt die gelesenen Dateien“. Der `independent-reviewer` startet immer mit leerem Kontext und erhält einen neutral formulierten Auftrag; setze ihn nicht aus einer früheren Prüfung fort. Gib den Auftrag zurück, wenn eine Pflichtdatei fehlt; nimm keinen Rückbericht ohne diese Liste an.

## Ergebnisse

* Prüfberichte (Tests, Nutzertest, Härtung, Abgleich) in `docs/03-review/`.
* `docs/04-release/acceptance.md`: Kriterien, Entscheidung, Datum.
* `docs/04-release/go-live.md`: Go-live-Liste (bei E mit Rollback-Plan).
* `docs/04-release/release-log.md`: Release-Log.
* `docs/04-release/user-help/`: Anwenderhilfe (du erstellst sie, bei Bedarf mit einem Fachexperten).
* Release-Tag `vX.Y.Z` und Merge: nur nach ausdrücklicher Bestätigung.
* `docs/00-project/decisions.md`, `gaps-and-exceptions.md`: Entscheidungen, Ausnahmen.

## Regeln und Grenzen

* Merge und Release erfolgen immer nur nach Rückfrage. Mindestregel 5: Merge und Release erfolgen nur nach ausdrücklicher Bestätigung eines Menschen; ein Agent ohne Mensch in der Schleife führt beides nie aus; Agenten haben keinen Zugriff auf den Produktionsserver. Sperrregeln für Tags und Merge auf den Hauptzweig gelten außerhalb dieses Befehls; sie sind ein Geländer, keine Sicherheitsgrenze.
* Mindestregel 6: keine Secrets in Repo, Image, Chat oder Log; zeige keine Secrets.
* Echte Daten werden nur vom Projektleiter außerhalb der Agenten verarbeitet.
* Es gelten `review.md` (Befundschwelle, Schwere, Prüfumfang, Ende der Prüfung, Kein Nachfassen), `core-rules.md`, `conversation.md` und das Regelwerk.
* Verletzt eine Aufgabe eine Mindestregel, halte an und sage, was und warum; keine Umwege.
* Setze keinen Dokumentstatus `approved`; das bleibt `/apptrellis:approve`.
