# Prüffälle (Evals)

Hier liegen nur Prüffälle, die aus einem Fehler in der Nutzung entstanden sind (`spec/implementation.md`, Abschnitt 3.8; `spec/decisions.md`, DEC-002). Eine vollständige Sammlung wird nicht vorgehalten: Abnahme sind die Abschnitte „Abnahme“ der Bestandteil-Spezifikationen, Hooks und Werkzeuge haben Unit-Tests unter `tests/`.

Ein Fall entsteht mit der Korrektur eines Fehlverhaltens, das weder Hook noch Werkzeug verhindern kann (`/apptrellis:learn-consolidate`). Er stellt genau dieses Fehlverhalten nach. Kann ein Hook oder Werkzeug es verhindern, wird stattdessen dieser gebaut und durch einen Unit-Test belegt. Mit dem ersten Fall eines Bestandteils erhält dessen Zeile in `spec/traceability.md` das Muster `evals/<ID>/**`.

Ausführen (Claude Code, im Ordner `plugin/`):

```
claude plugin eval . --scaffold --allow-tools Bash Write Edit --runs 1
```

Einzelne Bestandteile: `--tag CMD-01`; einzelne Fälle: `--case "cmd-01-*"`. Jeder Lauf startet eine eigene Sitzung und verbraucht Tokens; `--max-cost-usd` setzt eine Obergrenze. Das Format ist das von Claude Code; Auftrag und Kriterien sind Text und auf andere Plattformen übertragbar.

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
* Kriterien stellen das gefundene Fehlverhalten nach und nennen den Abnahmepunkt der Spezifikation, gegen den es verstößt.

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
