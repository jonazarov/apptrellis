---
status: approved
version: 1.1.0
date: 2026-12-16
---

# HOK-01 – Kein Code ohne freigegebenen Entwurf

## Zweck

Verhindert, dass Code in `src/` oder `prototype/` geschrieben wird, solange die Tore `functional-spec` und `design` nicht freigegeben und unverändert sind (Documentation first, Configuration second, Code third).

## Quellen

* Konzept: Mindestregel 1 und 2; Phase 3 („Auf Basis des freigegebenen Entwurfs“); Phase 4 („erst danach wird der Code geschrieben“); Freigabestand und Versionierung.
* KI-Umsetzung: 6 (Zeile „Kein Code ohne freigegebenen Entwurf“, Verbindlichkeit „Hoch innerhalb von Claude Code“); 5 (Freigabestand, Phasenschritte, Bestehende Projekte); 9 Nr. 1 und 2; `spec/evolution.md` W-08, W-17.

## Auslöser und Voraussetzungen

* **Ereignis:** vor einem Schreibzugriff auf eine Datei (anlegen, ändern, überschreiben, auch mehrere Änderungen in einem Zugriff).
* **Voraussetzung:** Das Projektverzeichnis enthält `apptrellis.yaml` (Suche vom Arbeitsverzeichnis aufwärts). Fehlt sie, ist es kein AppTrellis-Projekt; der Hook greift nicht und erlaubt.
* **Skript:** `tools/hook_design_gate.py`; nutzt die Torprüfung aus `approval.py` (TOL-11), `hook_common.py` (TOL-05) und `document_status.py` (TOL-02). Verdrahtung in `hooks/hooks.json`.

## Eingaben

* Ereignis (normiert, siehe TOL-05): Art `write`, Zielpfad.
* Dateisystem: `docs/00-project/approvals.yaml`, die Dateien der Tore (TOL-11), `docs/02-technical/modules/`, `config/modules/`, `config/permissions.yaml`; ohne Eintrag eines Tors die Köpfe der Pflichtdokumente.
* Keine Angaben des Projektleiters.

## Ablauf

**Prüflogik**

1. Zielpfad normalisieren: absolut machen, `..`, Schrägstriche und Groß-/Kleinschreibung (Windows) vereinheitlichen, Verknüpfungen auflösen; relativ zur Projektwurzel ausdrücken.
2. Liegt der Pfad weder unter `src/` noch unter `prototype/`: erlauben.
3. `docs/00-project/approvals.yaml` lesen. Nicht lesbar: blockieren (sicher scheitern).
4. Torprüfung nach TOL-11 für `functional-spec` und `design`:
   * **Tor mit Eintrag:** Er muss `approved` und unverändert sein (Prüfsummen). Bei Code eines Moduls (`src/<modul>/…`; Modul, wenn `docs/02-technical/modules/<modul>.md` oder `config/modules/<modul>.*` existiert) zählen vom Tor `design` die allgemeinen Dateien und die dieses Moduls; bei `prototype/` und Ordnern, die kein Modul sind, nur die allgemeinen Dateien.
   * **Tor ohne Eintrag (Legacy):** Pflichtdokumente mit Kopfstatus (Annahme, siehe unten), wie bisher über `document_status.py`: für `functional-spec` `docs/01-functional/requirements.md`; für `design` `data-model.md`, `component-catalog.md`, `design-basis.md`, `security.md` unter `docs/02-technical/`, `access-model.md`, sobald es oder `config/permissions.yaml` existiert, und nur für `src/` das Modul-Dokument. Es genügt nur `approved`; fehlende Datei, Kopf ohne `status`, ungültiger oder anderer Wert gelten als nicht freigegeben.
5. Beide Tore frei: erlauben. Sonst blockieren.
6. Zusatzmeldung ohne Blockade: Existieren weder `access-model.md` noch `config/permissions.yaml`, meldet der Hook, dass kein Rechtemodell vorliegt (zulässig nur bei einer einzigen fachlichen Rolle).

## Ergebnisse

**Reaktion**

* **Blockieren** mit Begründung (TOL-11): Zielpfad, je Tor der Stand (zur Freigabe vorgelegt, seit der Freigabe geändert, ohne Freigabestand), je Datei die Abweichung (geändert, neu, fehlt) bzw. der Kopfstatus („fehlt“, „ohne Status“), Hinweis „Dokumentation und Konfiguration zuerst anpassen und mit `/apptrellis:approve` freigeben lassen; erst danach Code schreiben“. Die Begründung ist für den Agenten formuliert und ist knapp (höchstens zehn Zeilen; bei mehr Dateien „und n weitere“).
* **Melden** (Ziffer 6): Hinweis an den Koordinator, Zugriff erlaubt.

## Regeln und Grenzen

**Ausnahmen**

* Pfade außerhalb von `src/` und `prototype/` (insbesondere `tests/`, `config/`, `docs/`, `migration/`).
* Projekte ohne `apptrellis.yaml`.
* Eine Schnellspur-Korrektur an Code bei korrekter Dokumentation (Konzept, Phase 6) benötigt keine Ausnahme: Die Tore bleiben freigegeben und unverändert.
* Änderungen an einem anderen Modul blockieren Code dieses Moduls nicht.
* Keine Ausnahme für Fachexperten oder Befehle; der Hook unterscheidet den Aufrufer nicht.

