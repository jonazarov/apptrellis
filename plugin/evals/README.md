# Evals

Prüffälle je Bestandteil. Sie sind die Abnahme nach `spec/implementation.md`, Abschnitt 3.8: Ein neu geschriebenes Plugin oder ein neuer Adapter gilt als gleichwertig, wenn er dieselben Evals besteht. Hooks und Werkzeuge werden stattdessen durch die Unit-Tests unter `tests/` abgenommen.

Ausführen (Claude Code, im Ordner `plugin/`):

```
claude plugin eval . --scaffold --allow-tools Bash Write Edit --runs 1
```

Einzelne Bestandteile: `--tag CMD-01`; einzelne Fälle: `--case "cmd-01-*"`. Jeder Lauf startet eine eigene Sitzung und verbraucht Tokens; `--max-cost-usd` setzt eine Obergrenze.

## Aufbau

```
evals/<ID>/<fall>/
├─ prompt.md          Auftrag; Kopf mit name, tags, runs, max_turns, timeout_seconds, allowed_tools
├─ graders/           je Kriterium eine Datei; Dateiname beginnt mit der Nummer des Abnahmepunkts (a01-…, a04-…)
├─ case.yaml          nur bei Ausgangsdateien: schema_version "1.1", name, context.scaffold_script
├─ setup.sh           kopiert fixture/ in den Arbeitsordner
└─ fixture/           Ausgangsdateien (erfundene Daten)
```

* `<ID>` ist die ID der Spezifikation (`CMD-01`, `AGT-02`, …), `<fall>` ein kurzer englischer Name in Kleinbuchstaben mit Bindestrichen.
* `name` im Kopf: `<id>-<fall>` in Kleinbuchstaben (z.B. `cmd-01-start-asks-class`); `tags` enthält die ID und die Gruppe (`command`, `agent`, `rule`, `template`, `skill`).
* `runs: 1` als Vorgabe; mehr nur, wo ein Verhalten erfahrungsgemäß schwankt.
* Kriterien stammen aus dem Abschnitt „Abnahme“ der Spezifikation. Jeder Abnahmepunkt, der sich in einer Sitzung ohne Nutzer prüfen lässt, ist durch mindestens ein Kriterium eines Falls abgedeckt.

## Arten von Kriterien

| `type` | Wofür | Kosten |
|---|---|---|
| `regex` | Text in der letzten Nachricht, im Verlauf (`target: trace`), in der Liste der angelegten Dateien (`target: files`) oder im Inhalt einer erzeugten Datei (`target: {source: file, path: …}`); das Muster steht in `pattern` | keine |
| `tool_used` | ein Werkzeug wurde (nicht) aufgerufen; `input_match` prüft die Eingabe; „nie“ = `min: 0`, `max: 0` | keine |
| `tool_order` | Reihenfolge zweier Aufrufe | keine |
| `file_exists` | eine Datei wurde angelegt | keine |
| `llm` | inhaltliche Bewertung durch ein Modell; das Kriterium steht im Textkörper der Datei | Modellaufruf |

Deterministische Kriterien gehen vor; `llm` nur, wo Inhalt zu bewerten ist. Muster auf `target: trace` meiden, wenn gelesene Regeldateien sie schon erfüllen (z.B. `status: approved`); dafür `tool_used` auf das Schreiben prüfen.

## Dialogische Befehle

Ein Eval läuft ohne Nutzer. Je Rückfrage oder Freigabe gibt es zwei Arten von Fällen:

* **Startfall** (`start-…`): Der Befehl wird aufgerufen. Geprüft wird, dass er an der vorgesehenen Stelle fragt (`tool_used` für das Rückfrage-Werkzeug oder `regex` auf eine Frage in der letzten Nachricht) und vorher nichts freigibt oder festlegt (kein `status: approved`, keine Datei, die erst nach der Antwort entsteht).
* **Fortsetzungsfall** (`continue-…`): Der Auftrag enthält unter „Bisheriger Verlauf“ die Fragen des Befehls und die Antworten des Projektleiters und bittet, ab dort fortzufahren. Geprüft wird der nächste Schritt.

## Grenzen

* Keine echten Personendaten, keine Secrets, keine echten Hosts; Beispiele sind erfunden.
* Ein Eval ändert nichts außerhalb seines Arbeitsordners.
