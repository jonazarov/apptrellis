---
status: approved
version: 1.3.0
date: 2026-12-16
---

# CMD-10 `/apptrellis:change`

Ziel in `plugin/`: `skills/change/SKILL.md`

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

Phase 6 (Betrieb und Wartung): Feedback, Fehler und neue Anforderungen sowie Betrieb und Stilllegung zu einer produktiven Anwendung an einer Stelle (`docs/00-project/changes.md`) erfassen und einstufen, die Grundlagen abgleichen lassen und den Change auf dem seiner Einstufung entsprechenden Weg (Schnellspur, Regelweg, Phase 1) führen. Immer zuerst Dokumentation und Konfiguration, dann Code.

## Quellen

* Konzept: Phase 6 (Erfassung und Einstufung, Regelweg, Schnellspur); Phase 7 (Stilllegung); Entscheidungen A-02, A-03, A-09; Grundsätze „Abgleich der Grundlagen“ und „Projektklassen“ (Zeile Betrieb); Querschnittsthemen „Entscheidungsprotokoll und offene Fragen“, „Freigabestand und Versionierung“, „Unabhängige Prüfung“, „Gesprächsführung“; Versions-Nomenklatur.
* KI-Umsetzung: 3.2 (Koordination, Regeln für den Koordinator), 3.3 (Tabellenzeile `change`, letzter Absatz), 3.4 (`change-classifier` und übrige Fachexperten), 3.6, 3.7 (Abgleich der Grundlagen), 4, 5, 6.

## Auslöser und Voraussetzungen

* Auslöser: Befehl des Projektleiters, wenn an einer produktiven Anwendung etwas gemeldet, gewünscht oder zu beheben ist.
* Voraussetzung: Die Anwendung hat Phase 5 erreicht (mindestens ein Release-Tag `vX.Y.Z`, freigegebene Dokumente). Ist das nicht der Fall, meldet der Befehl es, nimmt die Meldung dennoch als Vormerkung auf Wunsch entgegen und verweist auf die Befehle der Phasen 1 bis 5 (Annahme A1).
* Fehlen Projektkonfiguration oder Dokumentationsstruktur: melden, auf `/apptrellis:setup` verweisen, nichts annehmen.

## Eingaben

* Start (KI-Umsetzung 3.3, letzter Absatz): die Leseliste aus `tools/brief.py start change` (TOL-09; Lesetabelle `rules/reading.yaml`): `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`. Der Stand (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen, offene Changes) steht in der Ausgabe von `tools/brief.py start change`; Register und Regeldateien darüber hinaus nur bei Bedarf. Fehlende Voraussetzungen melden, statt Annahmen zu treffen.
* Pflichtlektüre zusätzlich: `changes.md`, fachliche Spezifikation (`requirements.md`), technische Dokumente der betroffenen Module. Vor dem ersten Auftrag an einen Fachexperten `rules/delegation.md`, vor einem Prüfauftrag und beim Auswerten eines Prüfberichts `rules/findings.md`; `rules/security-baseline.md` zum Nachschlagen. `rules/process-elements.yaml` liest der Koordinator nicht selbst (Varianten: Ausgabe von `brief.py`, PROZESSELEMENTE).
* Angaben des Projektleiters: Beschreibung des Anliegens (Feedback, Fehler, Wunsch), Quelle, betroffene Stelle, gewünschtes Verhalten, Abnahmekriterien (werden beim Erfassen erfragt, nicht nachträglich).
* Projektkonfiguration: Element `operations` (Regelweg und Schnellspur nach der Einstufungstabelle, in allen Varianten) sowie Elemente, die die Freigabe betreffen (`independent-review`, `tests`).

## Ablauf

