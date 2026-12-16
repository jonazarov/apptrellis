---
status: approved
version: 1.3.1
date: 2026-12-16
---

# CMD-06 build

Ziel in `plugin/`: `skills/build/SKILL.md`. Aufruf: `/apptrellis:build`.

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

Phase 4: Die Anwendung wird nach dem freigegebenen Entwurf in Code umgesetzt, einschließlich Tests (auch aus dem Rechtemodell). Ab hier gelten alle Regeln in vollem Umfang; gearbeitet wird nur mit Musterdaten. Der Befehl klärt zu Beginn das Test-System und den Umgang mit einem vorhandenen Prototyp.

## Quellen

* Konzept: Phase 4 (Zu Beginn, Umsetzung, Rücksprung, Vorbereitung der Datenübernahme); Rechtemodell (Prüfungen); Baustein-Katalog (Prüfungen); Projektklassen (Tests); Mindestregeln.
* KI-Umsetzung: 3.3 (`build`, letzter Absatz), 3.4 (`developer`, `tester`), 4, 6 (Hooks, `check_config.py`, Tests aus Rechtemodell), 7.3, 8 (Release-Automatisierung gehört zur Phase 4, Abschnitt 4 letzter Satz).

## Auslöser und Voraussetzungen

* Auslöser: Aufruf `/apptrellis:build`, nach Freigabe des Entwurfs (und gegebenenfalls Abschluss der Phase 3); auch beim Regelweg eines Change (Umsetzung) und nach einer Reifeentscheidung „weitere Schleife: Phase 4“.
* Voraussetzungen: technischer Entwurf (`docs/02-technical/*`, `config/`) ist freigegeben (Tor `design`); die fachliche Spezifikation ebenso (Tor `functional-spec`); ist `prototype` in der Projektkonfiguration vorgesehen, ist Phase 3 abgeschlossen oder bewusst übersprungen (`DEC`). Fehlt etwas, meldet der Befehl es und verweist auf `/apptrellis:design`, `/apptrellis:approve` bzw. `/apptrellis:prototype`; kein Code ohne freigegebenen Entwurf (Hook auf `src/`).

## Eingaben

* Pflichtlektüre des Koordinators: die Leseliste aus `tools/brief.py start build` (TOL-09; Lesetabelle `rules/reading.yaml`): `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`; freigegebene fachliche Spezifikation, freigegebener Entwurf (Datenmodell, Baustein-Katalog, Rechtemodell, Sicherheitsanforderungen, Modul-Dokumentation, `config/`), `rulebook-profile.md` (falls vorhanden); von den Technologie-Skills nur die Punkte 2, 3 und 4 (`tools/brief.py tech <name> 2 3 4`); `rules/security-baseline.md` zum Nachschlagen. Vor dem ersten Auftrag an einen Fachexperten `rules/delegation.md`. Pflichtlektüre der Aufträge: Spezifikation, Entwurf mit `config/`, die nötigen Punkte der Technologie-Skills, `rules/core-rules.md`, `rules/agent-contract.md`, `rules/security-baseline.md`, `rulebook-profile.md` (falls vorhanden), `ways-of-working.md`.
* Nachschlagen: Mockups, `prototype/` (falls vorhanden), `design-notes.md`.
* Angaben des Projektleiters: Test-System, Umgang mit dem Prototyp, Freigaben bei Änderungen am Entwurf, Prüfung neuer Abhängigkeiten, Entscheidungen beim Rücksprung.
* Projektkonfiguration: `tests`, `prototype`, `independent-review`, `technical-design`; die Tests richten sich nach der Variante (H Grundfunktionen; T zusätzlich Oberflächentests der Kernabläufe; E zusätzlich Nutzertest; die Härtungsprüfung gehört zur Abnahme in Phase 5, A-04).

## Ablauf

