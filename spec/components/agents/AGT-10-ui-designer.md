---
status: approved
version: 1.3.0
date: 2026-12-16
---

# AGT-10 ui-designer

Ziel: `plugin/agents/ui-designer` (Fachexperte, Format je Plattform).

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

Der Fachexperte baut in Phase 2 zuerst Mockups der grundlegenden Bausteine und Komponenten, danach Mockups aller Oberflächen je fachlichem Lebenszyklus, ausschließlich aus freigegebenen Bausteinen und gemäß der Konfiguration der Module.

## Quellen

* Konzept: Phase 2 (Ablauf Schritte 3 und 5, Inhalt der technischen Spezifikation, Baustein-Katalog, Rechtemodell), Projektklassen (Zeile „Mockups im Entwurf“).
* KI-Umsetzung: 3.2, 3.3 (`design`), 3.4 (Zeile `ui-designer`, letzter Absatz), 4 (`mockups/`), 5 (Mockups im Entwurf, Baustein-Katalog).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:design` in zwei Stufen: (a) Mockups der grundlegenden Bausteine und Komponenten (mehrere zusammenhängende Bausteine), zur Freigabe vorgelegt; (b) Mockups aller Oberflächen, nachdem Bausteine, Modul-Konfiguration und Rechtemodell vorliegen. Iterationen setzt der Koordinator mit kleinen Rückaufträgen am selben Fachexperten fort.
* Voraussetzung für (a): Technologie-Entscheidung, `design-basis.md`, `component-catalog.md` (mindestens Entwurf). Voraussetzung für (b): freigegebene Bausteine, `config/components/` und `config/modules/` laut Auftrag, `config/permissions.yaml`. Fehlt eine Pflichtdatei oder ein Baustein, meldet er das; der Koordinator gibt den Auftrag zurück.
* Bausteine hängen von der Plattform ab; der Koordinator übergibt den Technologie-Skill (Bausteine).

## Eingaben

Pflichtlektüre („muss vollständig gelesen werden“):

* `docs/02-technical/design-basis.md`, `docs/02-technical/component-catalog.md` (freigegebene Bausteine und Regeln mit Geltungsbereich)
* `docs/01-functional/features-roles-lifecycles.md` (fachliche Lebenszyklen, nach denen geordnet wird) und `docs/01-functional/requirements.md` (Anforderungen, `REQ`-IDs)
* `docs/02-technical/data-model.md`, `docs/02-technical/access-model.md`, `config/permissions.yaml` (für Zustand „fehlendes Recht“ und sichtbare Schaltflächen)
* Modul-Dokumentation `docs/02-technical/modules/` und Konfiguration `config/modules/`, `config/components/` (Spalten, Felder, Filter je Ansicht und Dialog; Gegenstand laut Auftrag)
* Technologie-Skill der gewählten Plattform (nur Punkt 5, Bausteine)
* `docs/00-project/ways-of-working.md`, `docs/00-project/rule-decisions.md`, `docs/00-project/gaps-and-exceptions.md`
* `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten)
* Projektkonfiguration `apptrellis.yaml` (Prozesselement „Mockups im Entwurf“, Wert `reduced`)

Nachschlagen: `docs/01-functional/mockups/` (Phase 1), `docs/01-functional/design-notes.md` und Entscheidungen zu den Vormerkungen, `docs/02-technical/security.md`.

## Ablauf

1. Pflichtlektüre lesen; Umfang laut Projektkonfiguration bestimmen: H und T alle Oberflächen; E alle Oberflächen einschließlich der Zustände (leer, Fehler, fehlendes Recht); `reduced`: nur Kernansichten und Baustein-Mockups (immer eine Abweichung mit `DEC`-ID).
2. **Stufe (a), Bausteine und Komponenten:** je Baustein bzw. Komponente ein Mockup (z.B. Bearbeitungsformular, Tabelle, Modal, Filter, Meldung), mit seinen Varianten, gemäß Design-Grundlage und den Regeln des Katalogs (Geltungsbereich beachten, engere Ebene geht vor). Bei E mit den Zuständen.
3. **Stufe (b), Oberflächen:** für sämtliche Oberflächen, die in den fachlichen Lebenszyklen auftreten, ein Mockup, geordnet nach Lebenszyklus. Jede Oberfläche setzt sich ausschließlich aus freigegebenen Bausteinen zusammen und entspricht der Konfiguration des Moduls (Spalten, Felder, Filter, Aktionen). Jede Oberfläche nennt den fachlichen Lebenszyklus und die `REQ`-IDs, denen sie dient; sichtbare Schaltflächen und Felder folgen dem Rechtemodell.
4. Fehlt ein Baustein oder eine Einstellung im Katalog, baut er kein Einzelstück, sondern meldet das im Rückbericht; der Koordinator erweitert den Baustein oder legt eine Ausnahme zur Entscheidung vor.
5. Jedes Mockup im Browser rendern und anhand eines Screenshots gegen den Auftrag prüfen: Inhalte, Zuordnungen (Daten, Rollen, Objekte), Beschriftungen, Übereinstimmung mit Konfiguration und Baustein-Regeln.
6. Iteration auf Rückauftrag mit demselben Kontext.
7. Rückbericht mit Angabe, was geprüft wurde.

