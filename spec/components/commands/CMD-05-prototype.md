---
status: approved
version: 1.2.1
date: 2026-12-16
---

# CMD-05 prototype

Ziel in `plugin/`: `skills/prototype/SKILL.md`. Aufruf: `/apptrellis:prototype`.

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

Phase 3: Auf Basis des freigegebenen Entwurfs entsteht ein vorführbarer Prototyp der Kernabläufe mit Musterdaten in `prototype/`. Ergänzungen und Änderungen aus der Vorführung werden zuerst in der fachlichen Spezifikation bzw. im Entwurf vorgeschlagen und nicht einfach umgesetzt.

## Quellen

* Konzept: Phase 3; Projektklassen (Tabelle: Prototyp); Phase 4 (Rücksprung zu Phase 3); Mindestregeln.
* KI-Umsetzung: 3.3 (`prototype`, letzter Absatz), 3.4 (`prototype-developer`, `tester`), 3.6 (`prototype`), 6 (Hook auf `prototype/`; Prototyp-Stand nie in Produktion).

## Auslöser und Voraussetzungen

* Auslöser: Aufruf `/apptrellis:prototype`; auch bei einem Rücksprung aus Phase 4 („zu Phase 3, wenn ein Lösungsweg zuerst am Prototyp erprobt werden soll“).
* Voraussetzung: Der technische Entwurf ist freigegeben (Tor `design`); der Hook verweigert Schreibzugriffe auf `prototype/` sonst. Fehlt die Freigabe, meldet der Befehl das und verweist auf `/apptrellis:design` bzw. `/apptrellis:approve`.
* Verzweigung nach `prototype` in `apptrellis.yaml`:

  | Variante | Verhalten |
  |---|---|
  | H | Phase wird übersprungen; der Befehl meldet das und nennt `/apptrellis:build`. Wünscht der Projektleiter dennoch einen Prototyp, wird das über `configure` als Abweichung festgeschrieben (`DEC`). |
  | T | Rückfrage mit Optionen, ob die Phase übersprungen werden soll; Entscheidung als `DEC`. |
  | E | Die Phase findet statt; der Prototyp ist präsentierbar. |

## Eingaben

* Pflichtlektüre des Koordinators: die Leseliste aus `tools/brief.py start prototype` (TOL-09; Lesetabelle `rules/reading.yaml`): `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`; freigegebene fachliche Spezifikation und technischer Entwurf (`requirements.md`, `docs/02-technical/*`, `config/`); von den Technologie-Skills der gewählten Technologie nur die Punkte 3 und 4 (`tools/brief.py tech <name> 3 4`). Vor dem ersten Auftrag an einen Fachexperten `rules/delegation.md`. Pflichtlektüre der Aufträge: Entwurf, `config/`, die nötigen Punkte der Technologie-Skills, `rules/core-rules.md`, `rules/agent-contract.md`, `ways-of-working.md`.
* Nachschlagen: Mockups, `design-notes.md`, `rulebook-profile.md`.
* Angaben des Projektleiters: Zielumgebung, Entscheidung zum Überspringen (T), Rückmeldungen zur Vorführung, Entscheidung am Ende jeder Iteration.
* Projektkonfiguration: `prototype`.

## Ablauf