1. **Startschritte und Eröffnung.** Start ausführen (`python`-Interpreter suchen, `tools/brief.py start change` aufrufen, Leseliste lesen; TOL-09). Eröffnung in zwei bis drei Sätzen: Phase 6, Ziel des Gesprächs, vorhandener Stand (letzter Release-Tag, offene Changes). Danach Sitzungsziel erfragen, mit Vorschlägen aus dem Stand (z.B. „Change einstufen“, „Change bis zur Freigabevorlage bringen“).
2. **Erfassen.** Der Koordinator vergibt die nächste `CHG`-ID (höchste aus `docs/00-project/changes.md` und aus den Zweigen `change/*`, plus eins), legt vom Stand von `main` den Zweig `change/<CHG-ID>` an und wechselt dorthin (W-19): Dokumentation, Konfiguration, Code, Tests und Freigaben des Change entstehen dort. Ist der Arbeitsbaum nicht sauber oder läuft die Sitzung schon auf einem Zweig `change/*`, klärt er zuerst mit dem Projektleiter, ob dieser Change fortgesetzt wird. Er nennt andere offene Zweige `change/*` und weist darauf hin, wenn sie dieselben Dokumente berühren. Das Anliegen wird als Change mit dieser ID in `changes.md` aufgenommen: Art (Bug, kleine Änderung, neue Anforderung / Umbau, Upgrade, Betrieb, Stilllegung), Beschreibung, Quelle, betroffene Stelle (Modul, `REQ`-IDs), Abnahmekriterien. Fehlende Angaben werden per Rückfrage mit Optionen erfragt. Mehrere Anliegen werden getrennt als eigene Changes geführt (Annahme A2).
3. **Einstufen.** Der `change-classifier` wird mit Anliegen, betroffenen Dokumenten und den Merkmalen der Tabelle beauftragt und liefert einen Einstufungsvorschlag mit Begründung (nur Bericht). Der Koordinator legt ihn dem Projektleiter zur Bestätigung vor; der Projektleiter entscheidet.

   | Einstufung | Merkmal | Einstieg |
   |---|---|---|
   | Bug | Anwendung weicht von der Dokumentation ab | Schnellspur |
   | Kleine Änderung | Betrifft ein Modul; kein Eingriff in Datenmodell, Rechtemodell, Sicherheit oder Baustein-Katalog | Schnellspur |
   | Neue Anforderung / Umbau | Alles darüber hinaus | Regelweg |
   | Upgrade | Neue Bereiche, grundlegende Änderungen | Phase 1 |

   Zusätzlich kennt `change` die Arten „Betrieb“ (Abhängigkeits-Updates, Benutzerdokumentation, Monitoring-Befunde) und „Stilllegung“ (Phase 7); ihr Einstieg richtet sich nach ihrem Umfang gemäß der Tabelle (A-09).

4. **Einstieg.** Die Einstufungstabelle gilt in allen Varianten, auch in H (A-02): Bug und kleine Änderung gehen in die Schnellspur, neue Anforderung und Umbau in den Regelweg, ein Upgrade zu Phase 1.
5. **Abgleich der Grundlagen.** Oberhalb der Schnellspur (Regelweg, Phase 1) ruft der Befehl den Ablauf von `/apptrellis:sync` (CMD-13) vor dem Einstieg selbst auf. Die Entscheidung des Projektleiters (jetzt, später, bewusst nicht) wird dort protokolliert; der Change fährt danach fort. In der Schnellspur entfällt der Abgleich.
6. **Schnellspur.** Immer zuerst Dokumentation und Konfiguration, dann Code; reduziert ist nur der Freigabeumfang.
   * Fachliche Spezifikation nur anfassen, wenn die Änderung fachlich relevant ist (neue Version, Eintrag im Änderungsprotokoll). Anforderungen gehen direkt in die Spezifikation, nicht ins Entscheidungsprotokoll.
   * Bug bei korrekter Dokumentation: nur der Code wird korrigiert und getestet (`developer`, `tester`). Ist die Dokumentation selbst falsch, wird sie zuerst korrigiert.
   * Technische Dokumentation und Konfiguration der betroffenen Stellen anpassen (`spec-author`); betrifft es Konfiguration, `tools/check_config.py` ausführen.
   * Der Projektleiter erhält eine einzige knappe Freigabevorlage: Was ändert sich in Dokumentation, Konfiguration und Code. Freigabe über `/apptrellis:approve`; die unabhängige Prüfung entfällt in der Schnellspur. Stattdessen prüft allein der Koordinator, ob die geänderte Anforderung gegen bestehende Anforderungen verstößt (A-03).
   * Code, Tests und ggf. Migration (rückwärtsverträglich) erst nach Freigabe der Dokumentation.
7. **Regelweg.** Drei Schritte, jeweils mit Freigabe; beauftragt werden `spec-author`, `developer` und `tester` (B-12):
   1. Fachliche Spezifikation ergänzen oder ändern (`requirements-organizer`; bei Bedarf `requirements-engineer`). Bei Inkonsistenzen und Widersprüchen fordert der Koordinator Freigabe, Entscheidung oder Lösung ein: generell lösen oder befristete Ausnahme (`EXC`).
   2. Technischen Entwurf mit Dokumentation, Konfiguration und betroffenen Mockups anpassen (`spec-author`, `access-designer` bei Rechtemodell, `ui-designer` bei Oberflächen); `check_config.py` ausführen.
   3. Umsetzung nach Phase 4 (`developer`, `tester` einschließlich der Tests aus dem Rechtemodell; Schemaänderungen als rückwärtsverträgliche Migration). Der Hook „kein Code ohne freigegebenen Entwurf“ gilt.
   Freigabe je geändertem Phasenschritt über `/apptrellis:approve` mit Bezug auf die `CHG`-ID (mit Prüfbericht, soweit die Projektkonfiguration es vorsieht; W-17).
