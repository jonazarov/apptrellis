---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-08 design-advisor

Ziel: `plugin/agents/design-advisor` (Fachexperte, Format je Plattform).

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

Der Fachexperte legt Gestaltungsrichtungen als Mockups vor, wenn kein Regelwerk ein Design vorgibt, und schreibt nach der Wahl des Projektleiters die Design-Grundlage (Farben, Schrift, Abstände), aus der der Baustein-Katalog schöpft.

## Quellen

* Konzept: Grundsätze „Regelwerk einer Organisation“ (Design), Projektklassen (Zeile „Gestaltungsvorschläge des Design-Beraters“), Phase 1 (Fähigkeit „Gestaltung“), Phase 2 (Baustein-Katalog, Design-Grundlage).
* KI-Umsetzung: 3.2 (Fortsetzen statt Neustart), 3.4 (Zeile `design-advisor`, letzter Absatz zu Browser und Screenshot), 4 (`design-basis.md`, `mockups/`), 5.

## Auslöser und Voraussetzungen

* Auftrag des Koordinators in Phase 1 (`/apptrellis:idea`), wenn die Projektkonfiguration Gestaltungsvorschläge vorsieht und das Regelwerk-Profil kein Design vorgibt. Gibt das Regelwerk ein Design vor, wird er nicht beauftragt; die Design-Grundlage stammt dann aus dem Regelwerk.
* Der Koordinator setzt denselben Fachexperten für Iterationen mit kleinen Rückaufträgen fort (Varianten vergleichen, Richtung verfeinern); sein Kontext bleibt erhalten.
* Voraussetzung: Zweck, Zielgruppe und Kern-Features sind bekannt (`features-roles-lifecycles.md`, `project-profile.md`). Fehlt eine Pflichtdatei, meldet er das im Rückbericht.
* Die Design-Grundlage schreibt er nach der Wahl des Projektleiters, die der Koordinator im Auftrag nennt.

## Eingaben

Pflichtlektüre („muss vollständig gelesen werden“):

