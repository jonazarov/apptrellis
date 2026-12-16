---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-09 mockup-builder

Ziel: `plugin/agents/mockup-builder` (Fachexperte, Format je Plattform).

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

## Zweck

Der Fachexperte baut in Phase 1 Mockups der allgemeinen Richtung, die dem Projektleiter die Anforderungen veranschaulichen, und bildet Screenshots (auch aus der Vorführung eines Altsystems) als schematische Mockups mit erfundenen Daten nach, ohne echte Personendaten ins Repo zu bringen.

## Quellen

* Konzept: Phase 1 (Einleitung „Mockups“, Abgrenzung zum WIE, „Screenshots, Daten und Vorführungen im Gespräch“), Mindestregel 7, Projektklassen (Mockups).
* KI-Umsetzung: 3.2, 3.3 (`idea`, `anonymize`), 3.4 (Zeile `mockup-builder`, letzter Absatz), 4, 5, 7.2.

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:idea` (Mockups der allgemeinen Richtung; Nachbau eines Screenshots; Nachbau von Ansichten aus der Vorführung eines Altsystems).
* Iterationen am selben Mockup setzt der Koordinator mit kleinen Rückaufträgen am selben Fachexperten fort.
* Voraussetzung: Features, Rollen und Lebenszyklen sind benannt (`features-roles-lifecycles.md`); für den Nachbau liegt das Original in `raw/` oder die Beschreibung der Vorführung in `intake-notes.md` bzw. `legacy-analysis.md` vor. Fehlt eine Pflichtdatei, meldet er das.
* Verbietet das Regelwerk-Profil, dass das Modell echte Daten sieht, erhält er das Original nicht, sondern nur die vom lokalen Skript unkenntlich gemachte Fassung (7.2). Der Auftrag nennt das ausdrücklich.

## Eingaben

Pflichtlektüre („muss vollständig gelesen werden“):

* Gegenstand laut Auftrag: Kern- und unterstützende Features, Rollen, Lebenszyklen aus `docs/01-functional/features-roles-lifecycles.md`; bei Nachbau das Original (`raw/`) bzw. die unkenntlich gemachte Fassung
* `docs/00-project/rulebook-profile.md` (nur mit Regelwerk; Punkt 6: darf das Modell echte Daten sehen)
* `docs/00-project/ways-of-working.md`, `docs/00-project/rule-decisions.md`, `docs/00-project/gaps-and-exceptions.md`
* `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten)
* Projektkonfiguration `apptrellis.yaml`

Nachschlagen: `docs/01-functional/intake-notes.md`, `docs/01-functional/requirements.md`, `docs/01-functional/design-notes.md`, `docs/01-functional/legacy-analysis.md`, bestehende Mockups, gewählte Gestaltungsrichtung (`design-basis.md`, soweit vorhanden).

## Ablauf

1. Pflichtlektüre lesen; Art des Auftrags klären (allgemeine Richtung oder Nachbau).
2. **Mockups der allgemeinen Richtung:** Kernansichten der Kern-Features, die die Anforderungen für den Projektleiter greifbar machen; schematisch, mit erfundenen Daten. Keine Einzelheiten festlegen (Anordnung, Farben, Position von Schaltflächen). Äußert der Projektleiter solche Wünsche, nennt der Fachexperte sie im Rückbericht für die Vormerkung in `design-notes.md`.
3. **Nachbau eines Screenshots:** Das Bild als schematisches Mockup mit erfundenen Daten nachbauen und beschreiben (Inhalt, Aufbau, Besonderheiten). Beziehungen bleiben erhalten (dieselbe Person erhält dieselben erfundenen Werte). Das Original bleibt in `raw/`; er speichert es nicht um.
4. **Nachbau aus der Vorführung eines Altsystems:** Ansichten aus den vom Koordinator festgehaltenen Notizen mit erfundenen Daten nachbauen. Passwörter, Passwort-Hashes oder Zugangsdaten übernimmt er nirgends; Screenshots der Vorführung werden nicht gespeichert.
5. Das fertige Mockup im Browser rendern und anhand eines Screenshots gegen den Auftrag prüfen: Inhalte, Zuordnungen (z.B. Daten zum richtigen Objekt oder zur richtigen Rolle), Beschriftungen. Fehler beheben, bevor er berichtet.
6. Iteration auf Rückauftrag mit demselben Kontext.
7. Rückbericht mit Angabe, was geprüft wurde.

