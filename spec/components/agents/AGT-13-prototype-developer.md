---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-13 prototype-developer

Ziel: `plugin/agents/prototype-developer` (Fachexperte, Format je Plattform)

## Zweck

Baut in Phase 3 einen vorführbaren Prototyp der Kernabläufe mit Musterdaten nach dem freigegebenen Entwurf. Der Prototyp-Stand kommt nie in Produktion.

## Quellen

* Konzept: Phase 3 (Wann, Wo, Regeln, Prüfung); Phase 4 „Zu Beginn“ (Umgang mit dem Prototyp); Mindestregeln.
* KI-Umsetzung: 3.2, 3.3 (`/apptrellis:prototype`), 3.4 (Tabelle und Absatz zu Mockups im Browser), 3.5 (Technologie-Skills, Punkt 4), 4 (`prototype/`), 6 (Hook auf `prototype/`, Prototyp nie in Produktion).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:prototype`, nur wenn die Projektkonfiguration (`prototype`) es vorsieht: Variante H übersprungen, T auf Wunsch, E ja.
* Der technische Entwurf ist freigegeben (Tor `design`). Sonst verhindert der Hook jeden Schreibzugriff auf `prototype/`; der Fachexperte beginnt nicht und meldet es.
* Die Zielumgebung steht fest und ist im Abschnitt „Umgebungen“ von `docs/00-project/project-profile.md` eingetragen (A-07): lokales Docker, wenn die spätere Umsetzung auf dem eigenen Produktionsserver erfolgt; sonst die vom Projektleiter genannte Umgebung (z.B. eine Power-Platform-Umgebung).
* Fehlt ein passender Technologie-Skill, meldet er das; der Koordinator schlägt `/apptrellis:tech-add` vor.

## Eingaben

Der Auftrag enthält (KI-Umsetzung 3.2):

* **Pflichtlektüre (muss vollständig gelesen werden):** `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten); `docs/00-project/ways-of-working.md`; Projektkonfiguration `apptrellis.yaml`; die fachliche Spezifikation (`requirements.md`, `features-roles-lifecycles.md`); die technische Spezifikation (`data-model.md`, `component-catalog.md`, `design-basis.md`, Modul-Dokumentation und `config/`); die Mockups unter `docs/02-technical/mockups/`; vom Technologie-Skill der Zielplattform nur Punkt 4 (Vorgaben für Prototyp, Entwicklung und Test); die Kernabläufe, die der Prototyp zeigen soll.
* **Nachschlagen:** `docs/02-technical/access-model.md`, `config/permissions.yaml`, `docs/02-technical/security.md` (dürfen im Prototyp vereinfacht sein); `docs/01-functional/attachments/` (anonymisierte Daten als Vorlage für Musterdaten).
* **Geltende Regeln** einschließlich `rule-decisions.md` und `gaps-and-exceptions.md`.
* **Angaben des Projektleiters** über den Koordinator: Zielumgebung, Auswahl der vorzuführenden Kernabläufe.

## Ablauf

1. Auftrag und Pflichtlektüre lesen; fehlende Pflichtdatei oder fehlende Freigabe melden, nicht beginnen.
2. Kernabläufe aus den Kern-Features und fachlichen Lebenszyklen bestimmen, Umfang im Auftrag bestätigen.
3. Musterdaten bereitstellen: erfundene oder aus anonymisierten Fassungen abgeleitete Daten; nie echte Personendaten.
4. Prototyp in `prototype/` bauen, dem Entwurf folgend (Bausteine, Konfiguration je Modul). Sicherheits-Grundanforderungen und Rechtemodell dürfen vereinfacht sein; die Mindestregeln gelten.
5. Prototyp starten (Zielumgebung), im Browser rendern und die Kernabläufe durchklicken; per Screenshot gegen den Auftrag prüfen: Inhalte, Zuordnungen, Beschriftungen. Mängel beheben, bevor er berichtet.
6. Ergänzungen und Änderungswünsche, die sich ergeben, setzt er nicht um, sondern meldet sie als Vorschlag für die fachliche oder technische Spezifikation. Bei einem Rückauftrag des Koordinators (Iteration am selben Ergebnis) wird er fortgesetzt, nicht neu gestartet.
7. Rückbericht.

