# AppTrellis – Entscheidungen zum Plugin

Stand: 14.12.2026

Entscheidungen zur Entwicklung des Plugins selbst, mit Datum, Begründung und verworfenen Alternativen.

| ID | Datum | Entscheidung | Begründung | Verworfen |
|---|---|---|---|---|
| DEC-001 | 2026-12-11 | Plugin, Spezifikation und Dokumentation liegen in einem öffentlichen Repo; das Plugin in `plugin/`, die Dokumentation in `docs/`, der Marketplace-Katalog im Wurzelordner. | Eine Version und ein Änderungsprotokoll; Dokumentation läuft der Plugin-Version nicht hinterher; bei der Installation wird nur `plugin/` kopiert. | Zwei Repos (Plugin, Dokumentation); Plugin im Wurzelordner mit `docs/` darin |
| DEC-002 | 2026-12-11, geändert 2026-12-14 | Das Plugin wird nach „Documentation first“ entwickelt: erst `spec/`, dann `plugin/` und `docs/`. Aus `spec/` lässt sich das Plugin jederzeit neu schreiben. Abnahme sind die Abschnitte „Abnahme“ der Bestandteil-Spezifikationen; Hooks, Werkzeuge und Skripte haben Unit-Tests, alles Übrige wird in der Nutzung erprobt. Ein Prüffall (Eval) entsteht nur aus einem in der Nutzung gefundenen Fehler. | Gleicher Grundsatz wie für Projekte; Neubau oder Portierung bleibt möglich. Die vorab erzeugten 136 Prüffälle waren nie gelaufen, an Claude Code gebunden, teuer im Lauf (grob 40 bis 100 Millionen Tokens) und bei jeder Änderung zu pflegen; Fehler fallen in der Nutzung auf und kommen über `learn-promote` zurück. | Plugin als einzige Quelle; vollständige Evals als Abnahme (bis 2026-12-14) |
| DEC-003 | 2026-12-11 | Plattformunabhängiger Kern mit Adaptern je Plattform; Claude Code zuerst, Codex als zweite Plattform, wenn der Kern stabil ist. | Skills, Subagents, Hooks und Plugins gibt es auf beiden Plattformen; Unterschiede liegen in Formaten und Ereignissen. | Nur Claude Code; beide Plattformen gleichzeitig |
| DEC-004 | 2026-12-11 | `spec/` deutsch, `docs/` deutsch und englisch; Datei- und Ordnernamen englisch. | Konzept ist deutsch entstanden; Nutzerdokumentation soll international lesbar sein. | Spezifikation englisch oder zweisprachig |
| DEC-005 | 2026-12-11 | Das Repo beginnt mit neuer Historie. Testdurchläufe und die Entstehungsgeschichte bleiben im privaten Arbeits-Repo. | Testdurchläufe enthalten Projektinhalte, die nicht öffentlich werden sollen. | Übernahme der bisherigen Git-Historie |
| DEC-007 | 2026-12-14 | Der Startaufruf der Hooks ist ein kurzes Shell-Skript `hooks/run-hook.sh`, das die Plattform in Bash ausführt; unter Windows ist dafür Git for Windows mit Git Bash Voraussetzung. Die Prüflogik bleibt in Python. | Claude Code führt Hook-Befehle unter Windows in Git Bash aus, ohne Git Bash in PowerShell; eine Befehlsform für alle Systeme ist nicht dokumentiert. Git ist ohnehin Voraussetzung, Git for Windows enthält Git Bash. Ein Startaufruf in Python ist nicht möglich, weil er Python erst finden muss. | Zwei Fassungen (Bash und PowerShell) je Betriebssystem, nicht wählbar in `hooks.json`; Aufruf ohne Startaufruf (`python3 … \|\| py -3 …`), verfälscht Exitcodes |
| DEC-006 | 2026-12-14 | Der Marketplace des Plugins heißt `apptrellis`; installiert wird mit `apptrellis@apptrellis`. | Stabil, ein Plugin je Repo: Der Name hängt nicht an Nutzer oder Repo-Namen und bleibt bei Umzug oder weiteren Plugins gleich. | `apptrellis-marketplace`; `jonazarov-apptrellis` |

## Änderungsprotokoll

| Datum | Änderung |
|---|---|
| 2026-12-11 | Angelegt mit DEC-001 bis DEC-005 |
| 2026-12-14 | DEC-006 (Marketplace-Name, A-10) ergänzt |
| 2026-12-14 | DEC-007 (Startaufruf der Hooks, Git Bash unter Windows) ergänzt |
| 2026-12-14 | DEC-002 geändert: Abnahme ohne vollständige Evals; Prüffälle nur noch aus Fehlern |
