---
status: approved
version: 1.0.0
date: 2026-12-14
---

# HOK-06 – Meldung neuer Abhängigkeiten

## Zweck

Meldet jede Änderung an Abhängigkeitsdateien (neue oder geänderte Pakete), damit ein Mensch neue Abhängigkeiten prüft. Der Hook blockiert nicht.

## Quellen

* Konzept: Mindestregel 8 („Neue Abhängigkeiten prüft ein Mensch (existiert das Paket, wird es gepflegt?); Versionen sind festgeschrieben.“).
* KI-Umsetzung: 6 (Zeile „Neue Abhängigkeiten prüft ein Mensch“: Hook meldet, `approve` führt sie in der Freigabevorlage gesondert auf; Verbindlichkeit „Prozess“); 3.3 (`approve`); `spec/evolution.md` W-01 (abgeschwächte Prüfung, zurückgestellt); 9 Nr. 1 und 3.

## Auslöser und Voraussetzungen

* **Ereignisse:** (a) vor einem Schreibzugriff auf eine Datei, deren Name auf die Liste der Abhängigkeitsdateien passt; (b) vor einem Shell-Befehl, der ein Paket installiert oder die Abhängigkeitsdatei verändert (Annahme).
* **Voraussetzung:** Projektwurzel mit `apptrellis.yaml`; sonst erlauben ohne Meldung.
* **Skript:** `tools/hook_dependency_notice.py`; nutzt TOL-05.

## Eingaben

* Ereignis (normiert): Pfad und neuer Inhalt bzw. Ersetzung, oder Befehlstext.
* Bisheriger Inhalt der Datei.
* Liste der Abhängigkeitsdateien (Konstante im Skript, Annahme): `package.json`, `package-lock.json`, `npm-shrinkwrap.json`, `yarn.lock`, `pnpm-lock.yaml`, `requirements*.txt`, `constraints*.txt`, `pyproject.toml`, `Pipfile`, `Pipfile.lock`, `poetry.lock`, `uv.lock`, `setup.cfg`, `pom.xml`, `build.gradle`, `build.gradle.kts`, `go.mod`, `go.sum`, `Cargo.toml`, `Cargo.lock`, `Gemfile`, `Gemfile.lock`, `composer.json`, `composer.lock`, `*.csproj`, `packages.config`, `Directory.Packages.props`, `Dockerfile*` (Basis-Image und Paketinstallation), `*.nuspec`.

## Ablauf

**Prüflogik, Schreibzugriff**

1. Dateiname gegen die Liste prüfen; kein Treffer: erlauben ohne Meldung.
2. Datei vorher und nachher lesen (Ersetzung anwenden, siehe HOK-02). Aus beiden Fassungen die Namen der Abhängigkeiten ziehen, soweit das Format der Standardbibliothek zugänglich ist: `json` (npm, composer), `tomllib` (`pyproject.toml`, `Cargo.toml`; ab Python 3.11, sonst zeilenweise), zeilenweise (`requirements*.txt`, `go.mod`, `Gemfile`, `Pipfile`), reguläre Ausdrücke (`pom.xml`, `*.csproj`, `Dockerfile`). Lockdateien: nur „geändert“ melden, ohne Namen.
3. Unterschied bilden: neu hinzugekommen, entfernt, Version geändert.
4. Hinweis „Version nicht festgeschrieben“ je neuer oder geänderter Abhängigkeit ohne feste Version (z.B. `^`, `~`, `>=`, `*`, `latest`, kein Versionsteil). Ausnahme: Lockdateien.
5. Konnte die Datei nicht gelesen oder zerlegt werden: melden „Abhängigkeitsdatei geändert; Namen nicht ermittelbar“.

**Prüflogik, Shell-Befehl**

1. Segmente zerlegen (TOL-05). Segment ist eine Paketinstallation mit Paketnamen: `pip install <paket>`, `python -m pip install`, `uv add`/`pip install`, `poetry add`, `npm install <paket>`/`npm i`/`npm add`, `yarn add`, `pnpm add`, `go get`, `cargo add`, `dotnet add package`, `composer require`, `gem install`, `Install-Module`, `Install-Package`, `winget install`.
2. Ohne Paketnamen (`npm install`, `pip install -r requirements.txt`) keine Meldung (Annahme): Die Abhängigkeiten stehen dann schon in einer Datei, deren Änderung Ablauf „Schreibzugriff“ meldet.