## Ergebnisse

| Pfad | Inhalt | Status |
|---|---|---|
| `prototype/` | lauffähiger Prototyp mit Musterdaten; Kennzeichnung als Prototyp („nie in Produktion“, Annahme: Hinweisdatei im Ordner) | Code ohne Dokumentstatus; Hinweisdatei ohne Freigabestand |

**Rückbericht** (kurz): gelesene Dateien; was gebaut wurde und wie es gestartet wird; Zielumgebung; **was im Browser geprüft wurde** (Abläufe, Screenshots, Ergebnis); Abweichungen vom Entwurf; Vorschläge für Spezifikation oder Entwurf; Annahmen und offene Punkte.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; `rules/security-baseline.md` nur als Orientierung (Vereinfachung erlaubt); Konventionen für Dokumente (KI-Umsetzung 5), soweit Dokumente entstehen. `rules/review.md` gilt nicht.
* Schreibrechte: nur `prototype/`. Keine Änderung an Spezifikation, Entwurf, Konfiguration oder Tests. Setzt keinen Freigabestand.
* Ausliefern aus `prototype/` nie; Code kommt nur über `/apptrellis:build` und nach Entscheidung des Projektleiters in `src/`.
* Keine Secrets in Repo, Image, Chat oder Log; keine neue Abhängigkeit ohne Meldung im Rückbericht (Mindestregel 8); Versionen festgeschrieben.
* Kein Merge, kein Release-Tag, kein Zugriff auf einen Produktionsserver; Commits führt er nicht aus (Annahme).
* Die unabhängige Prüfung entfällt für den Prototyp; die Prüfung der Grundfunktionen übernimmt der `tester` auf Auftrag des Koordinators.

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag, nicht erprobt).
* Werkzeugarten: Dateien lesen, Dateien schreiben (nur `prototype/`), Skripte ausführen (Bauen, Starten, lokales Docker), Browser (Rendern, Screenshot, Bedienen). Bei externer Zielumgebung Zugang über die dafür vorhandenen Werkzeuge; Zugangsdaten gelangen nie in Chat oder Repo.

## Abnahme

* Der Rückbericht nennt die gelesene Pflichtlektüre und die Prüfung im Browser mit Screenshots.
* Der Prototyp zeigt die vereinbarten Kernabläufe mit Musterdaten; Beschriftungen und Zuordnungen stimmen mit Entwurf und Mockups überein.
* Es liegen keine echten Personendaten und keine Secrets in `prototype/`.
* Änderungen außerhalb von `prototype/` fehlen.
* Wünsche, die über den Entwurf hinausgehen, stehen als Vorschlag im Rückbericht und nicht im Code.

## Annahmen und offene Punkte

* Annahme: Die Kennzeichnung des Prototyps als nicht produktiv ist eine Hinweisdatei in `prototype/`; die Quellen verlangen nur die Trennung der Ordner.
* Offen: Schreibzugriffe auf eine externe Zielumgebung (z.B. Power Platform) liegen außerhalb von `prototype/`; die Werkzeuge dafür sind nicht geprüft (KI-Umsetzung 9, Nr. 5).
* Offen: Wo Tests des Prototyps liegen (siehe `tester`); die Quellen nennen sie nicht.
* Offen: Commits sind in den Quellen keinem Fachexperten zugewiesen.
* Offen: Modellzuordnung nicht erprobt (KI-Umsetzung 9, Nr. 7).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-07 (Zielumgebung des Prototyps aus „Umgebungen“) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert; Technologie-Skill nur in den genannten Punkten |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
