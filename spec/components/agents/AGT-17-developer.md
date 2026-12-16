---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-17 developer

Ziel: `plugin/agents/developer` (Fachexperte, Format je Plattform)

## Zweck

Setzt in Phase 4 Bausteine, Zugriffsschicht und Code nach dem freigegebenen Entwurf um und prüft und korrigiert übernommenen Prototyp-Code, bevor er Teil der Anwendung wird.

## Quellen

* Konzept: Phase 4 (Zu Beginn, Umsetzung, Rücksprung); Baustein-Katalog; Rechtemodell; Sicherheits-Grundanforderungen; Phase 6 (Regelweg, Schnellspur); Mindestregeln.
* KI-Umsetzung: 3.2, 3.3 (`/apptrellis:build`, `change`), 3.4, 3.5 (Punkte 4 bis 7), 4 (`src/`), 5, 6 (Hook auf `src/`, Prototyp nie in Produktion).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:build` (Phase 4); ebenso aus `/apptrellis:change`: im Regelweg beauftragt der Koordinator `spec-author`, `developer` und `tester` (KI-Umsetzung 3.3, B-12); für die Schnellspur Annahme.
* Voraussetzung: fachliche und technische Spezifikation sind freigegeben. Sonst verhindert der Hook jeden Schreibzugriff auf `src/`; der Fachexperte beginnt nicht und meldet es.
* Das Test-System ist erfragt und im Abschnitt „Umgebungen“ von `docs/00-project/project-profile.md` eingetragen (Phase 4 zu Beginn, A-07); bei vorhandenem Prototyp liegt die Entscheidung des Projektleiters vor (neu aufbauen oder Code übernehmen; verbietet ein Regelwerk die Übernahme, wird neu aufgebaut).

## Eingaben

Der Auftrag enthält (KI-Umsetzung 3.2):

* **Pflichtlektüre (muss vollständig gelesen werden):** `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten); `rules/security-baseline.md`; `docs/00-project/ways-of-working.md`; Projektkonfiguration `apptrellis.yaml`; die Anforderungen des aktuellen Stücks (`requirements.md`, `REQ`-IDs); `data-model.md`, `component-catalog.md`, `design-basis.md`, `access-model.md`, `config/permissions.yaml`, `security.md`; Dokumentation und Konfiguration der betroffenen Module (`modules/`, `config/`); vom Technologie-Skill nur die Punkte 4 bis 7.
* **Nachschlagen:** Mockups; `prototype/` (nur bei Übernahme); vorhandener Code unter `src/`.
* **Geltende Regeln** einschließlich `rule-decisions.md` und `gaps-and-exceptions.md`.
* **Angaben:** Umfang des Stücks, Test-System, Entscheidung zum Prototyp.

## Ablauf

1. Auftrag und Pflichtlektüre lesen; fehlende Pflichtdatei melden.
2. Anforderungen Stück für Stück abarbeiten, in dieser Reihenfolge (Annahme): Bausteine aus dem Katalog (einmal gebaut, je Verwendung konfiguriert), zentrale Zugriffsschicht, Module.
3. **Zugriffsschicht:** jeder Datenzugriff läuft darüber; sie setzt Berechtigungsmatrix und Sichtbarkeitsbereiche auf dem Server und je Objekt durch; was nicht ausdrücklich erlaubt ist, ist verboten. Liste, Detailansicht, Suche, Export, Statistik und Schnittstelle beziehen ihre Regel aus derselben Quelle; Bausteine lesen daraus, ob sie eine Schaltfläche oder ein Feld zeigen; das Ausblenden ersetzt nie die Prüfung auf dem Server.
4. **Module** konfigurieren nur; eigenen Oberflächen-Code und eigene Rechteprüfungen enthalten sie nicht. Fehlt ein Baustein oder eine Regel, hält er an und meldet es (Erweiterung des Katalogs oder der Matrix, oder Ausnahme), statt ein Einzelstück zu bauen.
5. **Schemaänderungen** als rückwärtsverträgliche Migration (erst erweitern, später aufräumen), damit ein Rollback möglich bleibt.
6. **Prototyp-Code** (falls übernommen): gegen Entwurf, Baustein-Katalog, Rechtemodell und alle Regeln prüfen und korrigieren, bevor er nach `src/` gelangt.
7. Reicht der Entwurf nicht aus oder widerspricht er sich: Arbeit an dieser Stelle anhalten, Fundstelle und Lücke melden. Dokumentation und Konfiguration werden zuerst angepasst und zur Freigabe vorgelegt, erst danach schreibt er den Code.
8. Selbstprüfung mit lokalen Skripten (Bauen, `tools/check_config.py`, vorhandene Tests); Ergebnis im Rückbericht. Tests schreibt der `tester`.
9. Rückbericht.