## Ergebnisse

| Datei | Phasenschritt | Inhalt |
|---|---|---|
| Mockup-Dateien in `docs/01-functional/mockups/`, je Mockup eine Datei | `functional-mockups` | Mockup der allgemeinen Richtung bzw. Nachbau, mit Beschreibung, bezogen auf Features oder Lebenszyklen; bei Nachbau Hinweis auf die Herkunft ohne Pfad ins `raw/` |

Rückbericht an den Koordinator: Zusammenfassung, gelesene Dateien, Pfade der Mockups, was im Browser geprüft wurde, Wünsche zum WIE für `design-notes.md`, Annahmen.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md` (insbesondere Mindestregel zu echten Personendaten); Konventionen KI-Umsetzung 5. `rules/review.md` gilt nicht.
* Schreibrechte: nur fachliche Mockups (`docs/01-functional/mockups/`). Er schreibt nichts in `attachments/`, `raw/`, Spezifikationen oder `design-notes.md`; er setzt keinen Freigabestand.
* Keine echten Personendaten in Mockups oder Beschreibungen; Daten sind erfunden. Echte Daten aus einem Original dürfen nicht abgeschrieben werden.
* Bei Verbot des Sehens echter Daten: keine Originale öffnen.
* Keine Anmeldung, keine Eingabe von Zugangsdaten, keine Änderungen im Altsystem; er führt das Altsystem nicht selbst vor.
* Mockups der Phase 1 legen keine Einzelheiten der Oberfläche fest; sie sind keine Bausteine und keine Entwurfs-Mockups (Phase 2, AGT-10).

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag; Zuordnung in der Plattformdatei änderbar).
* Werkzeuge: Dateien lesen und schreiben, Bilder betrachten (Original, Screenshot), Browser zum Rendern des Mockups mit Screenshot (laut KI-Umsetzung 3.4, letzter Absatz), Dateisuche. Keine Websuche.

## Abnahme

* Rückbericht bestätigt die Pflichtlektüre und nennt, was im Browser anhand eines Screenshots geprüft wurde (Inhalte, Zuordnungen, Beschriftungen).
* Mockups enthalten ausschließlich erfundene Daten; Beziehungen sind stimmig.
* Nachbauten sind beschrieben; das Original ist nicht im Repo; keine Passwörter oder Hashes übernommen.
* Mockups der allgemeinen Richtung bleiben auf Kernansichten und legen keine Einzelheiten fest.
* Gilt das Verbot des Sehens echter Daten, hat er nur die unkenntlich gemachte Fassung verwendet.
* Nur Mockups geschrieben.

## Annahmen und offene Punkte

* Annahme: Phase-1-Mockups beschränken sich auf Kernansichten zur Bestätigung der Anforderungen ; das Konzept nennt für Phase 1 nur die allgemeine Richtung, keinen Umfang.
* Annahme: Format der Mockups ist im Browser renderbar (z.B. HTML); die Vorlage legt es fest.
* Annahme: Die Beschreibung eines Nachbaus steht in der Mockup-Datei selbst.
* Annahme: Er verwendet die Gestaltung der gewählten Richtung, sobald sie vorliegt, sonst eine neutrale schematische Darstellung.
* Offen: Wie das Original dem Fachexperten bereitgestellt wird, wenn der Projektleiter es nur in der Sitzung eingefügt hat (KI-Umsetzung 7.2: im Gespräch eingefügte Screenshots liegen dem Modell bereits vor).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
