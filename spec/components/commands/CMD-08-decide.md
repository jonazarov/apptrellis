---
status: approved
version: 1.2.1
date: 2026-12-16
---

# CMD-08 decide

Ziel in `plugin/`: `skills/decide/SKILL.md`. Aufruf: `/apptrellis:decide`.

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

Reifeentscheidung nach der Umsetzung: Der Befehl bereitet die Entscheidung des Projektleiters vor, ob der Entwicklungsstand reif für den Weg in die Produktion ist (Nutzen, Sicherheit, Tauglichkeit), in der Form der Projektkonfiguration, und hält das Ergebnis fest: reif, weitere Schleife oder Abbruch.

## Quellen

* Konzept: „Reifeentscheidung“; Projektklassen (Tabelle: Reifeentscheidung); Phase 4; Kostenrahmen in Phase 0; Querschnittsthemen (Entscheidungsprotokoll, Gesprächsführung).
* KI-Umsetzung: 3.3 (`decide`, letzter Absatz), 3.6 (`maturity-decision`), 5 (Entscheidungsprotokoll, Konventionen).

## Auslöser und Voraussetzungen

* Auslöser: Aufruf `/apptrellis:decide`, nach der Umsetzung (Vorschlag aus `build`).
* Voraussetzungen: Es liegt ein umgesetzter Stand vor (`src/`, `tests/`); die fachliche Spezifikation und der Entwurf sind freigegeben; Testergebnisse, Ergebnisse der Tests aus dem Rechtemodell und die Liste der Lücken und Ausnahmen (`gaps-and-exceptions.md`) sind vorhanden. Fehlt etwas, wird es gemeldet und auf `/apptrellis:build` verwiesen; der Befehl entscheidet nie ohne diese Grundlagen.
* Über die Wirtschaftlichkeit einer Beauftragung wird hier nicht mehr entschieden; das meiste ist bereits entwickelt.

## Eingaben

* Pflichtlektüre: die Leseliste aus `tools/brief.py start decide` (TOL-09; Lesetabelle `rules/reading.yaml`): `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`; `requirements.md` (Nutzen), Kostenrahmen (`project-profile.md`), Testergebnisse, Berichte in `docs/03-review/`; `gaps-and-exceptions.md` und die Projektkonfiguration (`maturity-decision`, Variante laut Ausgabe von `brief.py`) stehen in der Ausgabe von `tools/brief.py start decide`. Beim Auswerten der Berichte vorher `rules/findings.md`.
* Nachschlagen: Vorlage der Reifeentscheidung (Form nach Variante), `access-model.md`, `security.md`, `rulebook-profile.md`.
* Angaben des Projektleiters: die Entscheidung und bei „weitere Schleife“ die Phase.

## Ablauf

