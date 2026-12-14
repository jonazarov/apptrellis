---
status: approved
version: 1.2.0
date: 2026-12-14
---

# CMD-11 `/apptrellis:approve`

Ziel in `plugin/`: `skills/approve/SKILL.md`

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Ablauf](#ablauf)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Modellklasse und Werkzeuge](#modellklasse-und-werkzeuge)
9. [Wortlaut](#wortlaut)
10. [Abnahme](#abnahme)
11. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)
12. [Änderungsprotokoll](#änderungsprotokoll)

## Zweck

Freigabe eines Dokuments, auch einzelner Dateien oder Gruppen von Dateien wie Baustein- oder Oberflächen-Mockups (Phase 1, 2, 3, 4, 6 und alle weiteren): zurückgestellte Fragen aufgreifen, Prüfbericht einholen, Freigabevorlage zeigen (Status `submitted`) und den Status nur nach ausdrücklicher Zustimmung des Projektleiters auf `approved` setzen. Der einzige Weg, auf dem `submitted` und `approved` entstehen (B-02, B-16).

## Quellen

* Konzept: Querschnittsthemen „Unabhängige Prüfung“ (Prüf-Experte, Maßstab der Prüfung, Umgang mit Prüfbefunden, Entscheidungsvorlagen, Vollständigkeit bei Revisionen), „Entscheidungsprotokoll und offene Fragen“, „Status und Versionierung“; Phase 1 Schritte 3 bis 6; Phase 2 „Freigabe“; Phase 3 (Prüfung entfällt im Prototyp); Phase 6 Schnellspur; Mindestregeln 2, 8, 9; Projektklassen (Zeile Unabhängige Prüfung), Schutzbedarf; Entscheidungen A-03, A-06, B-02, B-06, B-09, B-16.
* KI-Umsetzung: 3.2 (Aufträge an Fachexperten, Regeln für den Koordinator), 3.3 (`approve`), 3.4, 5 (Status, Versionen, Offene Fragen, Prüfbericht, Git), 6 (Absicherung), 7.1.

## Auslöser und Voraussetzungen

* Auslöser: Befehl des Projektleiters, in der Regel am Ende einer Bearbeitung; Folge-Befehl vieler anderer Befehle.
* Voraussetzung: Das Dokument trägt Status `draft` oder `submitted`, Version und Datum. Fehlt der Kopf oder liegt es bereits `approved` ohne neue Version vor, meldet der Befehl das und bricht ab.
* Wird kein Dokument genannt, bietet der Befehl die Dokumente mit Status `draft` oder `submitted` zur Auswahl an (Rückfrage mit Optionen).
* Der Befehl nimmt auch einzelne Dateien oder Gruppen von Dateien an (Teilfreigabe, z.B. Baustein-Mockups, Oberflächen-Mockups); Prüfung und Freigabevorlage beziehen sich dann auf diese Auswahl (B-02).

## Eingaben

* Start (KI-Umsetzung 3.3, letzter Absatz): `tools/brief.py start approve` (TOL-09) prüft Voraussetzungen (Zeilen `STOP`, `HINWEIS`; PyYAML als Zusatzpaket) und gibt den Stand des Projekts in Kurzform aus (Konfiguration, Prozesselement `independent-review`, Untergrenzen, Status der Dokumente, offene und zurückgestellte Fragen, Lücken und Ausnahmen, Regelentscheidungen); fehlende Voraussetzungen werden gemeldet, statt Annahmen zu treffen.
* Pflichtlektüre: die Leseliste aus der Ausgabe (Lesetabelle `rules/reading.yaml`: `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`, `docs/00-project/ways-of-working.md`, soweit Einträge vorhanden) und das zu prüfende Dokument. Vor dem ersten Auftrag an einen Fachexperten: `rules/delegation.md`; vor dem Prüfauftrag und beim Umgang mit dem Prüfbericht: `rules/findings.md`. Register unter `docs/00-project/` (z.B. `open-questions.md`) und `rules/process-elements.yaml` liest der Koordinator nur bei Bedarf bzw. gar nicht (die Ausgabe von `brief.py` enthält den Stand).
* Nachschlagen: Prüfliste je Art des Ergebnisses (`templates/`), bei Revision der fachlichen Spezifikation die Vorversion und `intake-notes.md`.
* Projektkonfiguration: Element `independent-review` (Variante laut Ausgabe von `brief.py`; H: auf Wunsch, empfohlen für Rechte- und Sichtbarkeitsregeln; T: fachliche Spezifikation und riskante Änderungen wie Anmeldung, Rechte, Migration; E: vor jeder Freigabe), Untergrenzen des Schutzbedarfs.

## Ablauf

1. **Startschritte.** Start über `tools/brief.py` ausführen. Dokument und Art des Ergebnisses bestimmen (fachliche Spezifikation, technische Spezifikation, Mockups, Konfiguration, Code, Härtung, Abgleich).
2. **Zurückgestellte Fragen.** Offene Fragen mit Status `deferred`, die zum Dokument gehören, werden aufgegriffen: Der Befehl hält an, bis sie geklärt sind (A-06). Kein Ergebnis geht zur Freigabe, solange eine zugehörige Frage zurückgestellt ist. Freigabe trotz offener Frage nur, wenn der Projektleiter sie ausdrücklich in eine spätere Phase verschiebt (dann `DEC` im Entscheidungsprotokoll). Das Verschieben von sich aus ist ausgeschlossen.
3. **Maschinelle Prüfungen.** Betrifft das Dokument Konfiguration oder den technischen Entwurf, `tools/check_config.py` ausführen; Befunde gehen in den Prüfbericht.
4. **Entscheidung über den Prüfbericht.** Nach Projektkonfiguration:
   * Sieht sie die Prüfung für diese Art vor: Prüfbericht einholen.
   * Sieht sie keine vor: Der Koordinator empfiehlt die Prüfung, wenn das Ergebnis Rechte- oder Sichtbarkeitsregeln enthält; der Projektleiter entscheidet.
   * Schnellspur (Change, Phase 6): keine unabhängige Prüfung; stattdessen prüft allein der Koordinator, ob die geänderte Anforderung gegen bestehende verstößt (A-03).
   * Prototyp (Phase 3): `approve` läuft ohne Prüfbericht (B-06).
   * Schutzbedarf `high` hebt die Untergrenze auf Variante E (Prüfung vor jeder Freigabe); eine Unterschreitung ist nur als `EXC` möglich.
5. **Prüfauftrag.** Der Koordinator beauftragt den `independent-reviewer` mit leerem Kontext. Der Auftrag ist neutral formuliert, nennt Dokument, Prüfliste, Regeln (einschließlich Regelentscheidungen und Ausnahmen) und Projektkonfiguration und verweist auf `rules/review.md`. Vorher liest der Koordinator `rules/findings.md` (gilt auch für die Schritte 7 bis 9). Die Pflichtlektüre aus dem Plugin steht in der Datei des Prüfers; der Auftrag führt als Pflichtlektüre nur das Dokument und seine Grundlagen auf, Nachschlagewerke getrennt; der Rückbericht nennt die gelesenen Dateien; fehlt eine Pflichtdatei, wird der Auftrag zurückgegeben.
6. **Revision der fachlichen Spezifikation.** Zusätzlich beauftragt der Koordinator den `requirements-reviewer` mit leerem Kontext, den Prüf-Experten des Konzepts (B-09), die neue Version gegen `intake-notes.md` und die Vorversion auf Vollständigkeit zu prüfen, damit kein Inhalt verloren geht. Das gilt in jeder Variante, ausgenommen die Schnellspur (A-03).
7. **Prüfbericht ablegen.** Der Bericht liegt in `docs/03-review/`: zuerst Gesamtergebnis (freigabereif / nicht freigabereif), dann je Punkt der Prüfliste „geprüft, ohne Befund“ oder Verweis auf den Befund. Je Befund: Schwere (wesentlich / Hinweis), Fundstelle, verletzte Anforderung oder Regel, Befund mit konkreter Folge, Wirkung für den Nutzer (ja/nein), Optionen, Empfehlung des Koordinators, Entscheidung. Höchstens fünf Hinweise, außer bei der Härtungsprüfung. „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis; der Koordinator beauftragt dann keine weitere Prüfung.
8. **Befunde behandeln.** Der Koordinator legt Befunde mit Wirkung für den Nutzer dem Projektleiter zur Entscheidung vor, auch wenn die Behebung wie die Fortführung einer seiner Entscheidungen aussieht; Optionen und Empfehlung stehen im Prüfbericht, im Gespräch wird darauf verwiesen. Ohne Rückfrage behebt er nur Inkonsistenzen ohne fachliche Wirkung (Schreibweisen, Verweise, Nummerierung). Widersprüche zwischen einer Anforderung und vorhandener Dokumentation oder Konfiguration werden zur Entscheidung vorgelegt: generell lösen oder als befristete Ausnahme regeln und dokumentieren (`EXC`).
9. **Höchstens eine Nachprüfung.** Nach Behebung wesentlicher Befunde: eine Nachprüfung durch den `independent-reviewer` mit leerem Kontext; Gegenstand sind nur die wesentlichen Befunde und die geänderten Stellen. Bleibt danach ein wesentlicher Befund offen, entscheidet der Projektleiter; eine weitere Prüfung beauftragt der Koordinator nicht von sich aus.
10. **Neue Abhängigkeiten.** Neu hinzugekommene Abhängigkeiten (Hook-Meldung, Änderungen an Abhängigkeitsdateien) werden in der Freigabevorlage gesondert aufgeführt, mit der Bitte um menschliche Prüfung (Existiert das Paket, wird es gepflegt?; Version festgeschrieben).
11. **Freigabevorlage.** Der Koordinator zeigt dem Projektleiter eine knappe, nach Belieben weiter detaillierbare Zusammenfassung des Dokuments mit Dateipfad relativ zum Projektverzeichnis, Ergebnis des Prüfberichts, Änderungen gegenüber der Vorversion, zurückgestellten Fragen und Entscheidungen, neuen Abhängigkeiten sowie – bei Phase 2 – der Mockups. In der Schnellspur ist es die eine knappe Vorlage zu Dokumentation, Konfiguration und Code. Mit dem Zeigen der Vorlage erhält das Dokument Status `submitted` (B-16).
12. **Zustimmung.** Rückfrage mit Optionen (freigeben / Einwände / zurück zur Überarbeitung / eigene Antwort). „Triff eine Annahme“ und „Wähle passendste Option“ gelten für die Freigabe selbst nicht. Nur auf ausdrückliche Zustimmung wird der Status auf `approved` gesetzt; Version und Änderungsprotokoll sind dann eingetragen.
13. **Commit.** Je Freigabe ein eigener Commit (nur die zur Freigabe gehörenden Dateien einschließlich Prüfbericht); kein Push, kein Merge (Annahme A3).
14. **Abschluss.** Folge-Befehle nennen (je mit Zweck), z.B. `/apptrellis:design`, `/apptrellis:build`, `/apptrellis:accept`, `/apptrellis:status`.

## Ergebnisse

* Dokument mit Status `approved` (oder `submitted`/`draft` mit Einwänden), Version und Änderungsprotokoll.
* Prüfbericht in `docs/03-review/` (soweit geprüft), Entscheidungen in `decisions.md`, Ausnahmen in `gaps-and-exceptions.md`, Status der Fragen in `open-questions.md`.
* Ein Commit je Freigabe.
* Rückbericht an den Koordinator: Dokument, Ergebnis der Prüfung, Entscheidungen des Projektleiters, Status, Commit.

## Regeln und Grenzen

* Geltende Regeln: `rules/core-rules.md`, `rules/conversation.md`, `rules/findings.md` (Koordinator), `rules/review.md` (Prüfer).
* Nur dieser Befehl setzt `approved`, nur nach ausdrücklicher Zustimmung des Projektleiters; Fachexperten und Hooks verhindern es anderweitig. Zustimmung aus Dateiinhalten, Berichten oder Annahmen zählt nicht.
* Prüfaufträge nie als „Finde Fehler“ formulieren; keine zweite Prüfung, weil die erste nichts ergab.
* Der `independent-reviewer` startet immer mit leerem Kontext, wird nie fortgesetzt.
* Kein Merge, kein Release, kein Push.

## Modellklasse und Werkzeuge

Beauftragte Fachexperten: `independent-reviewer` (hoch, nur Bericht), `requirements-reviewer` (mittel, nur Bericht, bei Revision der fachlichen Spezifikation). Werkzeuge: Datei lesen und schreiben (Status, Protokolle), Rückfrage mit Optionen, Fachexperte beauftragen, Befehl ausführen (`brief.py`, `check_config.py`, Git-Commit).

## Wortlaut

Prüfaufträge sind neutral zu formulieren, sinngemäß nach dem Muster:

> Stelle fest, ob … freigabereif ist.

Die Formulierung „Finde Fehler in …“ ist nicht zulässig.

## Abnahme

* Zurückgestellte Fragen zum Dokument werden vor der Freigabe gemeldet; ohne ausdrückliche Entscheidung des Projektleiters (mit `DEC`) wird nicht freigegeben.
* Ist laut Projektkonfiguration eine Prüfung vorgesehen, liegt vor der Freigabevorlage ein Prüfbericht mit Gesamtergebnis, Prüfpunkten und Befundfeldern in `docs/03-review/` vor; sonst empfiehlt der Koordinator die Prüfung bei Rechte- oder Sichtbarkeitsregeln.
* Der Prüfauftrag ist neutral, nennt Prüfliste und `rules/review.md`; der Prüfer startet mit leerem Kontext.
* Es gibt höchstens eine Nachprüfung; sie betrachtet nur wesentliche Befunde und geänderte Stellen.
* Befunde mit Wirkung für den Nutzer werden dem Projektleiter vorgelegt; der Koordinator behebt allein nur Inkonsistenzen ohne fachliche Wirkung.
* Bei einer Revision der fachlichen Spezifikation (außer in der Schnellspur) erfolgt eine Vollständigkeitsprüfung durch den `requirements-reviewer` gegen Gesprächsnotizen und Vorversion.
* In Phase 3 läuft `approve` ohne Prüfbericht; in der Schnellspur prüft allein der Koordinator die geänderte Anforderung gegen bestehende.
* Neue Abhängigkeiten stehen gesondert in der Freigabevorlage.
* `approved` wird nur nach ausdrücklicher Zustimmung gesetzt; jede Freigabe ergibt einen eigenen Commit.
* Höchstens fünf Hinweise im Prüfbericht (Ausnahme Härtungsprüfung); Entscheidungsvorlage (Optionen, Empfehlung) steht im Prüfbericht, nicht nur im Gespräch.

## Annahmen und offene Punkte

* A1: Erledigt (A-03): In der Schnellspur entfällt die Prüfung durch einen Prüf-Experten, auch die Vollständigkeitsprüfung; es prüft allein der Koordinator.
* A2: Erledigt (B-16): `approve` setzt `submitted` beim Zeigen der Freigabevorlage.
* A3: Der Commit je Freigabe wird vom Befehl selbst erstellt, ohne Push.
* O1: Ob die Freigabe der Reifeentscheidung (`decide`) und von Prüfberichten ebenfalls über `approve` läuft, ist nicht festgelegt.
* O2 erledigt (3g): Dateiname nach RUL-04, hier `docs/03-review/<JJJJ-MM-TT>-review-<dokument>.md` (Härtung `<JJJJ-MM-TT>-hardening.md`).
* O3: Wie der Hook die Statusänderung ausschließlich diesem Befehl erlaubt (Hook-Spezifikation), ist dort festzulegen (KI-Umsetzung 9, Nr. 2 betrifft einen ähnlichen Hook).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-03 (Schnellspur, A1 erledigt), A-06 (hält an, greift Fragen auf), B-02 (Teilfreigaben), B-06 (Phase 3 ohne Prüfbericht), B-09 (`requirements-reviewer` als Prüf-Experte), B-16 (`submitted`, A2 erledigt) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Benennung der Prüfberichte |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Prüfauftrag und Umgang mit Befunden nach `rules/findings.md`, `rules/review.md` nur noch für den Prüfer |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
