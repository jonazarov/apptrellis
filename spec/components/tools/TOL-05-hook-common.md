---
status: approved
version: 1.0.1
date: 2026-12-14
---

# TOL-05 – `hook_common.py`: gemeinsame Bausteine der Hooks

## Zweck

Trennt die plattformunabhängige Prüflogik der Hooks (Python) vom Adapter der Plattform: Ereignisse werden normiert, Ergebnisse in die Reaktionsform der Plattform übersetzt. Dazu kommen gemeinsame Hilfen (Pfadnormalisierung, Zerlegung von Befehlstext, Projektwurzel).

## Quellen

* KI-Umsetzung: 3.9 (Hooks: Prüflogik in Python plattformunabhängig, Ereignisnamen und Verdrahtung je Plattform); 3.1 (nur Standardbibliothek); 6; 9 Nr. 1 und 3.
* Konzept: Hook (Begriffe: „technisch erzwungene Regel der Arbeitsumgebung“).

## Auslöser und Voraussetzungen

* **Auslöser:** Wird von jedem Hook-Skript (HOK-01 bis HOK-07) eingebunden; kein eigener Aufruf.
* **Voraussetzungen:** Python ab 3.10, nur Standardbibliothek (Hooks nutzen keine Zusatzpakete, B-15).

## Eingaben

* Ereignisdaten der Plattform auf der Standardeingabe (Form je Plattform, siehe `spec/platforms.md`).
* Aufrufargument des Hook-Skripts: `--platform <Name>` (Vorgabe: Claude Code).
* Wurzelordner des Plugins (vom Adapter geliefert).

## Ablauf

**Normiertes Ereignis** (Annahme)

| Feld | Inhalt |
|---|---|
| `kind` | `write`, `read` oder `shell` |
| `paths` | Zielpfade bei `write`/`read` |
| `old_text`, `new_text`, `content`, `replace_all` | Änderungsangaben bei `write`, soweit geliefert |
| `command` | Befehlstext bei `shell` |
| `cwd` | Arbeitsverzeichnis |
| `plugin_root` | Wurzelordner des Plugins |

Die Zuordnung der Werkzeuge der Plattform zu diesen Arten (z.B. mehrere Schreib- und Shell-Werkzeuge) steht in `spec/platforms.md`. Hooks sind für alle Shell-Werkzeuge der Plattform zu verdrahten (Bash und PowerShell unter Windows).

**Reaktion** (normiert)

| Art | Bedeutung |
|---|---|
| `allow` | erlauben, ohne Meldung |
| `notice` | erlauben mit Meldung an den Koordinator |
| `ask` | bestätigen lassen: Die Plattform fragt den Projektleiter; ohne Mensch in der Schleife gilt der Vorgang als abgelehnt (Annahme) |
| `block` | blockieren; Begründung an den Agenten |

Jedes Hook-Skript stellt eine Funktion `evaluate(event) -> Reaktion` bereit; `run(evaluate)` liest das Ereignis, ruft sie auf und gibt die Reaktion in der Form der Plattform aus (Adapter).

**Sicher scheitern.** Kann ein Hook das Ereignis nicht lesen oder wirft er einen Fehler, gilt: bei Hooks, die blockieren (HOK-01 bis HOK-05, HOK-07) `block` mit Hinweis auf den Fehler; bei HOK-06 (nur Meldung) `notice`. Ausnahme: Fehlen von `git` bei HOK-04/HOK-05 ist `notice` („nicht geprüft“), kein `block`.

**Hilfen**

1. `find_project_root(cwd)`: Verzeichnis mit `apptrellis.yaml` aufwärts suchen; sonst `None`.
2. `normalize_path(pfad, root)`: absolut machen, `..` und Schrägstriche vereinheitlichen, Verknüpfungen auflösen, Groß-/Kleinschreibung unter Windows ignorieren, Laufwerksbuchstaben und UNC-Schreibweise vereinheitlichen; liefert zusätzlich den Pfad relativ zur Projektwurzel oder `None` außerhalb.
3. `split_command(text)`: Befehlstext in Segmente zerlegen an `;`, `&&`, `||`, `|`, `&` und Zeilenumbruch (außerhalb von Anführungszeichen), jedes Segment in Programm und Argumente (`shlex` für POSIX-Schreibweise; angepasste Zerlegung für PowerShell mit `'…'`, `"…"` und Gravis-Escape). Verschachtelte Zeichenketten werden rekursiv zerlegt: Argument nach `-c` bei `bash`/`sh`/`zsh`, nach `-Command`/`-c` bei `powershell`/`pwsh`, nach `/c` bei `cmd`, `eval`; vorangestellte Variablenzuweisungen (`NAME=x cmd`) und `env`, `sudo`, `time`, `call`, `&` (PowerShell-Aufruf) werden übersprungen; bei `git` werden `-C <Ordner>` und `-c k=v` ausgewertet und der Unterbefehl bestimmt.
4. `secret_file_patterns()`: Dateimuster der Gruppe C aus HOK-07, gemeinsam genutzt von HOK-04 und HOK-07.
5. `git(args, cwd)`: ruft Git mit Zeitgrenze (fünf Sekunden) auf und liefert Ausgabe oder Fehler.
6. `is_plugin_tool_call(segment, plugin_root, name)`: wahr, wenn das Segment `python`/`python3`/`py` mit einem Skript aufruft, dessen aufgelöster Pfad `<plugin_root>/tools/<name>` ist (Grundlage für den freigegebenen Weg in HOK-02, HOK-03).

