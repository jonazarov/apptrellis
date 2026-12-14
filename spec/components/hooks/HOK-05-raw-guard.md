---
status: approved
version: 1.0.0
date: 2026-12-14
---

# HOK-05 – Keine Dateien aus `raw/` ins Repo

## Zweck

Verhindert, dass Originale mit echten Personendaten aus `raw/` zu Git hinzugefügt oder committet werden.

## Quellen

* Konzept: Mindestregel 7; „Screenshots, Daten und Vorführungen im Gespräch“ (Originale landen in einem Rohdaten-Ordner, der von Git ausgeschlossen ist; ins Repo gelangen nur anonymisierte Fassungen).
* KI-Umsetzung: 6 (Zeile „Keine echten Personendaten im Repo“, Verbindlichkeit „Mittel“); 4 (`.gitignore` schließt `raw/` aus; `raw/` nie im Repo); 7.2; 9 Nr. 1 und 3.

## Auslöser und Voraussetzungen

* **Ereignis:** vor einem Shell-Befehl, der Git-Inhalte vormerkt oder einen Commit ausführt (`git add`, `git commit`, `git stage`, `git update-index`, `git mv` in Richtung `raw/`).
* **Voraussetzung:** Git-Repo; Projektwurzel mit `apptrellis.yaml`. Der Ordnername `raw/` bezieht sich auf die Projektwurzel.
* **Skript:** `tools/hook_raw_guard.py`; nutzt TOL-05.

## Eingaben

* Ereignis (normiert): Befehlstext, Arbeitsverzeichnis.
* Git: `git diff --cached --name-only`; `git check-ignore`; `.gitignore`.

## Ablauf

**Prüflogik**

1. Befehlstext in Segmente zerlegen (TOL-05).
2. Segment `git add`/`stage`/`update-index --add`: Pfadargumente normalisieren und auflösen (Platzhalter, `.` und `-A` einbezogen: nur wörtlich genannte Pfade werden aufgelöst). Liegt ein Argument in oder genau auf `raw/` oder ist `--force`/`-f` mit einem Pfad in `raw/` angegeben: blockieren.
3. Segment `git add -f`/`--force` mit `.`, `-A` oder `--all`: blockieren, wenn `raw/` existiert (die erzwungene Aufnahme würde `raw/` einschließen).
4. Segment `git commit` (auch `-a`): `git diff --cached --name-only` (bei `-a` zusätzlich verfolgte, geänderte Dateien) lesen; liegt ein Pfad unter `raw/`: blockieren.
5. Segment `git mv`/Kopieren, Ziel liegt in `raw/`: erlauben. Quelle in `raw/`, Ziel außerhalb von `raw/` und `docs/…/attachments/`: melden (kein Blockieren).
6. Meldung ohne Blockieren: `raw/` existiert, ist aber laut `git check-ignore raw/` nicht ignoriert („`.gitignore` ergänzen“).

## Ergebnisse

**Reaktion:**

* **Blockieren** mit Begründung: Pfade nennen (höchstens zehn), Hinweis „`raw/` enthält Originale mit echten Personendaten und gehört nie ins Repo; ins Repo gelangen nur anonymisierte Fassungen (`/apptrellis:anonymize`, Ablage unter `docs/01-functional/attachments/`). Ist bereits etwas committet, ist das dem Projektleiter zu melden.“
* **Melden** nach Ziffer 5 und 6.

## Regeln und Grenzen

**Ausnahmen**

* Keine für Dateien in `raw/`. Auch der Projektleiter-Auftrag ändert das nicht; will er es dennoch, tut er es selbst außerhalb der Sitzung.
* Dateien unter `docs/01-functional/attachments/` und `mockups/` unterliegen dem Hook nicht.

**Grenzen** (KI-Umsetzung 9)

1. Plugin-Hooks gelten für die Sitzung; Subagents ignorieren eigene Hooks (Punkt 1). Verdrahtung in `hooks/hooks.json`.
2. Der Hook erkennt nur Git-Befehle im Befehlstext (Punkt 3: PowerShell nicht bestätigt) und prüft beim Commit den Index. Ein Hinzufügen über andere Werkzeuge (Git-Oberfläche, Editor) oder ein Kopieren von Rohdaten in einen anderen Ordner des Repos erkennt er nicht.
3. Er erkennt keine echten Personendaten im Inhalt; er schützt nur den Ordner. Dass Dateien in `docs/`, `tests/` oder `prototype/` nur synthetische Daten enthalten, ist Prozess.
4. Verbindlichkeit: mittel (KI-Umsetzung 6). Der Schutz besteht aus `.gitignore`, diesem Hook und der Arbeitsweise.

## Abnahme

Testbasis: temporäres Git-Repo mit `apptrellis.yaml`, `raw/kunden.csv`, `.gitignore` (mit und ohne `raw/`).

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | `git add raw/kunden.csv` | blockieren (auch ohne Ignorierung) |
| 2 | `git add -f raw/kunden.csv` | blockieren |
| 3 | `git add raw/` | blockieren |
| 4 | `git add "raw\\kunden.csv"` (Windows-Schreibweise, Anführungszeichen) | blockieren |
| 5 | `git add ./docs/../raw/kunden.csv` | blockieren |
| 6 | `git add -A` bei ignorierter `raw/` | erlauben |
| 7 | `git add -f .` mit vorhandenem `raw/` | blockieren |
| 8 | Index enthält `raw/kunden.csv` (z.B. zuvor außerhalb gestaget), Befehl `git commit -m x` | blockieren |
| 9 | `git add docs/01-functional/attachments/kunden-anon.csv` | erlauben |
| 10 | `git add src/raw/x.py` (anderer Ordner namens `raw`, nicht Projektwurzel) | erlauben |
| 11 | `raw/` nicht in `.gitignore`, Befehl `git status` | erlauben, mit Meldung zur fehlenden Ignorierung |
| 12 | `git commit -am "x"` mit verfolgter, geänderter Datei unter `raw/` | blockieren |
| 13 | `cp raw/kunden.csv docs/kunden.csv` | erlauben, mit Meldung |
| 14 | PowerShell: `git add raw\kunden.csv` | blockieren |
| 15 | Befehl ohne Git (`ls raw/`) | erlauben |

## Annahmen und offene Punkte

* **Annahme:** Das Kopieren von Rohdaten aus `raw/` an eine andere Stelle wird nur gemeldet, nicht blockiert, weil Kopieren auch erlaubt ist, um anonymisierte Fassungen zu erzeugen (Zuordnungstabelle bleibt in `raw/`, Ergebnis wird in `attachments/` abgelegt).
* **Offen:** Der Ordner heißt in der Repo-Vorlage `raw/` und ist nicht konfigurierbar; ob ein Projekt einen anderen Namen wählen darf, ist nicht festgelegt.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
