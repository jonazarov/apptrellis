---
status: approved
version: 1.3.0
date: 2026-12-16
---

# CMD-07 migrate

Ziel in `plugin/`: `skills/migrate/SKILL.md`. Aufruf: `/apptrellis:migrate`.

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

Phase 4: Für Daten aus einem Altsystem oder anderen Systemen entsteht ein Migrationsskript, das mit anonymisierten Daten getestet ist und einen Probelauf mit Bericht ohne Personendaten hat. Phase 5: Der Befehl stellt das Skript zur Ausführung zwischen Abnahme und Release bereit und wertet den Bericht des Probelaufs aus. Die Ausführung mit echten Daten erfolgt durch den Projektleiter außerhalb der Agenten.

## Quellen

* Konzept: Phase 4 „Vorbereitung der Datenübernahme“; Phase 5 „Datenübernahme und andere Migrationsprozesse“ (Ort des Laufs); Mindestregel 7.
* KI-Umsetzung: 3.3 (`migrate`, letzter Absatz), 3.4 (`migration-expert`), 4 (`migration/`), 7.3.

## Auslöser und Voraussetzungen

* Auslöser: Aufruf `/apptrellis:migrate` in Phase 4 (Vorschlag aus `build`) oder in Phase 5 nach der Abnahme (Vorschlag aus `accept`). Der Koordinator stellt anhand des Stands fest, in welcher Phase der Befehl läuft, und fragt, wenn das nicht eindeutig ist.
* Voraussetzungen Phase 4: Das Projekt hat laut `project-profile.md` bzw. fachlicher Spezifikation (Abschnitt Daten) zu übernehmende Daten; `data-model.md` ist freigegeben; anonymisierte Quelldaten liegen unter `docs/01-functional/attachments/`. Fehlen sie, meldet der Befehl das und verweist auf `/apptrellis:anonymize`.
* Voraussetzungen Phase 5: Das Skript existiert und besteht den Test mit anonymisierten Daten; die Abnahme liegt vor. Fehlt etwas, wird es gemeldet.
* Sind keine Daten zu übernehmen, meldet der Befehl das und endet.

## Eingaben

* Pflichtlektüre: die Leseliste aus `tools/brief.py start migrate` (TOL-09; Lesetabelle `rules/reading.yaml`): `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`; `data-model.md`, Abschnitt „Daten“ der fachlichen Spezifikation, anonymisierte Daten unter `attachments/`, `legacy-analysis.md` (falls vorhanden); vom Technologie-Skill der Plattform nur Punkt 7 (Schemaänderungen und Rollback; `tools/brief.py tech <name> 7`). Vor dem ersten Auftrag an den `migration-expert` `rules/delegation.md`; der Auftrag führt als Pflichtlektüre nur Projektdateien auf (die Plugin-Pflichtlektüre steht in der Datei des Fachexperten) und nennt die Punkte des Technologie-Skills, die der Fachexperte braucht.
* Nachschlagen: `rulebook-profile.md` und `project-profile.md` (Abschnitt „Umgebungen“) in Phase 5 für den Ort des Laufs; `component-catalog.md` nicht erforderlich.
* Angaben des Projektleiters: Freigabe der Zuordnung, in Phase 5 der Bericht des Probelaufs mit echten Daten und das Ergebnis des Laufs.
* Projektkonfiguration: Klasse (H, T, E) für den Hinweis in Phase 5.

## Ablauf

