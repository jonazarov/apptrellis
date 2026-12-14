---
status: approved
version: 1.0.0
date: 2026-12-14
---

# HOK-03 – Schreibschutz für `apptrellis.yaml`

## Zweck

Schützt die Projektkonfiguration `apptrellis.yaml` vor Änderungen außerhalb von `tools/project_config.py` (`init`, `set`, `mark-synced`; B-01).

## Quellen

* Konzept: Projektkonfiguration („Maßgeblich für Koordinator und Fachexperten ist die Projektkonfiguration“; Änderung nennt betroffene Ergebnisse und legt das Nachziehen zur Entscheidung vor).
* KI-Umsetzung: 3.6 (Die Datei wird nur über `tools/project_config.py` geschrieben, Hook auf Schreibzugriff); 3.3 (`configure`); 3.7 (`synced`); 4 (Repo-Vorlage); 9 Nr. 1 und 3.

## Auslöser und Voraussetzungen

* **Ereignisse:** (a) vor einem Schreibzugriff auf eine Datei; (b) vor einem Shell-Befehl.
* **Voraussetzung:** Die Projektwurzel ist das Verzeichnis mit `apptrellis.yaml`, bei fehlender Datei der Wurzelordner des Git-Repos (sonst das Arbeitsverzeichnis); so lässt sich auch das Anlegen schützen (siehe Ausnahmen).
* **Skript:** `tools/hook_config_guard.py`; nutzt TOL-05. Der freigegebene Weg ist `tools/project_config.py` (TOL-04) mit den schreibenden Unterbefehlen `init`, `set` und `mark-synced`.

## Eingaben

* Ereignis (normiert): Pfad bzw. Befehlstext, Arbeitsverzeichnis, Wurzelordner des Plugins.

## Ablauf

**Prüflogik, Schreibzugriff**

1. Zielpfad normalisieren. Entspricht er `<Projektwurzel>/apptrellis.yaml` (nur diese Datei, nicht Dateien gleichen Namens in Unterordnern): blockieren.

**Prüflogik, Shell-Befehl**

1. Befehlstext in Segmente zerlegen (TOL-05, auch verschachtelte Zeichenketten).
2. Segmente, die ein Aufruf von `project_config.py` aus dem Plugin mit Unterbefehl `init`, `set` oder `mark-synced` sind (Interpreter `python`, `python3`, `py`; Skriptpfad löst unter `tools/` im Wurzelordner des Plugins auf), werden erlaubt. Lesende Unterbefehle (`show`, `get`, `validate`) sind ohnehin lesend.
3. In allen übrigen Segmenten: blockieren, wenn `apptrellis.yaml` (auch relativ, mit Pfadpräfix oder in Anführungszeichen) als Ziel eines Schreibmusters vorkommt: Umleitung, `tee`, `sed -i`, `perl -i`, `Set-Content`, `Add-Content`, `Out-File`, `cp`/`copy`/`mv`/`move`/`rm`/`del`/`Remove-Item`/`Rename-Item` mit der Datei als Ziel, `git checkout`/`restore`/`reset`/`stash` mit der Datei als Pfad, Inline-Code von `python`/`node`, der die Datei nennt.
4. Lesezugriffe (`cat`, `type`, `Get-Content`, `grep`, `git diff`, `git show`) erlauben.

## Ergebnisse

**Reaktion:** Blockieren mit Begründung: „`apptrellis.yaml` wird nur über `tools/project_config.py` geschrieben (`init` durch `setup`, `set` durch `configure`, `mark-synced` durch `sync`). Änderungen der Konfiguration legst du über `/apptrellis:configure` vor; das Nachziehen betroffener Projektergebnisse wird dort zur Entscheidung vorgelegt.“

## Regeln und Grenzen

**Ausnahmen**

* Aufruf von `project_config.py` (Unterbefehle `init`, `set`, `mark-synced`) aus dem Plugin.
* Ist die Datei noch nicht vorhanden, wird das Anlegen über `project_config.py init` zugelassen (durch `/apptrellis:setup`); ein anderes Anlegen wird blockiert.

**Grenzen** (KI-Umsetzung 9)

1. Plugin-Hooks gelten für die Sitzung; Subagents ignorieren eigene Hooks (Punkt 1), die Verdrahtung steht deshalb in `hooks/hooks.json`.
2. Der Hook erkennt nicht, welcher Befehl `project_config.py` aufruft. Dass nur `configure` `set` aufruft (und `setup` nur `init`, `sync` nur `mark-synced`), ist Prozess in den Befehlen.
3. Die Erkennung beruht auf Befehlstext (wie Punkt 3): Verschleierte Schreibvorgänge (Variablen, Kodierung, Skriptdateien) und PowerShell-Befehle sind nicht als erfasst bestätigt.
4. Änderungen durch Werkzeuge außerhalb der Sitzung (Editor, Git außerhalb) betreffen den Hook nicht.

## Abnahme

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Schreiben von `<Wurzel>/apptrellis.yaml` | blockieren |
| 2 | Ersetzung in `apptrellis.yaml` (z.B. `prototype: H` → `T`) | blockieren |
| 3 | Pfad in anderer Schreibweise (`.\APPTRELLIS.YAML`, `./docs/../apptrellis.yaml`) | blockieren |
| 4 | Schreiben von `docs/apptrellis.yaml` oder `apptrellis.yaml.md` | erlauben |
| 5 | Shell: `echo "class: E" > apptrellis.yaml` | blockieren |
| 6 | Shell: `sed -i 's/H/E/' apptrellis.yaml` | blockieren |
| 7 | PowerShell: `Set-Content -Path apptrellis.yaml -Value ...` | blockieren |
| 8 | Shell: `git checkout -- apptrellis.yaml` | blockieren |
| 9 | Shell: `cat apptrellis.yaml`, `Get-Content apptrellis.yaml`, `git diff apptrellis.yaml` | erlauben |
| 10 | Shell: `python <Plugin>/tools/project_config.py set technical-design E --dec DEC-004` | erlauben |
| 11 | Shell: `python <Plugin>/tools/project_config.py set ...; echo x >> apptrellis.yaml` | blockieren (zweites Segment) |
| 12 | Shell: `python ./project_config.py set ...` (nicht aus dem Plugin) | blockieren |
| 13 | Datei fehlt; `project_config.py init` | erlauben |
| 14 | Datei fehlt; Schreiben der Datei per Schreibzugriff im Wurzelordner des Git-Repos | blockieren |
| 15 | Datei fehlt; Schreiben einer anderen Datei | erlauben |

## Annahmen und offene Punkte

* **Erledigt (B-01):** `setup` legt die Datei über `project_config.py init` an, `configure` ändert über `set`, `sync` vermerkt `synced` über `mark-synced`; die KI-Umsetzung 3.6 ist entsprechend formuliert.
* **Annahme:** Der freigegebene Weg ist ein Werkzeug (TOL-04), nicht eine Freigabemarke; Begründung wie in HOK-02.
* **Erledigt (A-01):** Autonomiestufen entfallen; es gibt nichts festzuhalten.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-01 (Autonomiestufe-Punkt erledigt), B-01 (nur über `project_config.py`) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