8. **Upgrade.** Der Koordinator hält den Change fest und leitet in Phase 1 über (Folge-Befehl `/apptrellis:idea`); die Phasen 1 bis 4 werden mit neuer Versionsnummer erneut durchlaufen.
9. **Wechsel des Weges.** Treffen die Merkmale der Schnellspur im Verlauf nicht mehr zu, schlägt der Koordinator den Wechsel auf den Regelweg vor; der Projektleiter entscheidet.
10. **Abschluss.** Geänderte Markdown-Dokumente tragen eine neue Version; ihr Phasenschritt gilt bis zur erneuten Freigabe als geändert (W-17). Wurde inzwischen ein anderer Change veröffentlicht, bringt der Koordinator den Zweig vor der nächsten Freigabe auf den Stand von `main`; berührt das freigegebene Dateien, gilt der betroffene Schritt als geändert und wird erneut freigegeben. In `main` gelangt der Change nur über `/apptrellis:accept` (Merge und Release-Tag nach Bestätigung). Versionsnummer nach Phase-5-Erreichung: nächsthöheres x, y = 0, z = 1 (Annahme A4). Neue Abhängigkeiten werden gesondert benannt (Mindestregel 8). Abschließend Folge-Befehle nennen.
11. **Betrieb und Stilllegung (Phase 7).** Abhängigkeits-Updates, Benutzerdokumentation und Monitoring-Befunde werden als Change der Art „Betrieb“ geführt. Äußert der Projektleiter den Wunsch, die Anwendung abzulösen, wird ein Change der Art „Stilllegung“ erfasst (Ablösung planen, Daten archivieren oder migrieren, letzten Stand des Repos kennzeichnen). Beide laufen auf dem Weg, den ihr Umfang nach der Tabelle ergibt (A-09).

Rückfragen (mit Antwortoptionen, einschließlich „Triff eine Annahme“; Unterbrechen jederzeit möglich) und Freigaben: Bestätigung der Einstufung; Entscheidung zum Abgleich; Entscheidung bei Widersprüchen; Wechsel des Weges; Freigaben der Dokumente (über `approve`).

Folge-Befehle am Ende (je mit Zweck): `/apptrellis:approve` (Dokumente freigeben), `/apptrellis:sync` (Grundlagen abgleichen), `/apptrellis:idea` (bei Upgrade), `/apptrellis:design`, `/apptrellis:build` (Regelweg), `/apptrellis:accept` (Release), `/apptrellis:status`.

## Ergebnisse

* Change-Eintrag mit `CHG`-ID, Art und Einstufung in `docs/00-project/changes.md` (B-03).
* Zweig `change/<CHG-ID>` mit neuen Versionen der betroffenen Dokumente, Konfiguration, Mockups, Code, Tests.
* Freigabevorlage (Schnellspur: eine knappe; Regelweg: je Phasenschritt über `approve`).
* Protokolleinträge: `decisions.md` (Einstufungs- oder Wegentscheidungen mit Alternativen, Abgleichsentscheidung), `gaps-and-exceptions.md` (Ausnahmen).
* Rückbericht an den Koordinator: Einstufung, gewählter Weg, geänderte Dateien, offene Punkte.

## Regeln und Grenzen

* Geltende Regeln: `rules/core-rules.md`, `rules/security-baseline.md`, `rules/conversation.md`, `rules/review.md`, `rules/process-elements.yaml` (Inhalt über `tools/brief.py`).
* Kein Code vor freigegebener Dokumentation. Kein Setzen eines Freigabestands (nur `approve`). Keine Arbeit an einem Change auf `main`. Kein Merge, kein Release-Tag (nur `accept` nach ausdrücklicher Bestätigung).
* Die Projektkonfiguration wird nicht geändert (nur `configure`); wird sie durch den Change berührt, auf `/apptrellis:configure` verweisen.
* Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter; der Koordinator behebt ohne Rückfrage nur Inkonsistenzen ohne fachliche Wirkung.
* Fachexperten arbeiten ohne Kenntnis des Verlaufs; der Koordinator beauftragt nach `rules/delegation.md` und übergibt Auftrag, Pflichtlektüre (nur Projektdateien, getrennt von Nachschlagewerk; die Plugin-Pflichtlektüre steht in der Datei des Fachexperten), geltende Regeln, Projektkonfiguration. Voneinander unabhängige Aufträge laufen parallel.
* Die Schnellspur ersetzt nie Tests und nie die Dokumentation.

## Modellklasse und Werkzeuge

