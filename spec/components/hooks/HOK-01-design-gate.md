---
status: approved
version: 1.0.0
date: 2026-12-14
---

# HOK-01 – Kein Code ohne freigegebenen Entwurf

## Zweck

Verhindert, dass Code in `src/` oder `prototype/` geschrieben wird, solange die zugehörigen Dokumente nicht den Status `approved` tragen (Documentation first, Configuration second, Code third).

## Quellen

* Konzept: Mindestregel 1 und 2; Phase 3 („Auf Basis des freigegebenen Entwurfs“); Phase 4 („erst danach wird der Code geschrieben“); Status und Versionierung der Dokumente.
* KI-Umsetzung: 6 (Zeile „Kein Code ohne freigegebenen Entwurf“, Verbindlichkeit „Hoch innerhalb von Claude Code“); 5 (Status); 9 Nr. 1 und 2; `spec/evolution.md` W-08.

## Auslöser und Voraussetzungen

* **Ereignis:** vor einem Schreibzugriff auf eine Datei (anlegen, ändern, überschreiben, auch mehrere Änderungen in einem Zugriff).
* **Voraussetzung:** Das Projektverzeichnis enthält `apptrellis.yaml` (Suche vom Arbeitsverzeichnis aufwärts). Fehlt sie, ist es kein AppTrellis-Projekt; der Hook greift nicht und erlaubt.
* **Skript:** `tools/hook_design_gate.py`; nutzt `hook_common.py` (TOL-05) und `document_status.py` (TOL-02). Verdrahtung in `hooks/hooks.json`.

## Eingaben

* Ereignis (normiert, siehe TOL-05): Art `write`, Zielpfad.
* Dateisystem: `docs/01-functional/requirements.md`, `docs/02-technical/*.md`, `docs/02-technical/modules/`, `config/modules/`, `config/permissions.yaml`.
* Keine Angaben des Projektleiters.

## Ablauf

**Prüflogik**

1. Zielpfad normalisieren: absolut machen, `..`, Schrägstriche und Groß-/Kleinschreibung (Windows) vereinheitlichen, Verknüpfungen auflösen; relativ zur Projektwurzel ausdrücken.
2. Liegt der Pfad weder unter `src/` noch unter `prototype/`: erlauben.
3. Pflichtdokumente bestimmen (Annahme, siehe unten) über `document_status.py required`:
   * immer: `docs/01-functional/requirements.md`, `docs/02-technical/data-model.md`, `docs/02-technical/component-catalog.md`, `docs/02-technical/design-basis.md`, `docs/02-technical/security.md`;
   * `docs/02-technical/access-model.md`, sobald `access-model.md` oder `config/permissions.yaml` existiert;
   * nur für `src/`: das Modul-Dokument `docs/02-technical/modules/<modul>.md`, wenn der erste Ordner unter `src/` ein Modul ist. Als Modul gilt er, wenn `modules/<ordner>.md` oder `config/modules/<ordner>.*` existiert.
4. Für jedes Pflichtdokument den Status lesen (`document_status.py status`). Es genügt nur `approved`. Fehlende Datei, fehlender Kopf, ungültiger oder anderer Statuswert (`draft`, `submitted`) gelten als nicht freigegeben.
5. Alle freigegeben: erlauben. Sonst blockieren.
6. Zusatzmeldung ohne Blockade: Existieren weder `access-model.md` noch `config/permissions.yaml`, meldet der Hook, dass kein Rechtemodell vorliegt (zulässig nur bei einer einzigen fachlichen Rolle).

## Ergebnisse

**Reaktion**

* **Blockieren** mit Begründung: Zielpfad, je nicht freigegebenes Dokument Pfad und Ist-Status (bzw. „fehlt“), Hinweis „Dokumentation und Konfiguration zuerst anpassen und mit `/apptrellis:approve` freigeben lassen; erst danach Code schreiben“. Die Begründung ist für den Agenten formuliert und ist knapp (höchstens zehn Zeilen; bei mehr Dokumenten „und n weitere“).
* **Melden** (Ziffer 6): Hinweis an den Koordinator, Zugriff erlaubt.

## Regeln und Grenzen

**Ausnahmen**

* Pfade außerhalb von `src/` und `prototype/` (insbesondere `tests/`, `config/`, `docs/`, `migration/`).
* Projekte ohne `apptrellis.yaml`.
* Eine Schnellspur-Korrektur an Code bei korrekter Dokumentation (Konzept, Phase 6) benötigt keine Ausnahme: Die Dokumente bleiben `approved`.
* Keine Ausnahme für Fachexperten oder Befehle; der Hook unterscheidet den Aufrufer nicht.

**Grenzen** (KI-Umsetzung 9)

