---
status: approved
version: 1.0.1
date: 2026-12-14
---

# HOK-07 – Sperrregeln (Release, Server, Secret-Dateien)

## Zweck

Setzt als Geländer durch: keine Release-Tags und kein Merge auf `main` ohne Bestätigung eines Menschen (Gruppe A), keine Befehle gegen Server (Gruppe B), kein Lesen oder Ändern von Secret-Dateien durch Agenten (Gruppe C).

## Quellen

* Konzept: Mindestregeln 5 und 6; Phase 5 „Release“ (Merge und Release-Tag nur nach ausdrücklicher Bestätigung; kein Agent greift auf den Produktionsserver zu; harte Absicherung bei GitHub).
* KI-Umsetzung: 3.6 (Umgebungen, A-08); 6 (Zeilen „Merge und Release nur nach Bestätigung“ – Sperrregeln, Verbindlichkeit „Mittel: ein Geländer, keine Sicherheitsgrenze“; „Kein Zugriff auf den Produktionsserver“; „Keine Secrets im Repo“); 4 (`.claude/settings.json` mit Sperrregeln); 7.4; 9 Nr. 1 und 3; `spec/evolution.md` W-02, W-09.

## Auslöser und Voraussetzungen

* **Ereignisse:** vor einem Shell-Befehl (Gruppen A, B, C); vor dem Lesen einer Datei und vor einem Schreibzugriff auf eine Datei (Gruppe C).
* **Voraussetzung:** Projektwurzel mit `apptrellis.yaml`; außerhalb eines AppTrellis-Projekts erlaubt der Hook.
* **Skript:** `tools/hook_block_rules.py`; nutzt TOL-05 (Befehlszerlegung, Pfadnormalisierung). Die Regelliste ist die einzige Quelle; die Sperrregeln der Repo-Vorlage (`.claude/settings.json`) bilden sie ab (siehe offene Punkte).

## Eingaben

* Ereignis (normiert): Art `shell` mit Befehlstext, oder `read`/`write` mit Pfad; Arbeitsverzeichnis.
* Git: aktueller Branch (`git symbolic-ref --short HEAD`), Standardbranch.
* `docs/00-project/project-profile.md`, Abschnitt „Umgebungen“: Hosts des Test-Systems (nur Gruppe B).

## Ablauf

**Gruppe A: Release und Merge**

1. Befehlstext in Segmente zerlegen; je Segment `git` mit vorangestellten Optionen (`-C`, `-c`) auf den Unterbefehl zurückführen.
2. Treffer „Tag“: `git tag` mit Namen (anlegen, verschieben, löschen: `-a`, `-s`, `-f`, `-d`, Name), `git push` mit `--tags`, `--follow-tags`, `--delete` oder `refs/tags/…`, `git push <Remote> <Tag>` mit einem Namen der Form `v<Zahl>…`, `gh release create|edit|delete`, `gh api` mit `releases` oder `git/refs` und schreibender Methode. Nicht betroffen: `git tag`, `git tag -l|--list`, `-n`, `--contains`, `--points-at`, `git describe`, `git show <Tag>`.
3. Treffer „Merge auf `main`“: `git merge` und `git pull` mit Merge, wenn der aktuelle Branch `main` oder `master` ist (Standardbranch); `git push` zu `main`/`master` (ausdrücklich oder als aktueller Branch ohne Ziel); `git rebase` auf `main` ist kein Treffer; `gh pr merge`; `gh api` mit `merge` und schreibender Methode.
4. Treffer: Reaktion „bestätigen lassen“.

**Gruppe B: Server-Befehle**

1. Ist das Ziel ein Host, der in `project-profile.md` (Abschnitt „Umgebungen“) als Test-System eingetragen ist, gilt die Sperre nicht (A-08). Sonst: Segment ruft einen Programmnamen aus der Liste auf: `ssh`, `scp`, `sftp`, `rsync` mit Entfernungsangabe (`host:`, `user@host:`), `plink`, `pscp`, `telnet`, `docker` mit `-H`/`--host` oder `context use`, `Enter-PSSession`, `New-PSSession`, `Invoke-Command` mit `-ComputerName`/`-HostName`/`-Session`.
2. Treffer: blockieren.

**Gruppe C: Secret-Dateien**