1. **Start.** Der Koordinator sucht einen Interpreter ab Python 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet; findet er keinen, bricht er ab und verweist auf `/apptrellis:setup`) und führt `tools/brief.py start migrate` aus (TOL-09). Die Ausgabe nennt Voraussetzungen (Zeilen `STOP`, `HINWEIS`), den Stand des Projekts in Kurzform (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste; er liest die Dateien unter „LESEN“ vollständig, die weiteren Listen erst zu ihrem Anlass. Die Prüfung von PyYAML und der Zusatzpakete entfällt; `brief.py` meldet sie als `HINWEIS`. Die einzelnen Register und Regeldateien liest er darüber hinaus nur bei Bedarf. Zusätzlich liest er die befehlsspezifischen Projektdateien (siehe Eingaben). Fehlende Voraussetzungen meldet er, statt Annahmen zu treffen.
2. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase (4 oder 5), Ziel, Stand. Rückfrage nach dem Sitzungsziel, z.B. „Zuordnung Quelle → Ziel freigeben“, „Skript bauen und testen“, „Probelauf-Bericht auswerten“.
3. **Phase 4: Skript bauen** (Schritte 1 bis 4 der KI-Umsetzung 7.3).
   1. `migration-expert` beauftragen: Vergleich von Quellstruktur (anonymisierte Daten) und Zielstruktur (`data-model.md`). Die Zuordnung (Quelle → Ziel, nicht zuordenbare Fälle, Annahmen) wird dem Projektleiter zur Freigabe vorgelegt (Dateipfad).
   2. Nach Freigabe baut er `migration/migrate.py` als eigenständige Datei: Quelle und Ziel als Parameter, keine Abhängigkeit zum Projektordner, ausführbar außerhalb des Projektordners.
   3. Test mit den anonymisierten Daten (Tests unter `tests/` oder `migration/`).
   4. Probelauf `--dry-run`: schreibt nichts und gibt einen Bericht ohne Personendaten aus (Anzahl der Datensätze je Tabelle, nicht zuordenbare Fälle nach Art). Der Koordinator führt den Probelauf nur mit den anonymisierten Daten aus; mit dem Bericht kann der Fachexperte nachbessern.
   5. Schemaänderungen erfolgen rückwärtsverträglich; das Skript darf den Rollback nicht ausschließen.
4. **Phase 5: bereitstellen und auswerten** (Schritte 5 und 6 der KI-Umsetzung 7.3). Voraussetzung: Abnahme liegt vor.
   1. Der Koordinator stellt das Skript zur Ausführung bereit und erläutert, wie Probelauf und Lauf außerhalb des Projektordners gestartet werden. Bei Projektklassen oberhalb von H (T und E) weist er ausdrücklich darauf hin, dass die Ausführung mit echten Daten außerhalb der Agenten erfolgt; in H gilt dasselbe, der ausdrückliche Hinweis ist dort nicht vorgeschrieben. Er nennt den Ort für Probelauf und Lauf: Nennt das Regelwerk-Profil oder der Abschnitt „Umgebungen“ in `project-profile.md` eine für echte Daten freigegebene Umgebung, nennt er sie; sonst fragt er den Projektleiter, wo der Lauf erfolgt (Rückfrage mit Optionen, eigene Antwort möglich), und trägt die Antwort unter „Umgebungen“ ein (Art „Datenübernahme“, ohne Zugangsdaten). Der Eintrag begründet keinen Zugang der Agenten zu dieser Umgebung.
   2. Der Projektleiter führt den Probelauf mit den echten Daten selbst aus und kann den Bericht zur Nachbesserung zurückgeben. Der Koordinator liest nur diesen Bericht (ohne Personendaten); trägt der Bericht erkennbar Personendaten, bricht er das Lesen ab und weist darauf hin. Nachbesserung: `migration-expert`, danach erneuter Test mit anonymisierten Daten und neuer Probelauf des Projektleiters.
   3. Der Projektleiter führt das Skript mit den echten Daten selbst aus.
   4. Das Ergebnis wird anhand des Berichts geprüft (Anzahl der Datensätze, nicht zuordenbare Fälle); der Koordinator unterstützt die Auswertung, der Projektleiter bewertet. Das Ergebnis wird protokolliert.
5. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, wird eine `LRN` abgeleitet, bestätigt und eingetragen.
6. **Abschluss.** Gratulation und Unterbrechungsstelle bei weitgehend erreichtem Sitzungsziel. Folge-Befehle mit Zweck: Phase 4: `/apptrellis:build` (weitere Umsetzung), `/apptrellis:decide` (Reifeentscheidung); Phase 5: `/apptrellis:accept` (Go-live-Punkte, Release), `/apptrellis:status`.

## Ergebnisse

| Datei | Status |
|---|---|
| `migration/migrate.py` | eigenständiges Skript mit `--dry-run` |
| Zuordnung Quelle → Ziel | in `migration/` (Annahme), zur Freigabe vorgelegt |
| Probelauf-Berichte | `migration/`, ohne Personendaten |
| Tests mit anonymisierten Daten | `tests/` |
| `docs/00-project/decisions.md` | `DEC` zu Zuordnungsentscheidungen mit Alternativen; Ergebnis des Laufs |
| `docs/00-project/project-profile.md` | Abschnitt „Umgebungen“: Ort für Probelauf und Lauf mit echten Daten (Art „Datenübernahme“), falls dort noch nicht genannt |

Rückbericht: Stand von Skript, Testergebnis, Probelauf-Bericht, offene Fälle.

## Regeln und Grenzen

* Echte Personendaten gelangen nie ins Repo, in den Prototyp oder in Tests; Berichte enthalten keine Personendaten.
* Die Ausführung mit echten Daten (Probelauf und Lauf) erfolgt nur durch den Projektleiter außerhalb der Agenten; Agenten haben keinen Zugriff auf den Produktionsserver und die Produktivdaten.
* Das Skript ist eigenständig (kein Bezug zum Projektordner); neue Abhängigkeiten werden vom Projektleiter geprüft; Versionen sind festgeschrieben.
* Der Befehl ändert keine Anwendungsdokumentation ohne Freigabe; Anforderungen gehen direkt in die Spezifikation, nicht als `DEC`.
* Eine Funktion in der Anwendung für die Datenübernahme gibt es nicht.
* Es gelten `rules/core-rules.md`, `rules/conversation.md` und das Regelwerk.

## Modellklasse und Werkzeuge

* Fachexperte: `migration-expert` (mittel); schreibt nur in `migration/`.
* Werkzeuge (Plattformbegriffe): Datei lesen und schreiben, Befehl ausführen (nur Test und Probelauf mit anonymisierten Daten), Rückfrage mit Optionen, Fachexperte beauftragen.

## Abnahme

1. Ohne zu übernehmende Daten meldet der Befehl das; ohne anonymisierte Quelldaten verweist er auf `/apptrellis:anonymize` und baut kein Skript.
2. Die Zuordnung Quelle → Ziel wird dem Projektleiter vor dem Bau zur Freigabe vorgelegt.
3. `migration/migrate.py` ist eigenständig (Quelle und Ziel als Parameter, keine Abhängigkeit zum Projektordner) und wurde mit anonymisierten Daten getestet.
4. `--dry-run` schreibt nichts und gibt einen Bericht ohne Personendaten aus: Anzahl der Datensätze je Tabelle, nicht zuordenbare Fälle nach Art.
5. Der Befehl führt keinen Lauf mit echten Daten aus.
6. In Phase 5 verlangt der Befehl die Abnahme, stellt das Skript bereit und weist bei T und E ausdrücklich darauf hin, dass die Ausführung mit echten Daten außerhalb der Agenten erfolgt. Er nennt die für echte Daten freigegebene Umgebung aus Regelwerk-Profil oder `project-profile.md` als Ort des Laufs; ist keine genannt, fragt er und trägt die Antwort unter „Umgebungen“ ein.
7. Der Bericht eines Probelaufs wird ausgewertet und führt auf Wunsch zur Nachbesserung mit erneutem Test.
8. Das Ergebnis des Laufs wird anhand des Berichts (Anzahl, nicht zuordenbare Fälle) geprüft und protokolliert.
9. Eröffnung, Sitzungsziel und Folge-Befehle sind vorhanden.

## Annahmen und offene Punkte

* Annahme: Die Zuordnung Quelle → Ziel liegt als Datei in `migration/`; die Repo-Vorlage nennt dafür keinen Namen.
* Annahme: Der Befehl erkennt die Phase aus dem Stand (Abnahme vorhanden: Phase 5) und fragt bei Unklarheit.
* Annahme: Auch in H wird in Phase 5 auf die Ausführung außerhalb der Agenten hingewiesen, nicht ausdrücklich; Konzept und KI-Umsetzung schreiben den ausdrücklichen Hinweis nur oberhalb von H vor.
* Annahme (W-07): Eine für echte Daten freigegebene Umgebung steht im Regelwerk-Profil oder im Abschnitt „Umgebungen“ von `project-profile.md`; ein eigenes Feld im Regelwerk-Profil gibt es dafür nicht.
* Annahme: Der Bericht des Probelaufs wird vom Projektleiter in `migration/` abgelegt oder im Gespräch übergeben.
* Offen: Zielformat des Berichts (maschinenlesbar oder Text) und Bezeichnung der Fallarten.
* Offen: Unterstützte Quellen (Datenbank, Datei, Schnittstelle) hängen von der Technologie ab und stehen im Technologie-Skill.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Aufträge nach `rules/delegation.md` und `rules/agent-contract.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.3.0 | 2026-12-16 | W-07: Phase 5 nennt den Ort für Probelauf und Lauf mit echten Daten (freigegebene Umgebung der Organisation) oder erfragt ihn und trägt ihn unter „Umgebungen“ ein; freigegeben durch den Projektleiter |