## Ergebnisse

**Reaktion:** Melden (Zugriff erlaubt). Die Meldung an den Koordinator enthält: Datei, neue Abhängigkeiten mit Version, entfernte, Versionsänderungen, Hinweis „nicht festgeschrieben“, und den Satz: „Neue Abhängigkeiten prüft ein Mensch (existiert das Paket, wird es gepflegt?). `/apptrellis:approve` führt sie in der Freigabevorlage gesondert auf.“

Der Hook legt keine Datei an. `/apptrellis:approve` ermittelt neue Abhängigkeiten selbst aus dem Unterschied der Abhängigkeitsdateien gegenüber dem letzten Freigabe-Commit (KI-Umsetzung 5: jede Freigabe ist ein eigener Commit).

## Regeln und Grenzen

**Ausnahmen**

* Keine für die Meldung. Dateien unter `raw/`, `node_modules/`, `.venv/`, `vendor/` werden ignoriert.

**Grenzen** (KI-Umsetzung 9)

1. Plugin-Hooks gelten für die Sitzung; Subagents ignorieren eigene Hooks (Punkt 1). Verdrahtung in `hooks/hooks.json`.
2. Der Hook meldet nur; die Prüfung des Menschen erzwingt er nicht. Verbindlichkeit: Prozess (KI-Umsetzung 6).
3. Installationen über Skripte, Makefiles oder entfernte Systeme werden nicht erkannt; die Erkennung von Paketbefehlen beruht auf Befehlstext (Punkt 3: PowerShell nicht bestätigt).
4. Der Hook weiß nicht, ob ein Paket existiert oder gepflegt wird; er prüft es nicht (W-01 ist zurückgestellt).

## Abnahme

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Schreiben `package.json` mit neuer Abhängigkeit `lodash: "4.17.21"` | erlauben; Meldung nennt `lodash` als neu, ohne Hinweis zur Version |
| 2 | wie 1 mit `"^4.17.0"` | erlauben; Meldung nennt `lodash` als neu und „Version nicht festgeschrieben“ |
| 3 | Schreiben `package.json`, nur Skripte geändert | erlauben, keine Meldung |
| 4 | Schreiben `requirements.txt` mit neuer Zeile `requests==2.32.0` | Meldung, neu, festgeschrieben |
| 5 | Schreiben `requirements.txt`, neue Zeile `requests` | Meldung, „nicht festgeschrieben“ |
| 6 | Schreiben `pyproject.toml`, Abhängigkeit entfernt | Meldung „entfernt“ |
| 7 | Schreiben `package-lock.json` | Meldung „geändert“, ohne Namen |
| 8 | Schreiben `src/requirements.py` | keine Meldung (Name passt nicht) |
| 9 | Ersetzung in `Dockerfile` ändert Basis-Image | Meldung „geändert“ |
| 10 | Shell: `pip install requests` | erlauben; Meldung |
| 11 | Shell (PowerShell): `Install-Module Foo` | erlauben; Meldung |
| 12 | Shell: `npm install` ohne Paket | keine Meldung |
| 13 | Datei unlesbar oder ungültig (`package.json` mit Syntaxfehler) | Meldung „Namen nicht ermittelbar“ |
| 14 | Schreiben `node_modules/x/package.json` | keine Meldung |
| 15 | Projekt ohne `apptrellis.yaml` | keine Meldung |

## Annahmen und offene Punkte

* **Annahme:** Liste der Abhängigkeitsdateien und Installationsbefehle wie oben; die Quellen nennen nur „Abhängigkeitsdateien“.
* **Annahme:** Der Hook meldet auch Paketinstallationen im Shell-Befehl, weil sie Abhängigkeitsdateien indirekt ändern; die Quellen nennen nur Änderungen an Abhängigkeitsdateien.
* **Annahme:** Mindestversion von Python für `tomllib` ist 3.11; bei älteren Versionen zeilenweises Lesen. Die Mindestversion legt `setup` fest (nicht in den Quellen).
* **Offen:** Wo die Meldungen für die Freigabevorlage gesammelt werden (Datei) ist nicht festgelegt; angenommen wird der Vergleich per Git.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
