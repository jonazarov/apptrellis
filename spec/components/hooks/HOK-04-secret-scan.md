---
status: approved
version: 1.0.0
date: 2026-12-14
---

# HOK-04 – Keine Secrets in Commits

## Zweck

Prüft vor einem Commit die zu committenden Änderungen auf typische Muster von Secrets und blockiert den Commit bei einem Treffer.

## Quellen

* Konzept: Mindestregel 6 („Secrets gehören nie in Repo, Image, Chat oder Log. Gerät eines hinein, wird es sofort erneuert.“); Mindestregel 10.
* KI-Umsetzung: 6 (Zeile „Keine Secrets im Repo“, Verbindlichkeit „Mittel“); 9 Nr. 1 und 3.

## Auslöser und Voraussetzungen

* **Ereignis:** vor einem Shell-Befehl, der einen Commit ausführt (ein Segment des Befehlstexts ruft `git commit` auf, auch mit vorangestellten Optionen wie `git -C <Ordner>` oder `-c k=v`).
* **Voraussetzung:** Das Arbeitsverzeichnis (bzw. `-C`-Ordner) liegt in einem Git-Repo; `git` ist aufrufbar. Sonst: erlauben und melden, dass nicht geprüft werden konnte.
* **Skript:** `tools/hook_secret_scan.py`; nutzt TOL-05. Die Liste der Dateimuster für Secret-Dateien teilt es mit HOK-07 (Gruppe C).

## Eingaben

* Ereignis (normiert): Befehlstext, Arbeitsverzeichnis.
* Git: `git diff --cached --name-only`, `git diff --cached -U0`; bei `-a`/`--all` (auch in `-am`) zusätzlich `git diff -U0` (geänderte, verfolgte Dateien); bei `--amend` zusätzlich nichts (der alte Commit liegt bereits im Repo).

## Ablauf

**Prüflogik**

1. Segment mit `git commit` finden; Optionen für Zustand des Index bestimmen (`-a`, `--all`).
2. Dateinamen der zu committenden Änderungen holen. Passt ein Name auf ein Secret-Dateimuster (HOK-07, Gruppe C): Treffer „Secret-Datei“. Ausgenommen sind Muster-Ausnahmen der Gruppe C (z.B. `.env.example`).
3. Hinzugefügte Zeilen (`+`, ohne `+++`) lesen; Binärdateien werden übersprungen und gezählt. Jede Zeile gegen Muster prüfen:
   * private Schlüsselblöcke (`-----BEGIN … PRIVATE KEY-----`);
   * Zugangsschlüssel bekannter Anbieter (z.B. `AKIA…`, `ghp_`/`gho_`/`ghu_`/`ghs_`/`ghr_`/`github_pat_`, `xox[abprs]-`, `AIza…`, `sk-…` mit mindestens 20 Zeichen);
   * JSON Web Tokens (drei Base64-Teile mit `eyJ`);
   * Zugangsdaten in Adressen (`://benutzer:passwort@`);
   * Zuweisungen an Namen wie `password`, `passwort`, `secret`, `token`, `api_key`, `apikey`, `client_secret`, `private_key` mit einem Wert von mindestens acht Zeichen in Anführungszeichen oder nach `=`/`:`.
4. Platzhalter sind kein Treffer: Werte in `<…>`, `${…}`, `{{…}}`, `%…%`, leer oder nur aus `x`/`*`, die Wörter `changeme`, `example`, `dummy`, `placeholder`, `your-…`, sowie Verweise auf Umgebungsvariablen (`os.environ`, `process.env`, `getenv`).
5. Treffer vorhanden: blockieren. Keiner: erlauben.

## Ergebnisse

**Reaktion:** Blockieren mit Begründung: je Treffer Datei, Zeilennummer im Diff, Name des Musters; **der Wert wird nicht ausgegeben** (höchstens die ersten vier Zeichen, mit Auslassung). Hinweis: „Secret aus der Änderung entfernen (Umgebungsvariable oder Secret-Speicher nutzen). Ist es bereits in einem Chat, einem Log oder einem früheren Commit gelandet, ist es sofort zu erneuern (Mindestregel 6).“ Konnte nicht geprüft werden: erlauben, Meldung an den Koordinator.

## Regeln und Grenzen

**Ausnahmen**

* Platzhalter nach Ablauf Ziffer 4.
* Dateien mit ausdrücklich synthetischen Testwerten dürfen die Zeile mit der Markierung `apptrellis:allow-secret` enden lassen; die Zeile wird dann nicht geprüft (Annahme). Der Hook meldet die Zahl solcher Zeilen.
* Löschende Zeilen (`-`) werden nicht geprüft.