Beauftragte Fachexperten (Modellklassen laut KI-Umsetzung 3.4): `change-classifier` (niedrig), `requirements-organizer` (mittel), `requirements-engineer` (hoch), `spec-author` (hoch), `access-designer` (hoch), `ui-designer` (mittel), `developer` (mittel), `tester` (mittel), `migration-expert` (mittel, bei Datenmigration), `drift-checker` (mittel, auf Wunsch). Der Koordinator selbst: Modellklasse laut Plattform (Annahme A5). Werkzeuge: Datei lesen und schreiben, Rückfrage mit Optionen, Fachexperte beauftragen, Befehl ausführen (Tests, `check_config.py`, Git).

## Abnahme

* Ein Anliegen erhält eine `CHG`-ID und eine bestätigte Einstufung nach der Tabelle; die Begründung nennt das zutreffende Merkmal.
* Die Einstufungstabelle gilt auch in Variante H: Bug und kleine Änderung führen in die Schnellspur, neue Anforderung und Umbau in den Regelweg, nur ein Upgrade zu Phase 1.
* Oberhalb der Schnellspur wird vor dem Einstieg der Abgleich der Grundlagen ausgeführt; in der Schnellspur nicht.
* In keinem Weg entsteht Code vor freigegebener Dokumentation und Konfiguration; ein Bug bei korrekter Dokumentation ändert nur Code und Tests.
* In der Schnellspur gibt es genau eine knappe Freigabevorlage und keine unabhängige Prüfung; der Koordinator prüft allein die geänderte Anforderung gegen bestehende.
* Im Regelweg folgen die Schritte der Reihenfolge fachliche Spezifikation, technischer Entwurf, Umsetzung.
* Trifft ein Merkmal der Schnellspur im Verlauf nicht mehr zu, wird der Wechsel auf den Regelweg vorgeschlagen.
* Eine neue Anforderung geht direkt in die Spezifikation (neue Version, Änderungsprotokoll), nicht ins Entscheidungsprotokoll.
* Der Befehl setzt keinen Freigabestand, ändert `apptrellis.yaml` nicht und führt weder Merge nach `main` noch Release aus.
* Jeder Change liegt auf einem eigenen Zweig `change/<CHG-ID>`, angelegt vom Stand von `main`; die ID ist auch gegenüber den Zweigen anderer offener Changes eindeutig; andere offene Zweige werden beim Erfassen genannt.
* Eröffnung, Sitzungsziel und Folge-Befehle sind vorhanden.

## Annahmen und offene Punkte

* Annahme (W-19): Der Zweig entsteht beim Erfassen, nicht erst nach der Einstufung, damit auch der Eintrag in `changes.md` auf dem Zweig liegt. Ein verworfener Change bleibt als Eintrag auf seinem Zweig; ob der Zweig gelöscht oder der Eintrag nach `main` übernommen wird, entscheidet der Projektleiter.
* Offen (W-19): Zweig für die Phasen 0 bis 5 des ersten Durchlaufs (KI-Umsetzung 9, Nr. 17).
* A1: „Phase 5 erreicht“ wird am Vorhandensein eines Release-Tags erkannt.
* A2: Mehrere Anliegen werden als getrennte Changes geführt.
* A3: Erledigt (A-02): Die Einstufungstabelle gilt auch in Variante H.
* A4: Die Versionsregel „nächsthöheres x“ wird auch auf Schnellspur-Changes angewandt; ob ein Bugfix wirklich x erhöht, ist im Konzept nicht eindeutig.
* A5: Modellklasse des Koordinators ist nicht festgelegt.
* O1: Erledigt (A-09): Betrieb und Stilllegung laufen über `change` mit eigener Art.
* O2: Erledigt (B-03): Ablageort ist `docs/00-project/changes.md`.
* O3: Ob der Wunsch nach einem Upgrade den Koordinator in `idea` übergeben lässt oder nur auf den Befehl verweist, legen die Quellen nicht fest; angenommen: Verweis.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-02 (Tabelle auch in H, A3 erledigt), A-03 (Koordinator prüft in der Schnellspur), A-09 (Arten Betrieb und Stilllegung, O1 erledigt), B-03 (`changes.md`, O2 erledigt), B-12 (`spec-author`, `developer`, `tester` im Regelweg) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Aufträge nach `rules/delegation.md` und `rules/agent-contract.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.3.0 | 2026-12-16 | W-19: ein Zweig `change/<CHG-ID>` je Change, angelegt beim Erfassen; Hinweis auf andere offene Zweige; Nachziehen auf den Stand von `main`; W-17: Freigabe je Phasenschritt mit Bezug auf die `CHG`-ID; freigegeben durch den Projektleiter |