1. Plugin-Hooks gelten für die Sitzung. Subagents aus Plugins ignorieren eigene Hooks, Berechtigungsmodus und Werkzeug-Anbindungen (Punkt 1); die Regel steht deshalb in `hooks/hooks.json`, nicht im Fachexperten. Läuft die Plattform ohne Hooks (z.B. SSH-Sitzung, KI-Umsetzung 8), entfällt die Absicherung.
2. Der Hook prüft nur Schreibzugriffe der Plattform. Ein Schreiben über Shell-Befehle (Umleitung, Kopieren, Skripte) erfasst er nicht; das fängt kein anderer Hook dieses Plugins ab. Verbindlichkeit: hoch nur innerhalb der Werkzeuge für Dateizugriff (Punkt 2: Zuordnung Code → Dokument ist hier als Annahme festgelegt).
3. Der Status ist ein Kopfeintrag, kein Beleg. Ob der Inhalt nach der Freigabe verändert wurde, prüft der Hook nicht (siehe offene Punkte).
4. Die Sperrregeln auf Befehlstext (HOK-07) betreffen Punkt 3 (PowerShell) und gelten hier nicht; dieser Hook arbeitet auf Dateipfaden und ist von der Shell unabhängig.

## Abnahme

Testbasis: Projekt-Fixture mit `apptrellis.yaml` und Dokumenten in wählbaren Statuswerten; Hook mit normiertem Ereignis aufrufen, Ergebnis prüfen.

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Schreiben `src/app/main.py`, alle Pflichtdokumente `approved`, Modul-Dokument `approved` | erlauben |
| 2 | wie 1, aber `data-model.md` ist `draft` | blockieren; Begründung nennt `data-model.md` und `draft` |
| 3 | wie 1, aber `component-catalog.md` ist `submitted` | blockieren |
| 4 | Pflichtdokument fehlt (`security.md` nicht vorhanden) | blockieren; Begründung nennt „fehlt“ |
| 5 | Dokumentkopf ohne `status`, oder `status: Approved` / `status: approved-ish` | blockieren (ungültiger Wert) |
| 6 | Schreiben `src/persons/list.py`, `modules/persons.md` ist `draft`, alles Übrige `approved` | blockieren; nennt das Modul-Dokument |
| 7 | Schreiben `src/shared/util.py` (`shared` ist kein Modul), Modul-Dokument fehlt, alles Übrige `approved` | erlauben |
| 8 | Schreiben `prototype/index.html`, allgemeine Dokumente `approved`, Modul-Dokument `draft` | erlauben (Modul-Dokument zählt nur für `src/`) |
| 9 | Schreiben `tests/test_a.py`, Dokumente `draft` | erlauben |
| 10 | Pfad mit `..` oder anderer Schreibweise (`SRC\App\x.py`, `./src/../src/x.py`) bei nicht freigegebenem Entwurf | blockieren (Normalisierung) |
| 11 | Pfad `docs/../src/x.py` bzw. Verknüpfung, die nach `src/` zeigt | blockieren |
| 12 | Projektwurzel ohne `apptrellis.yaml` | erlauben |
| 13 | `access-model.md` und `permissions.yaml` fehlen, alle übrigen Pflichtdokumente `approved` | erlauben, mit Meldung zum fehlenden Rechtemodell |
| 14 | `config/permissions.yaml` vorhanden, `access-model.md` `draft` | blockieren |
| 15 | Dokument hat CRLF-Zeilenenden oder BOM, Status `approved` | erlauben |
| 16 | Hook erhält unlesbare Eingabe | blockieren mit Hinweis auf Fehler (sicher scheitern, siehe TOL-05) |

## Annahmen und offene Punkte

* **Annahme (Zuordnung Code → Dokument, KI-Umsetzung 9 Nr. 2):** wie in Ablauf Ziffer 3. Die Liste der Pflichtdokumente ist an die Dateinamen der Repo-Vorlage (KI-Umsetzung 4) gebunden und steht als Konstante im Skript, nicht in der Projektkonfiguration.
* **Annahme:** `prototype/` erfordert die allgemeinen Pflichtdokumente, aber kein Modul-Dokument, weil die Struktur des Prototyps nicht festgelegt ist.
* **Annahme:** Das Rechtemodell wird nur geprüft, wenn es angelegt ist, weil der Hook die Zahl der fachlichen Rollen nicht kennt (Konzept: Rechtemodell gilt bei mehr als einer fachlichen Rolle).
* **Offen:** Soll eine Änderung am Inhalt eines freigegebenen Dokuments ohne Rücksetzen des Status erkannt werden (Konzept: jede Änderung erzeugt eine neue Version in `draft`)? Nicht Teil dieses Hooks; mögliche Erweiterung von HOK-02.
* **Offen:** In Variante H ohne Prototyp (`prototype: H`) ist `prototype/` nicht vorgesehen; der Hook macht keine Sonderbehandlung.
* **Erledigt (A-01):** Autonomiestufen entfallen; der Hook prüft immer.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-01 (Autonomiestufe entfernt) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