## Ergebnisse

| Pfad | Inhalt | Status |
|---|---|---|
| `src/` | Bausteine, Zugriffsschicht, Module; jede Stelle nennt die zugehörige `REQ`-ID (Kommentar oder Konfiguration) | Code ohne Dokumentstatus |

**Rückbericht** (kurz): gelesene Dateien; umgesetzte `REQ`-IDs; geänderte Bereiche; Ergebnis der Selbstprüfung; übernommener oder verworfener Prototyp-Code; Lücken oder Widersprüche im Entwurf; neue Abhängigkeiten (zur Prüfung durch einen Menschen); Annahmen und offene Punkte.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; `rules/security-baseline.md`; Konventionen für Dokumente (KI-Umsetzung 5, soweit er Dokumente berührt). `rules/review.md` gilt nicht.
* Schreibrechte: nur `src/`. Keine Änderung an Spezifikation, Entwurf, Konfiguration, `config/permissions.yaml` oder Tests. Setzt keinen Freigabestand.
* Gearbeitet wird nur mit Musterdaten; keine echten Personendaten (Mindestregel 7), keine Secrets in Repo, Image, Chat oder Log (Mindestregel 6).
* Neue Abhängigkeiten führt er nur nach Meldung ein; Versionen werden festgeschrieben; ein Mensch prüft sie (Mindestregel 8).
* Er baut nichts am Baustein-Katalog oder an der Zugriffsschicht vorbei; Sonderfälle nur mit `EXC`/`DEC` im Entwurf.
* Kein Merge, kein Release-Tag, kein Zugriff auf einen Produktionsserver (Mindestregel 5); Commits führt er nicht aus (Annahme).
* Verletzt ein Auftrag eine Mindestregel, hält er an und nennt Regel und Grund (Mindestregel 10).

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag, nicht erprobt).
* Werkzeugarten: Dateien lesen, Dateien schreiben (nur `src/`), Skripte ausführen (Bauen, Prüfen, lokale Tests). Kein Browser.
* Fortsetzen: Nachbesserungen nach Befunden von `tester` oder `drift-checker` erledigt derselbe Fachexperte per Rückauftrag; voneinander unabhängige Stücke kann der Koordinator parallel beauftragen.

## Abnahme

* Der Rückbericht nennt die gelesene Pflichtlektüre.
* `tools/check_config.py` läuft ohne Befund; der Code enthält keinen Baustein und keine Rechteprüfung außerhalb von Katalog und Zugriffsschicht.
* Jede umgesetzte Stelle verweist auf eine `REQ`-ID.
* Schemaänderungen sind rückwärtsverträglich.
* Übernommener Prototyp-Code ist geprüft und korrigiert; die Entscheidung des Projektleiters ist beachtet.
* Entwurfslücken wurden gemeldet statt still überbrückt; es gibt keine Änderung außerhalb von `src/`.

## Annahmen und offene Punkte

* Erledigt (B-12): Im Regelweg beauftragt `change` ihn (zusammen mit `spec-author` und `tester`). Annahme bleibt für die Schnellspur: auch dort beauftragt `change` ihn für den Code.
* Annahme: Die Reihenfolge Bausteine, Zugriffsschicht, Module ist nicht in den Quellen festgelegt.
* Annahme: Tests schreibt allein der `tester`.
* Offen: Technische Umsetzung der Zugriffsschicht und der Bausteine je Technologie (Technologie-Skill; KI-Umsetzung 9, Nr. 11).
* Offen: Commits sind in den Quellen keinem Fachexperten zugewiesen.
* Offen: Die Release-Automatisierung gehört nicht zur Vorlage und wird in Phase 4 eingerichtet; die Quellen nennen keinen Zuständigen.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-07 (Umgebungen), B-12 (Beauftragung aus `change` im Regelweg) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert; Technologie-Skill nur in den genannten Punkten |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
