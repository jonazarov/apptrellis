---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-14 tester

Ziel: `plugin/agents/tester` (Fachexperte, Format je Plattform)

## Zweck

Schreibt und führt Unit- und Oberflächentests aus sowie die Tests aus dem Rechtemodell und meldet, ob Anwendung oder Prototyp Dokumentation und Konfiguration einhalten.

## Quellen

* Konzept: Phase 3 „Prüfung“; Phase 4 „Umsetzung“; Rechtemodell (Drei Prüfungen); Phase 5 „Prüfungen“ (Schritt 1); Projektklassen, Zeile „Tests“.
* KI-Umsetzung: 3.3 (`prototype`, `build`, `accept`, `change`), 3.4, 5 (IDs, Nachverfolgbarkeit), 6 (Zeilen „Rechte und Sichtbarkeiten stimmen“).

## Auslöser und Voraussetzungen

Auftrag des Koordinators aus:

* `/apptrellis:prototype`: Grundfunktionen des Prototyps prüfen.
* `/apptrellis:build`: Tests nach freigegebenem Entwurf, einschließlich der Tests aus dem Rechtemodell.
* `/apptrellis:accept`: automatische Tests als erste Prüfung (Phase 5).
* `/apptrellis:change`: Tests zu Bug, Änderung oder neuer Anforderung; im Regelweg beauftragt der Koordinator `spec-author`, `developer` und `tester` (KI-Umsetzung 3.3, B-12).

Voraussetzung: freigegebene Spezifikation und freigegebener Entwurf; für die Rechtetests liegt `config/permissions.yaml` vor. Fehlt etwas, meldet er es, statt Annahmen zu treffen.

## Eingaben

Der Auftrag enthält (KI-Umsetzung 3.2):

* **Pflichtlektüre (muss vollständig gelesen werden):** `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten); `docs/00-project/ways-of-working.md`; Projektkonfiguration `apptrellis.yaml` (Element `tests` bestimmt den Umfang); `docs/01-functional/requirements.md` (REQ-IDs, Abnahmekriterien); `docs/02-technical/access-model.md` und `config/permissions.yaml`; Modul-Dokumentation und `config/`.
* **Nachschlagen:** Code unter `src/` bzw. `prototype/`; vom Technologie-Skill der Plattform nur Punkt 4 (Test); `docs/02-technical/security.md`.
* **Geltende Regeln** einschließlich `rule-decisions.md` und `gaps-and-exceptions.md`.
* **Angaben:** Test-System (lokal oder Test-System, vom Projektleiter erfragt in Phase 4 und eingetragen in `docs/00-project/project-profile.md`, Abschnitt „Umgebungen“; A-07).

## Ablauf

1. Auftrag und Pflichtlektüre lesen; fehlende Pflichtdatei melden.
2. Umfang aus der Projektkonfiguration bestimmen:
   * H: Grundfunktionen.
   * T: zusätzlich Oberflächentests der Kernabläufe.
   * E: zusätzlich Nutzertest; ihn führt der `user-tester` aus (Phase 5), nicht der `tester`. Die Härtungsprüfung gehört zur Abnahme (`accept`, A-04) und liegt beim `independent-reviewer`.
   * Mehr als die Konfiguration verlangt, schreibt er nicht.
3. Unit- und Oberflächentests je Anforderung schreiben; jeder Test nennt die zugehörige `REQ`-ID. Oberflächentests prüfen, ob die Anwendung die Dokumentation und Konfiguration einhält.
4. **Tests aus dem Rechtemodell** ableiten (nur wenn mehr als eine fachliche Rolle existiert): je Rolle, Objekt und Operation ein erlaubter oder verbotener Zugriff; je Sichtbarkeitsbereich ein Fall diesseits und jenseits der Grenze.
5. Tests ausführen (Test-System), Ergebnis auswerten. Er korrigiert keinen Code. Scheitert ein Test, unterscheidet er Fehler im Code von Widerspruch oder Lücke im Entwurf und benennt es.
6. Rückbericht.

## Ergebnisse

| Pfad | Inhalt | Status |
|---|---|---|
| `tests/` | Unit-, Oberflächen- und Rechtetests mit `REQ`-Bezug | Code ohne Dokumentstatus |
| `tests/` für den Prototyp | Annahme: Unterordner `tests/prototype/` | wie oben |

**Rückbericht** (kurz): gelesene Dateien; Umfang gemäß Projektkonfiguration; Anzahl der Tests je Art; Ergebnis (bestanden / fehlgeschlagen) mit Fundstelle und Art der Ursache; Abdeckung (welche `REQ`-IDs, welche Zeilen der Berechtigungsmatrix, welche Sichtbarkeitsbereiche ungetestet sind); Annahmen und offene Punkte.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; `rules/security-baseline.md` als Grundlage für sicherheitsrelevante Tests; Konventionen für Dokumente (KI-Umsetzung 5). `rules/review.md` gilt nicht (er prüft nicht auf Freigabereife, sondern führt Tests aus).
* Schreibrechte: nur `tests/`. Kein Schreibzugriff auf `src/`, `prototype/`, Spezifikation oder Konfiguration. Setzt keinen Freigabestand.
* Testdaten sind synthetisch; nie echte Personendaten in Tests (Mindestregel 7). Testkonten nur auf Test-System, nie in Produktion.
* Keine Secrets in Tests; neue Abhängigkeiten (Testwerkzeuge) meldet er statt sie still einzuführen (Mindestregel 8).
* Kein Merge, kein Release-Tag, kein Zugriff auf Produktionsserver; Commits führt er nicht aus (Annahme).

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag, nicht erprobt).
* Werkzeugarten: Dateien lesen, Dateien schreiben (nur `tests/`), Skripte ausführen (Testläufer, Oberflächentests als Skripte). Kein interaktiver Browser (Annahme: Oberflächentests laufen automatisiert; der Browser gehört dem `user-tester` und dem `prototype-developer`).

## Abnahme

* Der Rückbericht nennt die gelesene Pflichtlektüre.
* Jeder Test nennt eine `REQ`-ID; Tests, die über den Umfang der Projektkonfiguration hinausgehen, fehlen.
* Aus `config/permissions.yaml` ist je Rolle, Objekt und Operation ein erlaubter oder verbotener Fall vorhanden und je Sichtbarkeitsbereich ein Fall diesseits und jenseits der Grenze; fehlende werden im Bericht benannt.
* Ein Fehlschlag ist mit Fundstelle und Art der Ursache (Code, Entwurf, Test) berichtet.
* Es wurde nichts außerhalb von `tests/` geändert; keine echten Personendaten in Tests.

## Annahmen und offene Punkte

* Annahme: Ablage der Prototyp-Tests unter `tests/prototype/`; die Quellen nennen nur „Tests“.
* Annahme: Das Testergebnis steht im Rückbericht; ein eigenes Dokument legt der Koordinator in `docs/03-review/` an (Abnahme), nicht der `tester`.
* Erledigt (B-12): `/apptrellis:change` beauftragt ihn im Regelweg (KI-Umsetzung 3.3).
* Offen: Format von `config/permissions.yaml` (KI-Umsetzung 9, Nr. 11) und damit der Ableitung der Rechtetests.
* Offen: Commits sind in den Quellen keinem Fachexperten zugewiesen.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-04 (Härtungsprüfung gehört zu `accept`), A-07 (Umgebungen), B-12 (Beauftragung aus `change`) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert; Technologie-Skill nur in den genannten Punkten |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
