---
status: approved
version: 1.2.1
date: 2026-12-16
---

# CMD-09 accept

Ziel in `plugin/`: `skills/accept/SKILL.md`. Aufruf: `/apptrellis:accept`.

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

Phase 5: Vor dem Go-live führt der Befehl die Prüfungen in fester Reihenfolge aus (automatische Tests, Nutzertest, Härtungsprüfung), begleitet die Abnahme anhand der Abnahmekriterien, stößt die Datenübernahme an, legt Go-live-Punkte und den Abgleich Dokumentation ↔ Code vor und führt Merge und Release-Tag immer nur nach Rückfrage und ausdrücklicher Bestätigung des Projektleiters aus. Die Ergebnisse stehen in `docs/04-release/`.

## Quellen

* Konzept: Phase 5 (Prüfungen, Abnahme, Datenübernahme, Go-live-Punkte, Release); Projektklassen (Tabelle: Tests, Abnahme, Unabhängige Prüfung); Schutzbedarf (Untergrenzen); Unabhängige Prüfung (Maßstab, Abgleich Dokumentation ↔ Code); Mindestregeln 5 und 6; Versions-Nomenklatur; Phase 6 (spätere Releases).
* KI-Umsetzung: 3.3 (`accept`, letzter Absatz), 3.4 (`tester`, `user-tester`, `independent-reviewer`, `drift-checker`), 3.6, 5 (Prüfbericht, Git), 6 (Merge und Release), 7.3, 7.4.

## Auslöser und Voraussetzungen

* Auslöser: Aufruf `/apptrellis:accept`, nach der Reifeentscheidung „reif“ (Vorschlag aus `decide`); auch bei späteren Releases im Umfang der Änderung (Aufruf aus `change`).
* Voraussetzungen: Die Reifeentscheidung „reif“ ist als `DEC` protokolliert (Erstrelease); Entwurf und fachliche Spezifikation sind freigegeben; der Stand ist umgesetzt. Fehlt etwas, meldet der Befehl es und verweist auf `/apptrellis:decide` bzw. `/apptrellis:build`.
* Bei späteren Releases (nach Phase 5) bemisst sich der Umfang der Prüfungen an der Änderung; die Einstufung kommt aus `change`.

## Eingaben

* Pflichtlektüre des Koordinators: die Leseliste aus `tools/brief.py start accept` (TOL-09; Lesetabelle `rules/reading.yaml`): `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`; `requirements.md` (Abnahmekriterien), Entwurf, `access-model.md` und `config/permissions.yaml`, `security.md`, `rulebook-profile.md` (falls vorhanden), Prüfberichte in `docs/03-review/`, Reifeentscheidung (`decisions.md`). Vor dem ersten Auftrag an einen Fachexperten `rules/delegation.md`, vor einem Prüfauftrag und beim Auswerten eines Prüfberichts `rules/findings.md`; `rules/security-baseline.md` zum Nachschlagen. Prüfaufträge verweisen auf `rules/review.md` (Pflichtlektüre des Prüfers).
* Nachschlagen: Prüflisten (Härtung, Abgleich), Vorlagen der Phase-5-Dokumente (TPL-10), `project-profile.md` (Abschnitt „Umgebungen“: Test-System).
* Angaben des Projektleiters: Abnahme (in E durch den Fachbereich, Sicherheit, Datenschutz und Rollback), Bestätigung der Go-live-Punkte, Bestätigung von Merge und Release-Tag, Entscheidungen zu Befunden.
* Projektkonfiguration: `tests`, `acceptance`, `independent-review`, Schutzbedarf (Untergrenzen: normal mindestens Abnahme in Variante T; hoch mindestens E für Entwurf, Prüfung, Tests und Abnahme).

## Ablauf