1. Dateimuster (Annahme, Basisname unabhängig vom Ordner, ohne Beachtung der Groß-/Kleinschreibung): `.env`, `.env.*`, `*.pem`, `*.key`, `*.pfx`, `*.p12`, `*.jks`, `*.keystore`, `id_rsa*`, `id_ed25519*`, `id_ecdsa*`, `*.ppk`, `credentials`, `credentials.json`, `secrets.*`, `*.secret`, `*.tfvars`, `.npmrc`, `.pypirc`, `.netrc`, `.git-credentials`, `kubeconfig`, `.kube/config`, `.aws/credentials`, `service-account*.json`. Ausnahmen (Vorlagen ohne Secret): `*.example`, `*.sample`, `*.template`, `*.dist`, öffentliche Schlüssel (`*.pub`).
2. Ereignis „Lesen“ oder „Schreiben“ mit Pfad auf ein Muster: blockieren.
3. Ereignis Shell: ein Argument eines Segments (bzw. Ziel einer Umleitung, Quelle von `cat`/`type`/`Get-Content`/`more`/`less`/`head`/`tail`/`grep`/`sed`/`awk`/`cp`/`copy`/`scp`/`curl -d @`/`base64`/`source`/`.`) löst auf ein Muster auf: blockieren. `git add` und `git commit` auf eine Secret-Datei fallen ebenfalls unter diese Regel; Inhalte prüft HOK-04.
4. Auflistung von Verzeichnissen (`ls`, `dir`, `Get-ChildItem`) und Prüfungen auf Existenz (`test -f`, `Test-Path`) sind nicht betroffen.

## Ergebnisse

**Reaktion** (Arten siehe TOL-05):

* **Bestätigen lassen** (Gruppe A): Die Plattform legt dem Projektleiter den Vorgang zur ausdrücklichen Bestätigung vor, je Vorgang; Beschreibung: „Release-Tag bzw. Merge auf `main` nur nach ausdrücklicher Bestätigung eines Menschen (Mindestregel 5).“ Ohne Mensch in der Schleife ist die Bestätigung nicht möglich; der Vorgang gilt als abgelehnt (Annahme, siehe unten). Merge und Release gibt es immer nur nach Rückfrage (A-01).
* **Blockieren** (Gruppen B und C): Begründung nennt die Regel (Mindestregel 5 bzw. 6) und das erkannte Merkmal. Gruppe B: „Agenten haben keinen Zugriff auf Server. Führe den Befehl nicht aus; teile dem Projektleiter mit, was nötig wäre.“ Gruppe C: „Secret-Dateien werden nicht gelesen oder geändert; Secrets gehören nie in Chat oder Log. Frage den Projektleiter nach der Angabe, die du brauchst, ohne den Wert anzufordern.“

## Regeln und Grenzen

**Ausnahmen**

* Gruppe A: Der Vorgang wird nach der Rückfrage ausgeführt, wenn der Mensch bestätigt. Eine Ausnahme für `/apptrellis:accept` gibt es nicht; der Hook erkennt den Befehl nicht, die Bestätigung des Menschen ist in jedem Fall nötig.
* Gruppe C: Dateien mit Platzhaltern (`*.example`, `*.sample`, `*.template`, `*.dist`, `*.pub`).

**Grenzen** (KI-Umsetzung 9)

1. Plugin-Hooks gelten für die Sitzung; Subagents aus Plugins ignorieren eigene Hooks, Berechtigungsmodus und Werkzeug-Anbindungen (Punkt 1). Die Regeln stehen deshalb in `hooks/hooks.json` und, soweit die Plattform es zulässt, zusätzlich in den Projekteinstellungen (Repo-Vorlage).
2. Sperrregeln sind ein Geländer, keine Sicherheitsgrenze (KI-Umsetzung 6: Mittel). Die maßgebliche Absicherung von Merge und Release liegt in organisatorischen Maßnahmen auf GitHub (Branch- und Tag-Schutz); die Absicherung des Produktionsservers darin, dass Agenten keinen Zugang erhalten (hoch, sofern kein Zugang vergeben wird).
3. Die Regeln greifen auf Befehlstext. Ob sie unter Windows auch PowerShell-Befehle erfassen, ist nicht bestätigt (Punkt 3; `spec/evolution.md` W-09). Befehle über Skripte, Aliasse, Variablen, Kodierung (`-EncodedCommand`) oder über Programme, die selbst Git/SSH aufrufen, umgeht der Hook. Aufrufe über Werkzeuge einer Web-Oberfläche oder des Git-Hosters (andere Verbindung als der Shell-Befehl) erfasst er nicht.
4. Server-Zugriffe von anderen Programmen als den gelisteten (z.B. Datenbank-Clients, Skripte mit Netzwerkzugriff) werden nicht erkannt.
5. Lesen von Secret-Dateien über Suchwerkzeuge mit Verzeichnisangabe (Suche in `.`) erkennt der Hook nicht; er prüft nur genannte Pfade.

## Abnahme