**Grenzen** (KI-Umsetzung 9)

1. Der Hook läuft als Plugin-Hook der Sitzung; Subagents ignorieren eigene Hooks (Punkt 1), die Verdrahtung steht in `hooks/hooks.json`. Commits außerhalb der Sitzung (Editor, Git-Oberfläche, andere Terminals) werden nicht geprüft.
2. Die Muster erfassen nur typische Formen; unbekannte Anbieter, kodierte oder zerlegte Secrets und Secrets in Binärdateien erkennt der Hook nicht. Verbindlichkeit: mittel (KI-Umsetzung 6).
3. Die Erkennung des Commits beruht auf Befehlstext (Punkt 3): Ob PowerShell-Befehle und Aufrufe über Aliasse oder Skripte erfasst werden, ist nicht bestätigt. Fehlt der Befehlstext des Commits (z.B. `git` über ein Skript), läuft keine Prüfung.
4. Secrets, die schon in früheren Commits stehen, werden nicht gefunden.

## Abnahme

Testbasis: temporäres Git-Repo, Änderungen per `git add` bereitstellen, Hook mit Befehl `git commit …` aufrufen. Die Testwerte sind erfundene Muster ohne Gültigkeit.

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Index enthält Zeile mit privatem Schlüsselblock | blockieren; Muster „privater Schlüssel“; kein Wert in der Begründung |
| 2 | Index enthält erfundenen `ghp_`-Token (36 Zeichen) | blockieren |
| 3 | Index enthält `password = "Abcdef123456"` | blockieren |
| 4 | Index enthält `password = os.environ["DB_PASSWORD"]` | erlauben |
| 5 | Index enthält `password: <hier-eintragen>` und `token=${TOKEN}` | erlauben |
| 6 | Index enthält Datei `.env` (beliebiger Inhalt) | blockieren (Secret-Datei) |
| 7 | Index enthält `.env.example` mit Platzhaltern | erlauben |
| 8 | Index enthält erfundene URL `https://user:geheim123@host/x` | blockieren |
| 9 | Nur entfernte Zeile mit Secret (Diff `-`) | erlauben |
| 10 | `git commit -am "x"`; Secret nur in verfolgter, nicht gestageter Datei | blockieren |
| 11 | `git commit -m "x"` ohne `-a`; Secret nur in nicht gestagter Datei | erlauben |
| 12 | Befehl `git -C sub commit -m x` mit Secret im Index von `sub` | blockieren |
| 13 | Befehl `git add . && git commit -m x` (Index beim Prüfzeitpunkt noch leer) | blockieren mit Hinweis, zuerst zu stagen und den Commit getrennt auszuführen (sicher scheitern, siehe Annahmen) |
| 14 | Markierte Zeile `apptrellis:allow-secret` | erlauben, mit Meldung zur Zahl der übersprungenen Zeilen |
| 15 | Binärdatei im Index | erlauben, mit Meldung über die Zahl der übersprungenen Binärdateien |
| 16 | Befehl ohne Commit (`git status`, `git log`) | erlauben, keine Prüfung |
| 17 | PowerShell-Befehl `git commit -m "x"` | gleiches Verhalten wie Fall 1 bis 3 |
| 18 | `git` nicht auffindbar | erlauben, mit Meldung „nicht geprüft“ |

## Annahmen und offene Punkte

* **Annahme (Ziffer 13):** Ein Befehl, der `git add` und `git commit` verkettet, kann zum Prüfzeitpunkt nicht gegen den späteren Index geprüft werden. Der Hook blockiert ihn mit der Aufforderung, zuerst zu stagen und den Commit getrennt auszuführen. Alternative: stattdessen die Arbeitskopie gegen `HEAD` prüfen; dann entstehen Fehltreffer durch Dateien, die nicht committet werden.
* **Annahme:** Die Markierung `apptrellis:allow-secret` und die Muster- und Platzhalterliste sind ein Anfangsstand. Die Quellen legen weder Muster noch Ausnahmen fest.
* **Offen:** Muster zum Aufspüren hoch entropischer Zeichenketten sind nicht vorgesehen (zu viele Fehltreffer); ob sie ergänzt werden, ist offen.
* **Offen:** Eine Prüfung per Git-eigenem Commit-Hook (wirkt auch außerhalb der Sitzung) ist nicht Teil der Quellen und nicht festgelegt.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
