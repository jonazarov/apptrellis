---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-20 drift-checker

Ziel: `plugin/agents/drift-checker` (Fachexperte, Format je Plattform)

## Zweck

Stellt fest, ob die Anwendung noch dem dokumentierten Stand entspricht, ob Module am Baustein-Katalog vorbei gebaut wurden und ob Datenzugriffe an der Zugriffsschicht des Rechtemodells vorbei laufen. Abweichungen werden als Bericht gemeldet.

## Quellen

* Konzept: Unabhängige Prüfung („Abgleich Dokumentation ↔ Code“, Maßstab der Prüfung); Phase 2 (Baustein-Katalog, Rechtemodell, je „Nach der Umsetzung“); Phase 5 (Go-live-Punkte); Phase 6 (Schnellspur).
* KI-Umsetzung: 3.2 (Prüfaufträge), 3.3 (`/apptrellis:accept`), 3.4, 3.5 (Punkte 5 und 6), 5 (Prüfbericht), 6 (Zeilen „Kein Datenzugriff an der Zugriffsschicht vorbei“, „Module konfigurieren nur“).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:accept` (Abgleich Dokumentation ↔ Code vor jedem Release) und auf Wunsch des Projektleiters zusätzlich, z.B. während Phase 4.
* Bei späteren Releases im Umfang, der der Änderung angemessen ist (Annahme: Schnellspur beschränkt auf betroffene Module).
* Voraussetzung: freigegebene Dokumentation und Konfiguration; der Technologie-Skill der Plattform liegt vor (Punkte 5 und 6 nennen, woran Einzelstücke und Zugriffe an der Zugriffsschicht vorbei zu erkennen sind). Fehlt er, meldet er das; der Koordinator schlägt `/apptrellis:tech-add` vor.

## Eingaben

Er startet mit leerem Kontext (Annahme: wie jeder Prüfer; Prüfaufträge sind neutral, z.B. „Stelle fest, ob die Anwendung dem dokumentierten Stand entspricht“). Der Auftrag enthält (KI-Umsetzung 3.2):

* **Pflichtlektüre (muss vollständig gelesen werden):** `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten); `rules/review.md`; `docs/00-project/ways-of-working.md`; Projektkonfiguration `apptrellis.yaml`; die Prüfliste Abgleich; vom Technologie-Skill nur die Punkte 5 und 6; `docs/02-technical/data-model.md`, `component-catalog.md`, `access-model.md`, `config/permissions.yaml`, `security.md`; Modul-Dokumentation und `config/` (Baustein-Definitionen, Module); `docs/01-functional/requirements.md` (REQ-IDs).
* **Gegenstand:** `src/` (Code) und, soweit Teil des Auftrags, `tests/`.
* **Geltende Regeln** einschließlich `rule-decisions.md` und `gaps-and-exceptions.md` (befristete Ausnahmen gelten als Abweichung mit Vermerk, nicht als Befund).

## Ablauf

1. Auftrag und Pflichtlektüre lesen; fehlende Pflichtdatei melden.
2. **Dokumentation ↔ Code:** stimmt der Code mit dem dokumentierten Stand überein (Datenmodell, Module, Anforderungen mit `REQ`-ID)? Weicht er ab, ohne dass die Dokumentation angepasst wurde, ist das ein Befund.
3. **Module am Baustein-Katalog vorbei:** gibt es Oberflächen-Code in Modulen oder Einzelstücke neben den Bausteinen? Die Erkennungsmerkmale liefert der Technologie-Skill (Punkt 5); `tools/check_config.py` darf lesend laufen.
4. **Datenzugriffe an der Zugriffsschicht vorbei:** greift ein Modul, eine Liste, Suche, Export, Statistik oder Schnittstelle ohne die zentrale Zugriffsschicht auf Daten zu? Erkennungsmerkmale: Technologie-Skill (Punkt 6).
5. Befunde nach dem Maßstab bilden (Fundstelle, verletzte Anforderung oder Regel, konkrete Folge; Schwere, Wirkung für den Nutzer); Hinweise höchstens fünf.
6. Prüfbericht schreiben; Rückbericht. Abweichungen werden dem Projektleiter vom Koordinator gemeldet.