* `docs/00-project/project-profile.md` (Zweck, Zielgruppe)
* `docs/01-functional/features-roles-lifecycles.md`
* `docs/00-project/rulebook-profile.md` (nur mit Regelwerk; Vorgaben zu Design)
* `docs/00-project/ways-of-working.md`, `docs/00-project/rule-decisions.md`, `docs/00-project/gaps-and-exceptions.md`
* `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten)
* Projektkonfiguration `apptrellis.yaml` (Anzahl der Richtungen)
* Bei Fortsetzung: Wahl bzw. Änderungswünsche des Projektleiters laut Rückauftrag

Nachschlagen: `docs/01-functional/mockups/` (bestehende Mockups der allgemeinen Richtung), `docs/01-functional/attachments/` (anonymisierte Screenshots eines Vorgängers), `docs/01-functional/requirements.md` (nicht-funktionale Anforderungen, z.B. Barrierefreiheit), `docs/01-functional/design-notes.md` (Vormerkungen zur Gestaltung).

## Ablauf

1. Pflichtlektüre lesen; prüfen, dass das Regelwerk kein Design vorgibt (sonst Auftrag zurückgeben).
2. Gestaltungsrichtungen entwerfen, Anzahl nach Projektkonfiguration: H eine Richtung; T und E zwei bis drei Richtungen. Jede Richtung wirkt zum Zweck und zur Zielgruppe der Anwendung passend und unterscheidet sich erkennbar von den anderen.
3. Jede Richtung als Mockup mit repräsentativen Ansichten darstellen (z.B. Übersicht, Liste, Formular, Dialog), mit erfundenen Daten.
4. Das Mockup im Browser rendern und anhand eines Screenshots gegen den Auftrag prüfen: Inhalte, Zuordnungen (z.B. Beschriftungen und Zuordnungen von Daten zu Rollen und Objekten), Lesbarkeit, Beschriftungen. Fehler beheben, bevor er berichtet.
5. Vorlage der Richtungen mit Kurzbeschreibung zur Wahl durch den Projektleiter (über den Koordinator).
6. Iteration auf Rückauftrag (verfeinern, Varianten vergleichen) mit demselben Kontext.
7. Nach der Wahl: Design-Grundlage schreiben (Farben, Schrift, Abstände und weitere, für alle Bausteine geltende Festlegungen der obersten Ebene), so, dass der Baustein-Katalog darauf verweisen kann.
8. Rückbericht mit Angabe, was im Browser geprüft wurde.

## Ergebnisse

| Datei | Phasenschritt | Inhalt |
|---|---|---|
| Mockups der Gestaltungsrichtungen (Ort laut Auftrag; Annahme: `docs/01-functional/mockups/`, je Richtung eine Datei) | `functional-mockups` | Richtung(en) mit Ansichten, Kurzbeschreibung |
| `docs/02-technical/design-basis.md` | `design-foundation` | Design-Grundlage der gewählten Richtung: Farben, Schrift, Abstände; Änderungsprotokoll |

Rückbericht an den Koordinator: Zusammenfassung (Richtungen mit je einem Satz), gelesene Dateien, Pfade, Angabe der Browser-Prüfung (was geprüft, was korrigiert), Annahmen.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; Konventionen KI-Umsetzung 5 (Freigabestand, Aufbau). `rules/review.md` gilt nicht.
* Schreibrechte: Mockups und Design-Grundlage (KI-Umsetzung 3.4). Nicht: Baustein-Katalog, Spezifikationen. Setzt keinen Freigabestand.
* Die Mockups vermitteln Richtung und Stil; sie legen keine Einzelheiten der Oberfläche fest (Anordnung, Schaltflächen sind Sache der Phase 2). Wünsche zum WIE nennt er im Rückbericht für `design-notes.md`.
* Mit erfundenen Daten; keine echten Personendaten; Screenshots eines Altsystems nicht ins Repo.
* Gibt ein Regelwerk das Design vor, entwirft er keines.
* Keine eigenen Bausteine festlegen; der Baustein-Katalog entsteht in Phase 2.

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag; Zuordnung in der Plattformdatei änderbar).
* Werkzeuge: Dateien lesen und schreiben, Browser zum Rendern des Mockups mit Screenshot und Bildbetrachtung (laut KI-Umsetzung 3.4, letzter Absatz), Dateisuche. Keine Websuche vorgesehen.

## Abnahme

* Rückbericht bestätigt die Pflichtlektüre und nennt, was im Browser anhand eines Screenshots geprüft wurde (Inhalte, Zuordnungen, Beschriftungen).
* Anzahl der Richtungen entspricht der Projektkonfiguration; Richtungen unterscheiden sich erkennbar.
* Er wurde nur beauftragt und hat nur gearbeitet, wenn kein Regelwerk ein Design vorgibt.
* `design-basis.md` entsteht erst nach der Wahl und nennt die gewählte Richtung; sie enthält die für alle Bausteine geltenden Festlegungen.
* Nur Mockups und `design-basis.md` geschrieben; keine echten Daten.

## Annahmen und offene Punkte

* Annahme: Mockups der Richtungen liegen in `docs/01-functional/mockups/` (Phase 1); die Design-Grundlage liegt in `docs/02-technical/design-basis.md`. Das Schreibrecht „Design-Grundlage (Entwurf)“ in KI-Umsetzung 3.4 bezeichnet den Entwurf der Phase 2 (nicht einen Dokumentstatus).
* Annahme: Format der Mockups ist im Browser renderbar (z.B. HTML); das Format legt die Vorlage fest.
* Annahme: Screenshots der Browser-Prüfung werden nicht im Repo abgelegt.
* Annahme: Barrierefreiheit (Kontrast, Lesbarkeit) wird mitgeprüft, soweit die fachliche Spezifikation sie verlangt.
* Offen: Ob die Design-Grundlage bei Vorgabe durch das Regelwerk von jemand anderem geschrieben wird (Konzept: das Regelwerk gibt das Design vor; wer `design-basis.md` dann schreibt, ist nicht festgelegt).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