1. **Start.** Der Koordinator sucht einen Interpreter ab Python 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet; findet er keinen, bricht er ab und verweist auf `/apptrellis:setup`) und führt `tools/brief.py start build` aus (TOL-09). Die Ausgabe nennt Voraussetzungen (Zeilen `STOP`, `HINWEIS`), den Stand des Projekts in Kurzform (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste; er liest die Dateien unter „LESEN“ vollständig, die weiteren Listen erst zu ihrem Anlass. Die Prüfung von PyYAML und der Zusatzpakete entfällt; `brief.py` meldet sie als `HINWEIS`. Die einzelnen Register und Regeldateien liest er darüber hinaus nur bei Bedarf. Zusätzlich liest er die befehlsspezifischen Projektdateien (siehe Eingaben). Fehlende Voraussetzungen meldet er, statt Annahmen zu treffen. Voraussetzungen prüft er anhand der Ausgabe (siehe oben).
2. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 4, Ziel, Stand. Rückfrage nach dem Sitzungsziel, z.B. „Test-System einrichten“, „Bausteine und Zugriffsschicht bauen“, „Modul <X> umsetzen“, „Stand zur Reifeentscheidung bringen“.
3. **Zu Beginn.**
   1. *Konfigurationsprüfung:* `tools/check_config.py` ausführen; Befunde zuerst klären (Entwurf anpassen und zur Freigabe vorlegen), bevor Code entsteht.
   2. *Test-System:* Der Koordinator erfragt das Test-System (Rückfrage mit Optionen: lokal, vorhandenes Test-System, einzurichten) und richtet es ggf. mit dem Projektleiter ein; Agenten arbeiten lokal oder auf dem Test-System, nie auf dem Produktionsserver. Das Ergebnis wird im Abschnitt „Umgebungen“ von `project-profile.md` eingetragen (A-07); ein dort eingetragener Test-System-Host ist von der Server-Sperre (HOK-07) ausgenommen (A-08). Als Test-System kann lokales Docker dienen.
   3. *Prototyp (falls `prototype/` existiert):* Der Projektleiter entscheidet: neu aufbauen oder Code übernehmen. Verbietet das Regelwerk-Profil die Übernahme von Prototyp-Code, wird neu aufgebaut, ohne Rückfrage. Bei Übernahme prüft und korrigiert der `developer` den Code gegen Entwurf, Baustein-Katalog, Rechtemodell und alle Regeln, bevor er nach `src/` gelangt; der Prototyp-Stand selbst wird nie ausgeliefert. Die Entscheidung wird als `DEC` protokolliert.
   4. *Release-Automatisierung:* Sie gehört nicht zur Repo-Vorlage; sie hängt von Technologie und Regelwerk ab und wird in dieser Phase eingerichtet (siehe offene Punkte). Merge und Release-Tag bleiben bestätigungspflichtig.
4. **Umsetzung, Stück für Stück.** Der Koordinator zerlegt die Arbeit nach Modulen und Anforderungen und beauftragt den `developer` (voneinander unabhängige Aufträge parallel, Nachbesserungen als Rückauftrag an denselben Fachexperten). Reihenfolge: zuerst die allgemeinen Grundlagen (Bausteine nach Baustein-Katalog, zentrale Zugriffsschicht nach `config/permissions.yaml`), dann die Module, die nur konfigurieren und auf Regeln verweisen. Jedes Stück Code berücksichtigt die allgemeine und die modulspezifische Dokumentation und Konfiguration; Code und Tests nennen die zugehörige `REQ`-ID.
5. **Tests.** `tester` beauftragen: Unit-Tests und, nach Variante, Oberflächentests der Kernabläufe gegen die vorgegebene Dokumentation und Konfiguration; Tests aus dem Rechtemodell (je Rolle, Objekt und Operation ein erlaubter oder verbotener Zugriff, je Sichtbarkeitsbereich ein Fall diesseits und jenseits der Grenze); nur Musterdaten. Der Koordinator führt die Tests aus und meldet das Ergebnis. Fehlgeschlagene Tests werden vor Abschluss behoben.
6. **Ergibt sich, dass der Entwurf nicht ausreicht oder sich widerspricht,** werden zuerst Dokumentation und Konfiguration angepasst und dem Projektleiter zur Freigabe vorgelegt (neue Version, `approve`); erst danach wird der Code geschrieben. Eine Anforderung oder deren Änderung geht direkt in die Spezifikation, nicht als `DEC`.
7. **Schemaänderungen** erfolgen als rückwärtsverträgliche Migration (erst erweitern, später aufräumen), damit ein Rollback möglich bleibt.
8. **Neue Abhängigkeiten:** Vor dem ersten Code einer Technologie im Projekt und vor jeder neuen Abhängigkeit ruft der Koordinator über die Quellen aus Punkt 2 des Technologie-Skills die aktuelle unterstützte Version und offene Sicherheitshinweise ab und hält sie mit Abrufdatum in der technischen Spezifikation fest; sie stehen nicht im Skill (KI-Umsetzung 3.5). Der Hook meldet Änderungen an Abhängigkeitsdateien; der Koordinator legt sie dem Projektleiter zur Prüfung vor (existiert das Paket, wird es gepflegt?); Versionen werden festgeschrieben.
9. **Datenübernahme:** Sind Daten aus einem Altsystem oder anderen Systemen zu übernehmen, schlägt der Koordinator `/apptrellis:migrate` vor; die Vorbereitung gehört in diese Phase. `build` selbst baut kein Migrationsskript.
10. **Rücksprung.** Kleine Ergänzungen lassen sich innerhalb der Phase einarbeiten. Überschreiten sie das, schlägt der Koordinator die Rückkehr vor; der Projektleiter entscheidet: Phase 1 (fachliche Änderung), Phase 2 (Entwurf grundlegend nachzubessern: Technologie, Datenmodell, Baustein-Katalog, Rechtemodell), Phase 3 (Lösungsweg zuerst am Prototyp erproben). Danach werden die folgenden Phasen erneut durchlaufen, soweit sie betroffen sind.
11. **Abgleich auf Wunsch.** Der Koordinator bietet den `drift-checker` an (Module am Baustein-Katalog vorbei, Datenzugriffe an der Zugriffsschicht vorbei); er ist vor jedem Release Pflicht und wird in `accept` ausgeführt.
12. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, wird eine `LRN` abgeleitet, bestätigt und in `ways-of-working.md` eingetragen.
13. **Abschluss.** Ist das Sitzungsziel weitgehend erreicht, Gratulation und Unterbrechungsstelle. Folge-Befehle mit Zweck: `/apptrellis:migrate` (Migrationsskript), `/apptrellis:approve` (geänderte Entwurfsdokumente), `/apptrellis:decide` (Reifeentscheidung nach der Umsetzung), `/apptrellis:status`.

## Ergebnisse

| Datei | Status |
|---|---|
| `src/` | Code der Anwendung |
| `tests/` | Unit-, Oberflächen- und Rechtemodell-Tests |
| neue Versionen von Entwurfsdokumenten und `config/` | bei Anpassungen; der Phasenschritt gilt dann als geändert und wird erneut freigegeben |
| `docs/00-project/decisions.md` | `DEC` zu Prototyp-Umgang, Test-System, Abhängigkeiten, Rücksprung |
| `docs/00-project/gaps-and-exceptions.md` | bekannte Lücken und befristete Ausnahmen |

Rückbericht im Gespräch: umgesetzte Anforderungen, Testergebnis, offene Lücken, Hinweise.

## Regeln und Grenzen

* Alle Regeln gelten in vollem Umfang: Mindestregeln, Sicherheits-Grundanforderungen, Baustein-Katalog (Module konfigurieren nur), Rechtemodell (nur über die Zugriffsschicht), Regelwerk.
* Kein Code ohne freigegebenen Entwurf; keine Änderung des Entwurfs ohne Freigabe der neuen Version.
* Gearbeitet wird nur mit Musterdaten; keine echten Personendaten, keine Secrets in Repo, Image, Chat oder Log (Gerät eines hinein, wird es sofort erneuert).
* Der Befehl führt weder Merge noch Release aus und greift nicht auf den Produktionsserver zu.
* Verletzt eine Aufgabe eine Mindestregel, hält der Koordinator an und sagt, was und warum.
* Aufträge an Fachexperten nach `rules/delegation.md`: Pflichtlektüre getrennt von Nachschlagedateien, geltende Regeln, Projektkonfiguration; die Pflichtlektüre aus dem Plugin steht in der Datei des Fachexperten, der Auftrag führt nur Projektdateien auf; Rückbericht nennt gelesene Dateien.

## Modellklasse und Werkzeuge

* Fachexperten: `developer` (mittel), `tester` (mittel), optional `drift-checker` (mittel).
* Werkzeuge (Plattformbegriffe): Datei lesen und schreiben (in `src/` nur mit freigegebenem Entwurf, durch Hook gesichert), Befehl ausführen (Tests, `tools/check_config.py`, Container), Rückfrage mit Optionen, Fachexperten beauftragen, Browser (Oberflächentests).

## Abnahme

1. Ohne freigegebenen Entwurf wird kein Code geschrieben; der Befehl meldet die fehlende Voraussetzung.
2. `check_config.py` läuft zu Beginn; Befunde werden vor dem Code geklärt.
3. Das Test-System wird erfragt; die Entscheidung ist festgehalten.
4. Existiert `prototype/`, entscheidet der Projektleiter über neu aufbauen oder Übernahme; bei Verbot im Regelwerk-Profil wird neu aufgebaut; übernommener Code wird vor der Aufnahme in `src/` gegen Entwurf, Baustein-Katalog, Rechtemodell und Regeln geprüft und korrigiert.
5. Reicht der Entwurf nicht aus oder widerspricht er sich, werden zuerst Dokumentation und Konfiguration angepasst und zur Freigabe vorgelegt, dann der Code.
6. Code, Konfiguration und Tests nennen `REQ`-IDs; Module enthalten keinen eigenen Oberflächen-Code und keine eigenen Rechteprüfungen.
7. Aus `config/permissions.yaml` liegen Tests je Rolle, Objekt und Operation (erlaubt und verboten) und je Sichtbarkeitsbereich (diesseits und jenseits) vor und laufen.
8. Schemaänderungen sind rückwärtsverträglich.
9. Neue Abhängigkeiten werden dem Projektleiter zur Prüfung vorgelegt; Versionen sind festgeschrieben.
10. Bei Bestandsdaten wird `/apptrellis:migrate` vorgeschlagen.
11. Es entstehen keine echten Personendaten und keine Secrets im Repo; weder Merge noch Release-Tag werden ausgeführt.
12. Eröffnung, Sitzungsziel und Folge-Befehle sind vorhanden.

## Annahmen und offene Punkte

* Erledigt (A-07): Das Test-System steht im Abschnitt „Umgebungen“ von `project-profile.md`.
* Annahme: Die Reihenfolge Grundlagen vor Modulen ergibt sich aus „Module konfigurieren nur“.
* Annahme: Der Koordinator führt die Tests selbst aus (Befehl ausführen) und leitet die Berichte weiter.
* Offen: Wer die Release-Automatisierung einrichtet (Koordinator, `developer` oder Projektleiter) und in welcher Datei sie liegt; die Quellen sagen nur, dass sie in Phase 4 eingerichtet wird und die Auslieferung außerhalb der Agenten läuft.
* Offen: Branch-Konventionen für Code (Merge nur mit Bestätigung in `accept`).
* Offen: Reichweite des Hooks „Abhängigkeiten“. Erledigt: Prüfliste „Code“ (KI-Umsetzung 9, Nr. 12, TPL-08).
* Erledigt (A-05): Die Reifeentscheidung (CMD-08) bietet Phase 3 an, wenn die Projektkonfiguration einen Prototyp vorsieht.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-04 (Härtungsprüfung zur Abnahme), A-05 (Rücksprung Phase 3 erledigt), A-07/A-08 (Test-System in „Umgebungen“, von Server-Sperre ausgenommen) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Aufträge nach `rules/delegation.md` und `rules/agent-contract.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.3.0 | 2026-12-15 | Aktuelle Version und Sicherheitshinweise vor dem ersten Code einer Technologie und vor neuen Abhängigkeiten über Punkt 2 des Skills abrufen (KI-Umsetzung 3.5); freigegeben durch den Projektleiter |
| 1.3.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