## Ergebnisse

| Pfad | Inhalt | Status |
|---|---|---|
| `docs/03-review/` (`<JJJJ-MM-TT>-drift.md` nach RUL-04) | Prüfbericht nach KI-Umsetzung 5: Gesamtergebnis; je Punkt der Prüfliste Abgleich (AB-1 bis AB-7, GE-1 bis GE-3; Kern: Dokumentation ↔ Code, Baustein-Katalog, Zugriffsschicht) „geprüft, ohne Befund“ oder Befund mit Schwere, Fundstelle, verletzter Anforderung oder Regel, Folge, Wirkung für den Nutzer, Optionen | Kopf mit Version, Datum; kein Freigabestand |

„Empfehlung des Koordinators“ und „Entscheidung“ trägt der Koordinator ein.

**Rückbericht** (kurz): gelesene Dateien; Gesamtergebnis; Anzahl der Befunde je Prüfpunkt; Pfad des Berichts.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; `rules/review.md`; Konventionen für Dokumente und Prüfbericht (KI-Umsetzung 5).
* Schreibrechte: nur der Prüfbericht. Er ändert weder Code noch Dokumentation noch Konfiguration und setzt keinen Freigabestand. Er beschränkt sich auf die Punkte der Prüfliste Abgleich (TPL-08, Kürzel AB); Stilfragen und alternative Lösungen gehören nicht in den Bericht.
* „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis; der Koordinator fragt nicht nach.
* Kein Merge, kein Release-Tag, kein Zugriff auf einen Produktionsserver; keine echten Personendaten.

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag, nicht erprobt).
* Werkzeugarten: Dateien lesen, Dateien schreiben (nur Prüfbericht), Skripte ausführen (lesende Prüfungen wie `check_config.py`, Suche im Code). Kein Browser.

## Abnahme

* Der Rückbericht nennt die gelesene Pflichtlektüre.
* Der Bericht beginnt mit dem Gesamtergebnis und führt je Prüfpunkt „geprüft, ohne Befund“ oder den Befund auf.
* Jeder Befund hat Fundstelle, verletzte Anforderung oder Regel und konkrete Folge; höchstens fünf Hinweise.
* Alle Punkte der Prüfliste Abgleich sind belegt, auch wenn nichts gefunden wurde.
* Es wurde nichts außer dem Bericht geschrieben.

## Annahmen und offene Punkte

* Annahme: leerer Kontext wie bei jedem Prüfer; die Quellen nennen ihn ausdrücklich nur für die unabhängige Prüfung.
* Annahme: Umfang bei Schnellspur auf betroffene Module begrenzt; Berichtsname und Prüfliste „Abgleich“: siehe TPL-08 (KI-Umsetzung 9, Nr. 12 erledigt); der Berichtsname ist nicht festgelegt.
* Offen: Die Erkennungsmerkmale hängen vom Technologie-Skill ab; für die erste Version der Skills ist der Inhalt der Punkte 5 und 6 noch zu schreiben.
* Offen: Abgrenzung zum `independent-reviewer` bei Code: Der `drift-checker` prüft nur die drei Prüfpunkte, nicht die allgemeine Freigabereife.
* Offen: Modellzuordnung nicht erprobt (KI-Umsetzung 9, Nr. 7).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | KI-Umsetzung 9 Nr. 12 erledigt (Prüfliste in TPL-08) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Benennung der Prüfberichte |
| 1.0.2 | 2026-12-14 | 3g: U-2: alle sieben Punkte der Prüfliste Abgleich, drei davon als Kern |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert; Technologie-Skill nur in den genannten Punkten |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
