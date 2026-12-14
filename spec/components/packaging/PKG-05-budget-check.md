---
status: approved
version: 1.0.0
date: 2026-12-14
---

# PKG-05 – Zeichenbudgets und Dopplungen (`scripts/check_budget.py`)

Ziel: `scripts/check_budget.py`, `scripts/budgets.yaml` (Repo-Wurzel, nicht in `plugin/`)

## Zweck

Hält den Text klein, den ein Befehl oder ein Fachexperte lesen muss, auch wenn das Plugin wächst (neue Technologie-Skills, übernommene Erkenntnisse). Die Grenze wird geprüft, nicht nur beschrieben.

## Quellen

* KI-Umsetzung: 3.2 („Eine Stelle je Angabe“, „Schlank bleiben“), 3.3 („Lesen nur nach Bedarf“), 3.5 (Beschreibung und Punkte eines Technologie-Skills).
* TOL-09 (`rules/reading.yaml`), PKG-03 (Abgleich Spezifikation ↔ Plugin).

## Auslöser und Voraussetzungen

* **Auslöser:** die Unit-Tests (`tests/plugin_packaging/test_check_budget.py` prüft das Repo selbst); `/apptrellis:tech-promote` und `/apptrellis:learn-consolidate` nach dem Abgleich; von Hand vor einem Pull Request.
* **Voraussetzungen:** Python ab 3.10, nur Standardbibliothek. Das Skript schreibt nie.

## Eingaben

`scripts/budgets.yaml`, `plugin/rules/reading.yaml`, die Dateien unter `plugin/skills/`, `plugin/agents/`, `plugin/rules/`. Aufruf:

```
python scripts/check_budget.py [--root <Repo>] [--report]
```

## Ablauf

**Budgets** (Zeichen; in `scripts/budgets.yaml` je Art ein `default` und Ausnahmen je Name):

| Schlüssel | Gemessen wird |
|---|---|
| `command_skill` | `skills/<befehl>/SKILL.md` |
| `start_reading` | `SKILL.md` des Befehls und die Regeldateien unter `read` in `rules/reading.yaml` |
| `agent` | `agents/<name>.md` |
| `rule` | jede Datei unter `rules/` |
| `tech_skill`, `tech_section` | `skills/tech-<name>/SKILL.md` und jeder Punkt `## <Nr>. …` |
| `description` | Beschreibung im Kopf, getrennt nach `command`, `tech_skill`, `agent` |

**Dopplungen.** Ein Satz ab `duplicates.min_chars` Zeichen darf nicht in zwei Dateien stehen, die zusammen gelesen werden: Befehl und seine Regeldateien (`read`, `delegate`, `review`), Fachexperte und `core-rules.md`, `agent-contract.md` sowie die Regeldateien, die seine Datei nennt, Regeldateien untereinander. Kopf, Codeblöcke, Tabellen und Überschriften zählen nicht. `duplicates.allowed` nennt Dateipaare, bei denen die Spezifikation denselben Wortlaut an beiden Stellen verlangt.

**Rückfälle** (feste Muster im Skript): in der Datei eines Fachexperten `rules/coordination.md` oder `templates/document-conventions.md`; in einem Befehl „Gemeinsame Startschritte“, `rules/process-elements.yaml`, `document_status.py list` oder Plugin-Regeldateien in der Pflichtlektüre eines Auftrags.

## Ergebnisse

* Je Befund eine Zeile (`COMMAND`, `START`, `AGENT`, `RULE`, `TECH_SKILL`, `TECH_SECTION`, `DESCRIPTION`, `DUPLICATE`, `FORBIDDEN`); letzte Zeile: Zahl der Werte und Befunde. `--report` gibt je Wert Zeichen und Budget aus.
* **Exitcodes:** 0 keine Befunde, 1 Befunde, 2 Aufruffehler.

## Regeln und Grenzen

* Ein Budget wird nur bewusst angehoben: im selben Pull Request, mit Begründung, nach Zustimmung des Betreibers. Vorher wird geprüft, ob gekürzt oder zusammengeführt werden kann. Die Werte liegen knapp über dem Stand bei Einführung.
* Sinngleiche, anders formulierte Dopplungen erkennt das Skript nicht; sie bleiben Aufgabe der Prüfung eines Pull Requests.
* Gezählt werden Zeichen, nicht Tokens (Tokens ≈ Zeichen ÷ 3).

## Abnahme

Unit-Tests `tests/plugin_packaging/test_check_budget.py`:

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Repo im aktuellen Stand | keine Befunde, Exitcode 0 |
| 2 | Befehl über dem Budget | `COMMAND` und `START` |
| 3 | Fachexperte, Regeldatei, Punkt eines Technologie-Skills, Beschreibung über dem Budget | `AGENT`, `RULE`, `TECH_SECTION`, `DESCRIPTION` |
| 4 | Satz aus einer Regeldatei in der Datei eines Fachexperten bzw. eines Befehls, der sie liest | `DUPLICATE` |
| 5 | Derselbe Satz in einem Befehl, der die Regeldatei nicht liest; erlaubtes Dateipaar | kein Befund |
| 6 | `rules/coordination.md` in der Datei eines Fachexperten; „Gemeinsame Startschritte“ in einem Befehl | `FORBIDDEN` |
| 7 | `budgets.yaml` fehlt | Exitcode 2 |

## Annahmen und offene Punkte

* **Annahme:** Die Schwelle von 50 Zeichen trifft ganze Sätze, nicht Wendungen.
* **Offen:** Ob die Budgets in der Praxis zu eng sind, zeigt die erste Übernahme eines Skills oder einer Erkenntnis.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