1. **Start.** Der Koordinator sucht einen Interpreter ab Python 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet; findet er keinen, bricht er ab und verweist auf `/apptrellis:setup`) und führt `tools/brief.py start prototype` aus (TOL-09). Die Ausgabe nennt Voraussetzungen (Zeilen `STOP`, `HINWEIS`), den Stand des Projekts in Kurzform (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste; er liest die Dateien unter „LESEN“ vollständig, die weiteren Listen erst zu ihrem Anlass. Die Prüfung von PyYAML und der Zusatzpakete entfällt; `brief.py` meldet sie als `HINWEIS`. Die einzelnen Register und Regeldateien liest er darüber hinaus nur bei Bedarf. Zusätzlich liest er die befehlsspezifischen Projektdateien (siehe Eingaben). Fehlende Voraussetzungen meldet er, statt Annahmen zu treffen. Variante von `prototype` laut Ausgabe von `brief.py` (PROZESSELEMENTE) auswerten (siehe Voraussetzungen); Phase 3 entfällt, wo die Konfiguration sie nicht vorsieht.
2. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 3, Ziel, Stand. Rückfrage nach dem Sitzungsziel, z.B. „Prototyp der Kernabläufe bauen“, „Vorführung besprechen“, „Iteration abschließen“.
3. **Zielumgebung klären.** Soll die Umsetzung später auf dem eigenen Produktionsserver erfolgen, läuft der Prototyp im lokalen Docker des Projektleiters. In allen anderen Fällen fragt der Koordinator, wo genau der Prototyp entstehen soll (z.B. in welcher Power-Platform-Umgebung), mit Antwortoptionen, die sich aus den für das Projekt zulässigen Zugängen ergeben. Die Entscheidung wird im Abschnitt „Umgebungen“ von `project-profile.md` (Zielumgebung des Prototyps) festgehalten (A-07); Technologie-Skills und die Zugangsprüfung der Technologie werden einbezogen.
4. **Prototyp bauen.** `prototype-developer` beauftragen: Kernabläufe der freigegebenen fachlichen Spezifikation, nach Entwurf, Baustein-Katalog und Konfiguration; ausschließlich Musterdaten (synthetisch, keine echten Personendaten); Ablage in `prototype/`. Zulässig sind Vereinfachungen bei Sicherheits-Grundanforderungen und Rechtemodell; die Mindestregeln gelten unverändert. Der Fachexperte rendert die Oberfläche im Browser und prüft anhand eines Screenshots gegen den Auftrag, bevor er berichtet; der Rückbericht nennt, was geprüft wurde. Der Prototyp-Stand ist als solcher gekennzeichnet (nie in Produktion).
5. **Prüfen.** `tester` beauftragen: Unit-Tests oder Oberflächentests der Grundfunktionen; Tests beschränken sich auf die Grundfunktionen; keine unabhängige Prüfung; keine Tests aus dem Rechtemodell erforderlich. Ergebnis wird dem Projektleiter berichtet.
6. **Vorführung.** Der Projektleiter sieht sich den Prototyp an (der Koordinator nennt Start und Ort); Rückfragen und Rückmeldungen werden aufgenommen.
7. **Ergänzungen und Änderungen.** Sie werden nicht einfach umgesetzt. Der Koordinator schlägt sie zuerst in der fachlichen Spezifikation bzw. im Entwurf vor (neue Version, Änderungsprotokoll; Anforderung direkt in das Dokument, nicht als `DEC`); der Projektleiter äußert Einwände; es wird neu vorgeschlagen, bis er die Fassung freigibt (`approve`; in Phase 3 ohne Prüfbericht, B-06). Kleine Ergänzungen lassen sich innerhalb der Phase einarbeiten (zuerst Dokument, dann Prototyp). Überschreiten sie das, schlägt der Koordinator die Rückkehr zu Phase 1 (`/apptrellis:idea`) oder Phase 2 (`/apptrellis:design`) vor.
8. **Entscheidung am Ende jeder Iteration.** Rückfrage mit Optionen: zurück zu Phase 1, zurück zu Phase 2, weitere Iteration oder Phase 3 abschließen. Die Entscheidung wird als `DEC` protokolliert.
9. **Zurückgestellte Fragen** der Phase werden vor dem Abschluss wieder aufgegriffen.
10. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, wird eine `LRN` abgeleitet, bestätigt und in `ways-of-working.md` eingetragen.
11. **Abschluss.** Gratulation und Unterbrechungsstelle bei weitgehend erreichtem Sitzungsziel. Folge-Befehle mit Zweck: `/apptrellis:idea` oder `/apptrellis:design` (Rücksprung), `/apptrellis:approve` (geänderte Dokumente), `/apptrellis:build` (Phase 4), `/apptrellis:status`.

## Ergebnisse

| Datei | Status |
|---|---|
| `prototype/` | vorführbarer Prototyp mit Musterdaten; kein Bestandteil von `src/` |
| Testbericht Grundfunktionen | `docs/03-review/<JJJJ-MM-TT>-tests.md` (RUL-04) |
| neue Versionen von `requirements.md` bzw. Entwurfsdokumenten | bei Änderungen aus der Vorführung; der Phasenschritt gilt dann als geändert und wird erneut freigegeben |
| `docs/00-project/decisions.md` | `DEC` zu Überspringen (T), Zielumgebung, Ausgang der Iteration |

Rückbericht im Gespräch: Prototyp-Stand, Ergebnis der Prüfung, Änderungsvorschläge, Entscheidung.

## Regeln und Grenzen

* Es gelten die Mindestregeln, `rules/security-baseline.md` (vereinfachbar), `rules/conversation.md` und das Regelwerk.
* Der Prototyp-Stand kommt nie in Produktion. Ausgeliefert wird nur aus `src/`; der Hook auf `prototype/` und `src/` erzwingt „Kein Code ohne freigegebenen Entwurf“.
* Echte Personendaten und Secrets gehören nicht in den Prototyp.
* Keine Umsetzung von Änderungen am Entwurf ohne vorherige Freigabe der geänderten Dokumente.
* Aufträge an Fachexperten nach `rules/delegation.md`: Pflichtlektüre (nur Projektdateien; die Plugin-Pflichtlektüre steht in der Datei des Fachexperten) getrennt von Nachschlagedateien, Regeln, Projektkonfiguration; Rückbericht nennt die gelesenen Dateien.

## Modellklasse und Werkzeuge

* Fachexperten: `prototype-developer` (mittel), `tester` (mittel).
* Werkzeuge (Plattformbegriffe): Datei lesen und schreiben, Rückfrage mit Optionen, Fachexperte beauftragen, Befehl ausführen (Container, Tests), Browser (Rendern, Oberflächentests).

## Abnahme

1. Bei `prototype: H` meldet der Befehl, dass die Phase übersprungen wird, und schreibt nichts nach `prototype/`.
2. Bei `prototype: T` wird gefragt, ob die Phase übersprungen werden soll; bei `E` nicht.
3. Ohne freigegebenen Entwurf entsteht keine Datei in `prototype/` (Hook) und der Befehl meldet die fehlende Voraussetzung.
4. Die Zielumgebung wird nach der Regel geklärt: eigener Produktionsserver als spätere Umsetzung → lokales Docker; sonst Rückfrage.
5. Der Prototyp enthält nur Musterdaten und zeigt die Kernabläufe; Sicherheit und Rechte dürfen vereinfacht sein, die Mindestregeln gelten.
6. Der Fachexperte hat die Oberfläche im Browser gerendert und geprüft und berichtet, was geprüft wurde.
7. Der `tester` hat die Grundfunktionen geprüft und berichtet das Ergebnis.
8. Änderungswünsche aus der Vorführung führen zu einem Vorschlag in Spezifikation bzw. Entwurf, nicht zu einer direkten Änderung des Prototyps; größere führen zum Vorschlag der Rückkehr zu Phase 1 oder 2.
9. Am Ende jeder Iteration wird mit den vier Optionen (Phase 1, Phase 2, weitere Iteration, Phase 3 abschließen) gefragt.
10. Eröffnung, Sitzungsziel und Folge-Befehle sind vorhanden; kein Freigabestand wird gesetzt.

## Annahmen und offene Punkte

* Erledigt (A-07): Die Zielumgebung des Prototyps steht im Abschnitt „Umgebungen“ von `project-profile.md`.
* Erledigt (3g): Der Testbericht liegt unter `docs/03-review/<JJJJ-MM-TT>-tests.md` (RUL-04).
* Annahme: Der Prototyp-Stand ist in `prototype/` durch eine Kennzeichnung (Vermerk in der Wurzel des Ordners) als „nie in Produktion“ markiert.
* Annahme: Wünscht der Projektleiter bei H einen Prototyp, geschieht das über `configure`; der Befehl ändert `apptrellis.yaml` nie selbst.
* Offen: Ob der Fachexperte `tester` im Prototyp auch Tests aus dem Rechtemodell erzeugt; das Konzept beschränkt die Tests auf Grundfunktionen.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-07 (Zielumgebung im Abschnitt „Umgebungen“), B-06 (`approve` in Phase 3 ohne Prüfbericht) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Benennung der Prüfberichte |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Aufträge nach `rules/delegation.md` und `rules/agent-contract.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