**Grenzen** (KI-Umsetzung 9)

1. Plugin-Hooks gelten für die Sitzung. Subagents aus Plugins ignorieren eigene Hooks, Berechtigungsmodus und Werkzeug-Anbindungen (Punkt 1); die Regel steht deshalb in `hooks/hooks.json`, nicht im Fachexperten. Läuft die Plattform ohne Hooks (z.B. SSH-Sitzung, KI-Umsetzung 8), entfällt die Absicherung.
2. Der Hook prüft nur Schreibzugriffe der Plattform. Ein Schreiben über Shell-Befehle (Umleitung, Kopieren, Skripte) erfasst er nicht; das fängt kein anderer Hook dieses Plugins ab. Verbindlichkeit: hoch nur innerhalb der Werkzeuge für Dateizugriff (Punkt 2: Zuordnung Code → Dokument ist hier als Annahme festgelegt).
3. Mit Eintrag erkennt der Hook jede inhaltliche Änderung nach der Freigabe (Prüfsumme). Ohne Eintrag ist der Kopfstatus kein Beleg; eine Änderung nach der Freigabe erkennt er dann nicht.
4. Die Sperrregeln auf Befehlstext (HOK-07) betreffen Punkt 3 (PowerShell) und gelten hier nicht; dieser Hook arbeitet auf Dateipfaden und ist von der Shell unabhängig.

## Abnahme

Testbasis: Projekt-Fixture mit `apptrellis.yaml` und Dokumenten in wählbaren Statuswerten bzw. Einträgen in `approvals.yaml`; Hook mit normiertem Ereignis aufrufen, Ergebnis prüfen. Fälle 1 bis 16 ohne `approvals.yaml` (Legacy).

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Schreiben `src/app/main.py`, alle Pflichtdokumente `approved`, Modul-Dokument `approved` | erlauben |
| 2 | wie 1, aber `data-model.md` ist `draft` | blockieren; Begründung nennt `data-model.md` und `draft` |
| 3 | wie 1, aber `component-catalog.md` ist `submitted` | blockieren |
| 4 | Pflichtdokument fehlt (`security.md` nicht vorhanden) | blockieren; Begründung nennt „fehlt“ |
| 5 | Dokumentkopf ohne `status`, oder `status: Approved` / `status: approved-ish` | blockieren („ohne Status“ bzw. ungültiger Wert) |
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
| 17 | Beide Tore `approved` und unverändert; Ziele in zwei Modulen, Nicht-Modul-Ordner, `prototype/` | erlauben |
| 18 | Allgemeine Datei des Tors `design` geändert | blockieren; nennt Tor und „geändert: <Datei>“; höchstens zehn Zeilen |
| 19 | Nur Dateien eines anderen Moduls geändert | erlauben für Code dieses Moduls und `prototype/`; blockieren für das geänderte Modul |
| 20 | Neue Datei unter `config/modules/<modul>.*` bzw. unter `config/components/` | blockieren nur für dieses Modul bzw. für alles |
| 21 | Tor `design` mit Eintrag `submitted` | blockieren; „zur Freigabe vorgelegt“ |
| 22 | `requirements.md` nach Freigabe von `functional-spec` geändert, Ziel `prototype/` | blockieren; nennt Tor `functional-spec` |
| 23 | `approvals.yaml` nicht lesbar | Ziel unter `src/` blockieren („Freigabestand nicht lesbar“); Ziel unter `docs/` erlauben |
| 24 | Tor `design` ohne Eintrag, `functional-spec` mit Eintrag | Kopfstatus der Entwurfsdokumente entscheidet |

## Annahmen und offene Punkte

* **Annahme (Zuordnung Code → Dokument, KI-Umsetzung 9 Nr. 2):** wie in Ablauf Ziffer 4. Umfang der Tore und Pflichtdokumente sind an die Dateinamen der Repo-Vorlage (KI-Umsetzung 4) gebunden und stehen als Konstanten in TOL-11 und TOL-02, nicht in der Projektkonfiguration.
* **Annahme:** `prototype/` erfordert die allgemeinen Pflichtdokumente, aber kein Modul-Dokument, weil die Struktur des Prototyps nicht festgelegt ist.
* **Annahme:** Das Rechtemodell wird nur geprüft, wenn es angelegt ist, weil der Hook die Zahl der fachlichen Rollen nicht kennt (Konzept: Rechtemodell gilt bei mehr als einer fachlichen Rolle).
* **Erledigt (W-17):** Eine Änderung nach der Freigabe wird über die Prüfsummen im Freigabestand erkannt.
* **Offen:** In Variante H ohne Prototyp (`prototype: H`) ist `prototype/` nicht vorgesehen; der Hook macht keine Sonderbehandlung.
* **Erledigt (A-01):** Autonomiestufen entfallen; der Hook prüft immer.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-01 (Autonomiestufe entfernt) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-16 | W-17: Torprüfung über den Freigabestand je Phasenschritt (TOL-11), Modul-Zuschnitt des Tors `design`; Kopfstatus nur noch ohne Eintrag (Fälle 17 bis 24); freigegeben durch den Projektleiter |