## Ergebnisse

| Datei | Phasenschritt | Inhalt |
|---|---|---|
| Mockup je Baustein bzw. Komponente in `docs/02-technical/mockups/components/` | `component-mockups` | Mockup, Varianten, Bezug zum Baustein-Katalog |
| Mockup je Oberfläche in `docs/02-technical/mockups/surfaces/`, geordnet nach fachlichem Lebenszyklus | `surface-mockups` | Mockup, fachlicher Lebenszyklus, `REQ`-IDs, Modul und Ansicht bzw. Dialog der Konfiguration |
| `docs/02-technical/mockups/index.html` | `surface-mockups` | Übersicht aller Oberflächen, geordnet nach fachlichem Lebenszyklus, mit Verweis auf jede Datei und einer Zeile, was sie zeigt; wird bei jeder Änderung am Bestand nachgeführt (W-18) |

Je Mockup eine Datei, ohne Status und Version im Kopf (Konvention KI-Umsetzung 5). Rückbericht an den Koordinator: Zusammenfassung, gelesene Dateien, Pfade, Abdeckung (welche Oberflächen aus welchen Lebenszyklen), Befunde zum Katalog (fehlende Bausteine), was im Browser geprüft wurde, Annahmen.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; Konventionen KI-Umsetzung 5 (Mockups im Entwurf, Baustein-Katalog). `rules/review.md` gilt nicht.
* Schreibrechte: nur Mockups des Entwurfs (`docs/02-technical/mockups/`). Nicht: Baustein-Katalog, Konfiguration, Rechtemodell, Modul-Dokumentation. Setzt keinen Freigabestand.
* Ausschließlich freigegebene Bausteine und die Konfiguration; keine Einzelstücke, keine Sonderlösung für ein Modul ohne dokumentierte Ausnahme (`EXC`/`DEC`).
* Er ändert Bausteine nicht; Erweiterungen veranlasst der Koordinator.
* Mit erfundenen Daten; keine echten Personendaten.
* Er legt keine Rechte fest; die Mockups zeigen, was das Rechtemodell vorgibt.

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag; Zuordnung in der Plattformdatei änderbar).
* Werkzeuge: Dateien lesen und schreiben, Browser zum Rendern mit Screenshot und Bildbetrachtung (KI-Umsetzung 3.4, letzter Absatz), Dateisuche. Kein Befehlsaufruf vorgesehen; `check_config.py` führt der Koordinator aus.

## Abnahme

* Rückbericht bestätigt die Pflichtlektüre und nennt, was im Browser anhand eines Screenshots geprüft wurde (Inhalte, Zuordnungen, Beschriftungen).
* Je Baustein bzw. Komponente und je Oberfläche eine Datei; Oberflächen nennen den fachlichen Lebenszyklus und `REQ`-IDs.
* `index.html` verweist auf jede Oberfläche, geordnet nach fachlichem Lebenszyklus; keine Datei fehlt, kein Verweis läuft ins Leere.
* Jede in den fachlichen Lebenszyklen auftretende Oberfläche hat ein Mockup (bei `reduced`: Kernansichten und Baustein-Mockups); bei E auch die Zustände leer, Fehler, fehlendes Recht.
* Jedes Element eines Oberflächen-Mockups ist ein freigegebener Baustein und entspricht der Konfiguration; Abweichungen stehen als Befund im Rückbericht.
* Nur Mockups des Entwurfs geschrieben; kein Freigabestand gesetzt.

## Annahmen und offene Punkte

* Annahme: Format der Mockups ist im Browser renderbar (z.B. HTML); die Vorlage legt es fest. Bausteine werden je Plattform auf unterschiedliche Weise umgesetzt; Mockups sind plattformneutral.
* Annahme: Dateien werden nach fachlichem Lebenszyklus geordnet benannt oder in Unterordnern abgelegt; das Schema legt die Vorlage fest.
* Annahme: Screenshots der Browser-Prüfung werden nicht im Repo abgelegt.
* Offen: Wie Mockups und Modul-Konfiguration synchron gehalten werden, wenn die Konfiguration geändert wird.
* Erledigt (B-02, W-17): Baustein-Mockups werden vorab als eigener Phasenschritt `component-mockups` vorgelegt, Oberflächen-Mockups als `surface-mockups` (getrennte Ordner `components/` und `surfaces/`), unabhängig vom Baustein-Katalog.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-02 (Teilfreigaben über `approve`) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert; Technologie-Skill nur in den genannten Punkten |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.3.0 | 2026-12-16 | W-18: Übersichtsseite `index.html` der Oberflächen; W-17: Mockups ohne Status und Version im Kopf; W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; Mockups des Entwurfs getrennt nach `mockups/components/` und `mockups/surfaces/`; nichts direkt im Ordner außer `index.html`; freigegeben durch den Projektleiter |