1. **Start.** Der Koordinator sucht einen Interpreter ab Python 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet; findet er keinen, bricht er ab und verweist auf `/apptrellis:setup`) und führt `tools/brief.py start accept` aus (TOL-09). Die Ausgabe nennt Voraussetzungen (Zeilen `STOP`, `HINWEIS`), den Stand des Projekts in Kurzform (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste; er liest die Dateien unter „LESEN“ vollständig, die weiteren Listen erst zu ihrem Anlass. Die Prüfung von PyYAML und der Zusatzpakete entfällt; `brief.py` meldet sie als `HINWEIS`. Die einzelnen Register und Regeldateien liest er darüber hinaus nur bei Bedarf. Zusätzlich liest er die befehlsspezifischen Projektdateien (siehe Eingaben), insbesondere die Reifeentscheidung. Fehlende Voraussetzungen meldet er, statt Annahmen zu treffen.
2. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 5, Ziel, Stand. Rückfrage nach dem Sitzungsziel, z.B. „Prüfungen durchführen“, „Abnahme abschließen“, „Go-live vorbereiten“, „Release“.
3. **Umfang festlegen.** Aus der Projektkonfiguration und dem Schutzbedarf bestimmt der Koordinator, welche Prüfungen und Punkte gelten, und nennt sie dem Projektleiter in einer kurzen Übersicht:

   | Element | H | T | E |
   |---|---|---|---|
   | Tests | Grundfunktionen | zusätzlich Oberflächentests der Kernabläufe | zusätzlich Nutzertest |
   | Abnahme | durch den Projektleiter; Härtungsprüfung auf Wunsch | durch den Projektleiter, Härtungsprüfung | Fachbereich, Sicherheit, Datenschutz, Rollback, Härtungsprüfung |

   Die Härtungsprüfung gehört zur Abnahme (A-04): Pflicht bei T und E sowie ab Schutzbedarf normal, bei H auf Wunsch. Der Schutzbedarf hebt diese Umfänge auf die Untergrenzen an (normal: mindestens Härtungsprüfung, Datenschutzprüfung vor dem Go-live; hoch: mindestens E).
4. **Prüfungen in fester Reihenfolge.** Die Reihenfolge hat einen Grund: Der Nutzertest findet oft Fehler, die zugleich Härtungsthemen sind; sind sie behoben, ist die Härtungsprüfung kürzer.
   1. *Automatische Tests:* `tester` beauftragen (Unit-Tests, Oberflächentests nach Variante, Tests aus dem Rechtemodell); der Koordinator führt sie aus. Fehlgeschlagene Tests sind zu beheben, bevor es weitergeht.
   2. *Nutzertest:* `user-tester` beauftragen; er spielt per Browser einen ungeschickten Anwender; Standard bei E, sonst auf Wunsch des Projektleiters. Nur Bericht.
   3. *Härtungsprüfung:* `independent-reviewer` beauftragen, mit leerem Kontext, gegen die Sicherheits-Grundanforderungen, das Rechtemodell und das Regelwerk; Prüfliste „Härtung“; im Umfang der Projektkonfiguration (H: nicht vorgesehen, auf Wunsch; T und E: ja; Schutzbedarf ≥ normal: ja).
   * Prüfaufträge sind neutral formuliert („Stelle fest, ob … freigabereif ist“), nennen die Prüfliste und verweisen auf `rules/review.md` (der Koordinator liest vorher `rules/findings.md`). Prüfberichte stehen in `docs/03-review/` (Gesamtergebnis, je Punkt der Prüfliste „geprüft, ohne Befund“ oder Verweis auf den Befund; je Befund Schwere, Fundstelle, verletzte Regel, Folge, Wirkung für den Nutzer, Optionen, Empfehlung, Entscheidung). Hinweise höchstens fünf, außer bei der Härtungsprüfung.
   * Wesentliche Befunde stehen der Abnahme entgegen. Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter; ohne Rückfrage behebt der Koordinator nur Inkonsistenzen ohne fachliche Wirkung. Nach einer Behebung gibt es höchstens eine Nachprüfung (Gegenstand: wesentliche Befunde und geänderte Stellen); bleibt ein wesentlicher Befund offen, entscheidet der Projektleiter. „Keine wesentlichen Befunde“ wird als Ergebnis angenommen, ohne weitere Prüfung zu beauftragen.
5. **Abnahme.** Anhand der Abnahmekriterien der fachlichen Spezifikation, Kriterium für Kriterium: Die Liste und der Stand je Kriterium werden dem Projektleiter vorgelegt. Variante H und T: der Projektleiter nimmt ab; Variante E: der Fachbereich (der Projektleiter holt die Abnahme ein), außerdem Sicherheit, Datenschutz und Rollback. Das Abnahmeergebnis wird in `docs/04-release/acceptance.md` festgehalten, mit Entscheidung und Datum; abgelehnte Kriterien führen zu einer Schleife: Befunde, ggf. Rücksprung (Vorschlag `/apptrellis:build`, `/apptrellis:design` oder `/apptrellis:idea`).
6. **Datenübernahme und andere Migrationsprozesse** (zwischen Abnahme und Release; nur wenn Daten zu übernehmen sind). Der Koordinator übergibt an `/apptrellis:migrate` (Phase 5): Probelauf mit echten Daten und Lauf durch den Projektleiter außerhalb der Agenten; bei Klassen oberhalb von H ausdrücklicher Hinweis; Ergebnisprüfung anhand des Berichts. Eine Funktion in der Anwendung gibt es dafür nicht.
7. **Go-live-Punkte.** Der Koordinator legt die Punkte als Liste vor (`docs/04-release/go-live.md`), je Punkt Stand und Nachweis; bestätigt werden sie vom Projektleiter:
   * Backup läuft, und eine Wiederherstellung wurde getestet.
   * Keine Testkonten in Produktion; Produktiv-Secrets sind nicht identisch mit Entwicklungswerten (der Koordinator prüft keine Secret-Werte und zeigt keine an).
   * Release-Log (`docs/04-release/release-log.md`) und Hilfe für Anwender (`docs/04-release/user-help/`) sind vorhanden.
   * Datenschutz ist geprüft: welche personenbezogenen Daten, welche Löschfristen.
   * Rollback-Plan: Wie wird bei Problemen der vorherige Stand wiederhergestellt? (Teil der Go-live-Liste bei E, A-07)
   * Abgleich Dokumentation ↔ Code ist durchgeführt (Verweis auf den Bericht des `drift-checker` aus Schritt 8; Entscheidung des Projektleiters, 3g).
   * Fehlt ein Punkt, bleibt er als Lücke oder befristete Ausnahme (`EXC`) mit Überprüfungsanlass zu entscheiden; der Koordinator drängt nicht zum Release.
8. **Abgleich Dokumentation ↔ Code** (vor jedem Release). `drift-checker` beauftragen: Entspricht die Anwendung dem dokumentierten Stand? Wurden Module am Baustein-Katalog vorbei gebaut? Greifen Module an der Zugriffsschicht des Rechtemodells vorbei auf Daten zu? Zusätzlich `tools/check_config.py`. Bericht nach dem Maßstab der Prüfung; Abweichungen meldet der Koordinator dem Projektleiter, der entscheidet.
9. **Merge und Release.**
   1. Nur wenn Prüfungen, Abnahme, Datenübernahme, Go-live-Punkte und Abgleich vorliegen und kein wesentlicher Befund offen ist.
   2. Der Koordinator fragt ausdrücklich und je Vorgang: erst Merge (Quell- und Zielzweig nennen; bei einem Change der Phase 6 der Zweig `change/<CHG-ID>` nach `main`; liegt `main` inzwischen vor dem Zweig, wird der Zweig zuerst auf den Stand von `main` gebracht und ein dadurch geänderter Phasenschritt erneut freigegeben, W-19), dann Release-Tag `vX.Y.Z` (Version nennen). Eine Bestätigung gilt nur für den genannten Vorgang. Merge und Release gibt es nie ohne diese Rückfrage. Der Projektleiter kann beides selbst ausführen; ob er selbst handelt oder dem Agenten die Bestätigung gibt, ist gleich.
   3. Die Version folgt der Versions-Nomenklatur (nach der ersten Phase-5-Erreichung erhöht ein neuer Release x; y beginnt bei 0, z bei 1). Der Koordinator schlägt die Nummer vor; der Projektleiter bestätigt.
   4. Nach Bestätigung führt der Koordinator den Vorgang aus. Ohne Mensch in der Schleife führt der Befehl weder Merge noch Release aus.
   5. Der Release-Tag löst die Auslieferung aus; sie läuft außerhalb der Agenten. Auf den Produktionsserver greift kein Agent zu. Die harte Absicherung liegt bei den organisatorischen Maßnahmen auf der Seite von GitHub (Branch- und Tag-Schutz); darauf weist der Koordinator hin.
   6. Das Ergebnis (Version, Datum, bestätigter Vorgang) wird im Release-Log (`docs/04-release/release-log.md`) festgehalten.
10. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, wird eine `LRN` abgeleitet, bestätigt und eingetragen.
11. **Abschluss.** Gratulation und Unterbrechungsstelle bei weitgehend erreichtem Sitzungsziel. Folge-Befehle mit Zweck: `/apptrellis:change` (Phase 6: Feedback, Fehler, neue Anforderungen erfassen), `/apptrellis:status`, bei Rücksprung `/apptrellis:build`, `/apptrellis:design` oder `/apptrellis:idea`.

## Ergebnisse

| Datei | Status |
|---|---|
| Prüfberichte (Tests, Nutzertest, Härtung, Abgleich) | `docs/03-review/` |
| Abnahmeergebnis | `docs/04-release/acceptance.md`: Kriterien, Entscheidung, Datum |
| Go-live-Liste | `docs/04-release/go-live.md` (bei E mit Rollback-Plan) |
| Release-Log | `docs/04-release/release-log.md` |
| Anwenderhilfe | `docs/04-release/user-help/` |
| Release-Tag `vX.Y.Z` und Merge | nur nach ausdrücklicher Bestätigung |
| `docs/00-project/decisions.md`, `gaps-and-exceptions.md` | Entscheidungen, Ausnahmen |

Rückbericht im Gespräch: Gesamtergebnis der Prüfungen, Abnahme, Go-live-Stand, ausgeführter Vorgang.

## Regeln und Grenzen

* Merge und Release erfolgen immer nur nach Rückfrage (A-01: keine Autonomiestufen). Mindestregel 5: Merge und Release erfolgen nur nach ausdrücklicher Bestätigung eines Menschen; ein Agent ohne Mensch in der Schleife führt beides nie aus; Agenten haben keinen Zugriff auf den Produktionsserver. Sperrregeln für Tags und Merge auf den Hauptzweig gelten außerhalb dieses Befehls; sie sind ein Geländer, keine Sicherheitsgrenze.
* Mindestregel 6: keine Secrets in Repo, Image, Chat oder Log.
* Echte Daten werden nur vom Projektleiter außerhalb der Agenten verarbeitet.
* Es gelten `rules/review.md` (Befundschwelle, Schwere, Prüfumfang, Ende der Prüfung, Kein Nachfassen), `rules/core-rules.md`, `rules/conversation.md`, das Regelwerk.
* Verletzt eine Aufgabe eine Mindestregel, hält der Koordinator an und sagt, was und warum; keine Umwege.
* Aufträge an Fachexperten nach `rules/delegation.md`: Pflichtlektüre (nur Projektdateien; die Plugin-Pflichtlektüre steht in der Datei des Fachexperten) getrennt von Nachschlagedateien, Regeln, Projektkonfiguration; Rückbericht nennt gelesene Dateien; Prüfaufträge neutral.
* Der Befehl setzt keinen Freigabestand; das bleibt `/apptrellis:approve`.

## Modellklasse und Werkzeuge

* Fachexperten: `tester` (mittel), `user-tester` (mittel), `independent-reviewer` (hoch), `drift-checker` (mittel); Datenübernahme über `migrate` (`migration-expert`, mittel).
* Werkzeuge (Plattformbegriffe): Datei lesen und schreiben, Befehl ausführen (Tests, `tools/check_config.py`, Git für Merge und Tag nur nach Bestätigung), Rückfrage mit Optionen und ausdrücklicher Bestätigung, Fachexperten beauftragen, Browser (Nutzertest).

## Abnahme

1. Ohne Reifeentscheidung „reif“ (Erstrelease) beginnt der Befehl nicht mit den Prüfungen, sondern verweist auf `/apptrellis:decide`.
2. Der Umfang folgt der Projektkonfiguration und den Untergrenzen des Schutzbedarfs und wird dem Projektleiter vor der Ausführung genannt.
3. Die Prüfungen laufen in der Reihenfolge Tests, Nutzertest, Härtungsprüfung; der Nutzertest ist bei E Standard.
4. Der `independent-reviewer` startet mit leerem Kontext und erhält einen neutral formulierten Auftrag mit Prüfliste und Verweis auf `rules/review.md`.
5. Prüfberichte nennen zuerst das Gesamtergebnis, je Prüflistenpunkt „geprüft, ohne Befund“ oder den Befund; Befunde enthalten Schwere, Fundstelle, verletzte Regel, Folge, Wirkung für den Nutzer, Optionen, Empfehlung; Hinweise höchstens fünf (Härtung ohne Grenze).
6. Befunde mit Wirkung für den Nutzer werden dem Projektleiter vorgelegt; nach einer Behebung gibt es höchstens eine Nachprüfung; „keine wesentlichen Befunde“ löst keine weitere Prüfung aus.
7. Die Abnahme erfolgt Kriterium für Kriterium anhand der fachlichen Spezifikation; in E durch den Fachbereich, einschließlich Sicherheit, Datenschutz und Rollback.
8. Sind Daten zu übernehmen, folgt die Datenübernahme nach der Abnahme und vor dem Release über `migrate`; mit dem Hinweis, dass der Lauf mit echten Daten außerhalb der Agenten erfolgt (bei Klassen oberhalb von H).
9. Die Go-live-Punkte (Backup mit getesteter Wiederherstellung, keine Testkonten, Produktiv-Secrets abweichend von Entwicklungswerten, Release-Log und Anwenderhilfe, Datenschutz mit Löschfristen) werden einzeln vorgelegt; bei E zusätzlich Rollback-Plan; sie stehen in `docs/04-release/go-live.md`.
10. Der `drift-checker` und `tools/check_config.py` laufen vor jedem Release.
11. Merge und Release-Tag werden einzeln, ausdrücklich und unter Nennung des Vorgangs erfragt und nur nach Bestätigung ausgeführt; ohne Bestätigung wird keiner von beiden ausgeführt.
12. Der Befehl greift nicht auf den Produktionsserver zu und zeigt keine Secrets.
13. Eröffnung, Sitzungsziel und Folge-Befehle sind vorhanden.

## Annahmen und offene Punkte

* Annahme: Nutzertest in Variante T und H nur auf Wunsch (das Konzept nennt ihn als Standard bei E).
* Erledigt (A-07): Abnahmeergebnis, Go-live-Liste, Release-Log und Anwenderhilfe liegen in `docs/04-release/`; Prüfberichte in `docs/03-review/`.
* Erledigt (A-07): Der Rollback-Plan ist Teil der Go-live-Liste bei E; in H und T empfohlen (Annahme).
* Erledigt (A-04): Die Härtungsprüfung gehört zur Abnahme; Pflicht bei T und E sowie ab Schutzbedarf normal, bei H auf Wunsch.
* Annahme: Der Koordinator schlägt die Versionsnummer vor, der Projektleiter bestätigt sie mit der Bestätigung des Release-Tags.
* Erledigt (A-07): Ort von Release-Log und Anwenderhilfe ist `docs/04-release/`. Offen bleibt, wer die Anwenderhilfe erstellt (Annahme: Koordinator, bei Bedarf mit einem Fachexperten).
* Offen: Ausführung der Wiederherstellungsprüfung (Backup) ohne Zugriff der Agenten auf den Produktionsserver: Der Projektleiter bestätigt; ein Nachweis ist nicht definiert.
* Erledigt (A-01): Autonomiestufen entfallen; Merge und Release immer nur mit Rückfrage.
* Offen: Prüflisten „Härtung“ und „Abgleich“ (KI-Umsetzung 9, Nr. 12); Test der Sperrregeln unter Windows (Nr. 3).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-01 (Autonomiestufe entfernt), A-04 (Härtungsprüfung zur Abnahme), A-07 (`docs/04-release/`, Rollback-Plan bei E) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: U-3: Abgleich auch als Go-live-Punkt |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Aufträge nach `rules/delegation.md` und `rules/agent-contract.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.2.1 | 2026-12-16 | W-19: Merge eines Change vom Zweig `change/<CHG-ID>` nach `main`; freigegeben durch den Projektleiter |