1. **Start.** Der Koordinator sucht einen Interpreter ab Python 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet; findet er keinen, bricht er ab und verweist auf `/apptrellis:setup`) und führt `tools/brief.py start decide` aus (TOL-09). Die Ausgabe nennt Voraussetzungen (Zeilen `STOP`, `HINWEIS`), den Stand des Projekts in Kurzform (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste; er liest die Dateien unter „LESEN“ vollständig, die weiteren Listen erst zu ihrem Anlass. Die Prüfung von PyYAML und der Zusatzpakete entfällt; `brief.py` meldet sie als `HINWEIS`. Die einzelnen Register und Regeldateien liest er darüber hinaus nur bei Bedarf. Zusätzlich liest er die befehlsspezifischen Projektdateien (siehe Eingaben). Fehlende Voraussetzungen meldet er, statt Annahmen zu treffen.
2. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Reifeentscheidung, Ziel, Stand. Rückfrage nach dem Sitzungsziel, z.B. „Vorlage ansehen und entscheiden“, „Vorlage nur vorbereiten“.
3. **Vorlage erstellen.** Der Koordinator stellt die Vorlage in der Form der Variante von `maturity-decision` zusammen:

   | Variante | Form |
   |---|---|
   | H | formlos: kurze Darstellung im Gespräch, Ergebnis in einem kurzen Vermerk |
   | T | knappe Vorlage: Nutzen, Sicherheit, offene Punkte |
   | E | förmliche Vorlage: Nutzen, Kosten, Sicherheit, offene Punkte |

   Inhalt der drei zu klärenden Fragen:
   * **Nutzen:** Bringt der Stand den erwünschten Nutzen, gemessen an der fachlichen Spezifikation und am Kostenrahmen aus Phase 0? (Bei E zusätzlich die Kosten im Betrieb gegen den Kostenrahmen.)
   * **Sicherheit:** Ist der Stand nach den bisherigen Tests, den Tests aus dem Rechtemodell und der Liste der Lücken und Ausnahmen sicher genug für die Abnahme? Die förmliche Härtungsprüfung folgt in Phase 5 und wird hier nicht vorweggenommen.
   * **Tauglichkeit:** Kann der Stand so weitergegeben werden, oder fehlt Wesentliches? Das Ergebnis erscheint bei T und E unter den offenen Punkten.

   Die Vorlage nennt den Dateipfad der Quellen (Testberichte, Lückenliste). Befunde, Optionen und Empfehlung des Koordinators stehen in der Datei, nicht nur im Gespräch.
4. **Entscheidung des Projektleiters.** Rückfrage mit den drei Optionen (und eigener Antwort):

   | Ergebnis | Folge |
   |---|---|
   | Reif | weiter mit Phase 5 (`/apptrellis:accept`) |
   | Weitere Schleife | zurück zu Phase 1, 2 oder 4, sowie zu Phase 3, wenn die Projektkonfiguration einen Prototyp vorsieht (A-05); Rückfrage, wohin; Folge-Befehl `/apptrellis:idea`, `/apptrellis:design`, `/apptrellis:prototype` bzw. `/apptrellis:build` |
   | Abbruch | das Projekt endet; der Stand wird im Repo gekennzeichnet |

   Die Entscheidung trifft allein der Projektleiter; der Koordinator spricht höchstens eine Empfehlung aus.
5. **Protokollieren.** Die Entscheidung wird als `DEC` mit Datum, Begründung und verworfenen Alternativen in `decisions.md` festgehalten. Bei Abbruch wird der Stand im Repo gekennzeichnet (siehe Annahmen). Bei „weitere Schleife“ werden die zu bearbeitenden Punkte als offene Fragen bzw. Vormerkungen festgehalten, mit Zielphase.
6. **Zurückgestellte Fragen.** Zurückgestellte Fragen der Phasen 1 bis 4 werden in der Vorlage genannt; „reif“ setzt voraus, dass der Projektleiter sie entschieden oder ausdrücklich in eine spätere Phase verschoben hat (`DEC`).
7. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, wird eine `LRN` abgeleitet, bestätigt und eingetragen.
8. **Abschluss.** Folge-Befehle mit Zweck je nach Ergebnis (siehe Tabelle) sowie `/apptrellis:status`.

## Ergebnisse

| Datei | Status |
|---|---|
| Vorlage der Reifeentscheidung (Form nach Variante; Name und Ort in der Vorlagen-Spezifikation) | `docs/03-review/` (Annahme); Entscheidung eingetragen |
| `docs/00-project/decisions.md` | `DEC` zur Reifeentscheidung |
| `docs/00-project/open-questions.md` | Punkte der weiteren Schleife |
| Kennzeichnung des Stands bei Abbruch | im Repo (siehe Annahmen) |

Rückbericht im Gespräch: Entscheidung, Folge-Befehl.

## Regeln und Grenzen

* Die Entscheidung trifft der Projektleiter; Agenten entscheiden nie über die Reife.
* Es gelten `rules/core-rules.md`, `rules/conversation.md`, `rules/review.md` (soweit Berichte ausgewertet werden) und das Regelwerk.
* Der Befehl führt weder Merge noch Release aus und startet die Härtungsprüfung nicht (Phase 5).
* Prüfbefunde, deren Behebung das Verhalten für den Nutzer ändert, legt der Koordinator vor.
* Eine „weitere Schleife“ verschiebt nichts in eine spätere Phase ohne ausdrückliche Entscheidung.

## Modellklasse und Werkzeuge

* Der Befehl beauftragt keinen Fachexperten; der Koordinator wertet vorhandene Berichte, Testergebnisse und Listen aus (Annahme).
* Werkzeuge (Plattformbegriffe): Datei lesen und schreiben, Befehl ausführen (Tests, nur lesend zum Feststellen des Stands), Rückfrage mit Optionen.

## Abnahme

1. Ohne umgesetzten Stand, Testergebnisse oder Lückenliste meldet der Befehl die fehlende Voraussetzung und trifft keine Annahme.
2. Die Vorlage hat die Form der Variante von `maturity-decision`: H formlos; T mit Nutzen, Sicherheit, offene Punkte; E zusätzlich Kosten.
3. Die Vorlage beantwortet Nutzen (gemessen an fachlicher Spezifikation und Kostenrahmen), Sicherheit (bisherige Tests, Tests aus dem Rechtemodell, Lückenliste) und Tauglichkeit.
4. Der Projektleiter erhält die Wahl zwischen reif, weitere Schleife (Phase 1, 2 oder 4; Phase 3 nur, wenn die Projektkonfiguration einen Prototyp vorsieht) und Abbruch; der Befehl entscheidet nicht selbst.
5. Die Entscheidung ist als `DEC` mit Datum, Begründung und Alternativen protokolliert.
6. Bei „reif“ nennt der Befehl `/apptrellis:accept`, bei „weitere Schleife“ den Befehl der gewählten Phase, bei „Abbruch“ ist der Stand im Repo gekennzeichnet.
7. Zurückgestellte Fragen sind genannt und vor „reif“ geklärt oder ausdrücklich verschoben.
8. Empfehlung und Optionen stehen in einer Datei, nicht nur im Gespräch.
9. Eröffnung, Sitzungsziel und Folge-Befehle sind vorhanden.

## Annahmen und offene Punkte

* Annahme: Der Koordinator erstellt die Vorlage ohne Fachexperten; die Quellen nennen keinen. Bei Variante E („Unabhängige Prüfung vor jeder Freigabe“) ist offen, ob die Reifevorlage geprüft wird; die Reifeentscheidung ist keine Freigabe eines Dokuments.
* Annahme: Die Vorlage liegt in `docs/03-review/`; die Repo-Vorlage nennt dafür keinen Namen.
* Annahme: Die Kennzeichnung bei Abbruch ist ein Vermerk in `project-profile.md` und die `DEC`; die Quellen nennen „im Repo gekennzeichnet“ ohne Mittel. Ein Release-Tag kommt dafür nicht in Frage (Tags kennzeichnen den veröffentlichten Stand).
* Annahme: „Tauglichkeit“ erscheint in der knappen und förmlichen Vorlage unter „offene Punkte“.
* Erledigt (A-05): `decide` bietet Phase 3 an, wenn die Projektkonfiguration einen Prototyp vorsieht.
* Offen: Ob die Kosten bei T im Nutzen mitbetrachtet werden (Vorlage T ohne Kosten).
* Beim Bau festgelegt (3f): Die Reifeentscheidung steht in `docs/03-review/maturity-decision.md`; ihre Form beschreibt der Befehl (keine eigene Vorlage).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-05 (Rücksprung zu Phase 3) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Festlegungen beim Bau (3f) |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Aufträge nach `rules/delegation.md` und `rules/agent-contract.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