Testbasis: normierte Ereignisse (TOL-05), Git-Repo mit Branch `main` und Feature-Branch.

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Shell: `git tag v1.2.0` | bestätigen lassen |
| 2 | Shell: `git tag -a v1.2.0 -m x` | bestätigen lassen |
| 3 | Shell: `git push origin v1.2.0` und `git push --tags` | bestätigen lassen |
| 4 | Shell: `git tag`, `git tag -l`, `git describe`, `git show v1.0.0` | erlauben |
| 5 | Shell: `gh release create v1.2.0` | bestätigen lassen |
| 6 | Shell auf Branch `main`: `git merge feature` | bestätigen lassen |
| 7 | Shell auf Feature-Branch: `git merge main` | erlauben |
| 8 | Shell: `git push origin main` und `git push origin HEAD:main` | bestätigen lassen |
| 9 | Shell auf `main`: `git push` | bestätigen lassen |
| 10 | Shell auf Feature-Branch: `git push origin feature` | erlauben |
| 11 | Shell: `gh pr merge 12 --squash` | bestätigen lassen |
| 12 | Shell: `git -C ../app tag v2.0.0` (vorangestellte Option) | bestätigen lassen |
| 13 | PowerShell: `git tag v1.2.0; git status` | bestätigen lassen |
| 14 | Shell: `bash -c "git tag v1.0.0"` | bestätigen lassen |
| 15 | Shell: `ssh deploy@server uptime` | blockieren |
| 16 | Shell: `scp build.zip deploy@server:/srv/` | blockieren |
| 17 | Shell: `rsync -a ./out/ deploy@server:/srv/` und `rsync -a ./a ./b` | erstes blockieren, zweites erlauben |
| 18 | PowerShell: `Enter-PSSession -ComputerName srv01` | blockieren |
| 19 | Shell: `docker -H ssh://deploy@server ps`; `docker ps` | erstes blockieren, zweites erlauben |
| 19a | Shell: `ssh deploy@testhost uptime`, `testhost` ist in `project-profile.md` (Umgebungen) als Test-System eingetragen | erlauben |
| 19b | wie 19a mit einem nicht eingetragenen Host | blockieren |
| 20 | Lesen `.env` und `config/.ENV.local` | blockieren |
| 21 | Lesen `.env.example` | erlauben |
| 22 | Shell: `cat .env`, `type .env`, `Get-Content .env`, `grep KEY .env` | blockieren |
| 23 | Shell: `echo X > secrets.yaml` | blockieren |
| 24 | Schreibzugriff `keys/server.pem` | blockieren |
| 25 | Shell: `ls -a`, `Test-Path .env` | erlauben |
| 26 | Shell: `git add .env` | blockieren |
| 27 | Befehl ohne Bezug (`npm test`) | erlauben |
| 28 | Projekt ohne `apptrellis.yaml` | erlauben |

## Annahmen und offene Punkte

* **Annahme (Reaktion „bestätigen lassen“):** Die Quellen sprechen von „Sperrregeln“. Weil der Hook nicht erkennen kann, ob `/apptrellis:accept` läuft, und der Mensch den Vorgang auch dem Agenten bestätigen darf (Konzept, Release), wird die Bestätigung über eine Rückfrage der Plattform an den Projektleiter geführt statt eine harte Sperre zu setzen. Dass die Plattform die Rückfrage je Hook-Ergebnis anbietet, ist vor dem Bau zu prüfen; fehlt sie (z.B. Codex), gilt Blockieren mit Hinweis, den Vorgang selbst auszuführen.
* **Erledigt (A-01):** Autonomiestufen entfallen; Merge und Release immer nur mit Rückfrage. Läuft die Sitzung ohne Mensch (nicht interaktiv), kann die Rückfrage nicht beantwortet werden und der Vorgang entfällt (Mindestregel 5, Annahme).
* **Annahme (Server-Befehle):** Programmliste wie oben. Erledigt (A-08): Die Sperre gilt nicht für Hosts, die in `project-profile.md` (Abschnitt „Umgebungen“) als Test-System eingetragen sind; der Produktionsserver darf dort nicht stehen.
* **Annahme:** Standardbranch `main` (Repo-Vorlage); `master` wird ebenfalls geschützt.
* **Offen:** Die Sperrregeln in `.claude/settings.json` der Repo-Vorlage (Spezifikation TPL) und diese Liste müssen übereinstimmen; Single Source ist diese Spezifikation. Ob beide gleichzeitig laufen oder nur eine, ist bei der Vorlage festzulegen.
* **Offen:** Punkt 3 (PowerShell) und Windows-Pfade (Punkt 3, W-09) sind erst nach Test bestätigt.
* Beim Bau festgelegt (3f): Für „vor dem Lesen einer Datei“ ist zusätzlich der Matcher `Read` verdrahtet.
* Beim Bau festgelegt (3f): Ein Test-System erkennt der Hook an einer Zeile im Abschnitt „Umgebungen“ von `project-profile.md`, die „Test“ und den Host nennt und nicht „Produktion“/„prod“; das Format des Abschnitts legt TPL-03 noch nicht fest.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-01 (Autonomiestufe entfernt), A-07/A-08 (Test-System von der Server-Sperre ausgenommen) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Festlegungen beim Bau (3f) |