## Ergebnisse

* Funktionen und Reaktionsformen wie oben. Das Modul schreibt keine Dateien, außer Ausgabe an Standardausgabe und -fehler.
* Das Hook-Skript endet mit dem Exitcode, den die Plattform für die Reaktion verlangt (Adapter); die Zuordnung steht in `spec/platforms.md`.

## Regeln und Grenzen

* Keine Zusatzpakete. Keine Netzwerkzugriffe. Jeder Aufruf endet innerhalb weniger Sekunden; ein Hook darf die Arbeit nicht merklich bremsen.
* Die Zerlegung von Befehlstext ist eine Annäherung: Verschleierung (Variablen, Kodierung, Alias, Skriptdateien, Here-Strings) wird nicht erkannt (KI-Umsetzung 9 Nr. 3). Ob PowerShell-Befehle zuverlässig erfasst werden, ist nicht bestätigt.
* Der Adapter für Codex folgt nach Prüfung der offiziellen Dokumentation (KI-Umsetzung 9 Nr. 14).

## Abnahme

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | `split_command('a && b; c \| d')` | vier Segmente |
| 2 | `split_command("echo 'a;b'")` | ein Segment (Trennzeichen in Anführungszeichen) |
| 3 | `split_command('bash -c "git tag v1; ls"')` | enthält die Segmente `git tag v1` und `ls` (verschachtelt) |
| 4 | `split_command('powershell -Command "git tag v1"')` | enthält `git tag v1` |
| 5 | `split_command('FOO=1 git -C sub tag v1')` | Programm `git`, Ordner `sub`, Unterbefehl `tag` |
| 6 | `split_command('git -c core.x=1 commit -m "a b"')` | Unterbefehl `commit`; Argument `a b` als eines |
| 7 | PowerShell-Schreibweise mit Anführungszeichen und Gravis | Segmente korrekt |
| 8 | `normalize_path` mit `SRC\App\..\x.py`, `./src//x.py`, Groß-/Kleinschreibung | gleicher Pfad `src/x.py` |
| 9 | `normalize_path` mit Verknüpfung nach `src/` | aufgelöster Pfad liegt in `src/` |
| 10 | Pfad außerhalb der Projektwurzel | relativer Pfad `None` |
| 11 | Unlesbare Eingabe an einem blockierenden Hook | `block` mit Fehlerhinweis; an HOK-06: `notice` |
| 12 | `find_project_root` in Unterordner | findet Wurzel; ohne `apptrellis.yaml` `None` |
| 13 | `is_plugin_tool_call` mit Skript aus dem Plugin / aus anderem Ordner | wahr / falsch |
| 14 | `git`-Aufruf mit Zeitüberschreitung | Fehler, `notice`/`block` je Hook (siehe oben) |
| 15 | Adapter Claude Code: Reaktion `block` bzw. `ask` | Plattform blockiert bzw. fragt (an der Plattform prüfen) |

## Annahmen und offene Punkte

* **Annahme:** Normiertes Ereignis und Reaktionsarten wie oben; die Quellen legen die Schnittstelle zwischen Hook-Skript und Plattform nicht fest.
* **Annahme:** `ask` wird von der Plattform als Rückfrage an den Menschen angeboten; ob und wie, ist vor dem Bau zu prüfen (KI-Umsetzung 9 Nr. 14 für Codex; für Claude Code gegen die offizielle Dokumentation).
* **Erledigt (B-15):** Mindestversion von Python ist 3.10. **Offen:** Verhalten, wenn die Plattform Hook-Ausgabe mit Zeichen außerhalb der Konsolenkodierung (Windows) nicht darstellt: Ausgabe in UTF-8.
* Beim Bau festgelegt (3f): Reaktion `block`: Exitcode 2, Begründung auf stderr. `ask`: Exitcode 0 mit `hookSpecificOutput.permissionDecision: "ask"` und `permissionDecisionReason`. `notice`: Exitcode 0 mit `systemMessage` und `hookSpecificOutput.additionalContext`, bei Sitzungsbeginn Klartext auf stdout. An der Plattform noch nicht beobachtet (3g).
* Beim Bau festgelegt (3f): Eigener Zerleger für Bash- und PowerShell-Befehle statt `shlex`; Segmente auch für `$()`, Klammern, Pipelines und Umleitungen.
* Beim Bau festgelegt (3f): Hooks mit blockierender Wirkung blockieren auch bei einem Fehler im Skript selbst; HOK-06 und HOK-08 blockieren nie.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-15 (Python ab 3.10) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Festlegungen beim Bau (3f) |
