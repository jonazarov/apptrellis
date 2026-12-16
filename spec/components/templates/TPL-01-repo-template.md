---
status: approved
version: 1.0.3
date: 2026-12-16
---

# TPL-01 Repo-Vorlage

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Auslöser und Voraussetzungen](#3-auslöser-und-voraussetzungen)
4. [Aufbau und Inhalt der Vorlage](#4-aufbau-und-inhalt-der-vorlage)
5. [Ergebnisse](#5-ergebnisse)
6. [Regeln und Grenzen](#6-regeln-und-grenzen)
7. [Abnahme](#7-abnahme)
8. [Annahmen und offene Punkte](#8-annahmen-und-offene-punkte)
9. [Änderungsprotokoll](#9-änderungsprotokoll)

## 1. Zweck

Die Repo-Vorlage ist das Gerüst, aus dem ein neues Anwendungsprojekt entsteht: Dokumentationsstruktur, Projektanweisungen, Einstellungen mit Plugin-Eintrag und Sperrregeln, Projektkonfiguration und `.gitignore`. Sie enthält nur, was je Projekt individuell wird; der Prozess selbst liegt im Plugin.

Ziel in `plugin/`: `templates/repo/` (Annahme: Unterordner, der die Struktur aus Abschnitt 4 spiegelt; Dateien mit Platzhaltern `{{…}}`).

## 2. Quellen

* KI-Umsetzung 4 (Repo-Vorlage, einschließlich `docs/04-release/`), 3.6 (Projektkonfiguration), 6 (Absicherung), 7.1 (Projektleiter), 8 (Einrichtung), 9 Nr. 3, 9.
* Konzept: Phase 0 (Setup), Projektkonfiguration, Mindestregeln 5, 6, 7.

## 3. Auslöser und Voraussetzungen

* Der Projektleiter legt ein neues Repo aus der Vorlage an (KI-Umsetzung 7.1). `/apptrellis:setup` (Phase 0) füllt die Platzhalter und legt fehlende Ordner an.
* Voraussetzung für das Befüllen: Einordnung im Dialog (Klasse, Schutzbedarf, Regelwerk, Vorgänger). Fehlt sie, bleibt `apptrellis.yaml` unbefüllt und `setup` fragt nach.
* Bringt ein Regelwerk eigene Fassungen von `CLAUDE.md` und `.claude/settings.json` mit, gehen diese vor; AppTrellis ergänzt sie nur (KI-Umsetzung 4).

## 4. Aufbau und Inhalt der Vorlage

Ordner und Dateien wie in KI-Umsetzung 4. Pflicht ist alles, was dort ohne Zusatz steht.

| Pfad | Art | Inhalt der Vorlage |
|---|---|---|
| `CLAUDE.md` | Pflicht | Projektanweisungen (siehe 4.1) |
| `.claude/settings.json` | Pflicht | Plugin-Eintrag und Sperrregeln (siehe 4.2) |
| `apptrellis.yaml` | Pflicht | Projektkonfiguration (siehe 4.3) |
| `.gitignore` | Pflicht | schließt `raw/` aus; Muster für Secret-Dateien (siehe 4.4) |
| `docs/00-project/` | Pflicht | Dokumente aus TPL-03, darunter `changes.md` (Changes, `CHG`) und der Abschnitt „Umgebungen“ in `project-profile.md`; `rulebook-profile.md` nur mit Regelwerk |
| `docs/01-functional/` | Pflicht | Dokumente aus TPL-04 und TPL-05; Unterordner `mockups/` und `attachments/`; `legacy-analysis.md` nur bei Vorgänger |
| `docs/02-technical/` | Pflicht | Dokumente aus TPL-06; Unterordner `modules/` und `mockups/` (mit `components/` und `surfaces/`); `access-model.md` nur bei mehr als einer fachlichen Rolle |
| `docs/03-review/` | Pflicht | Prüfberichte (TPL-07); zunächst leer |
| `docs/04-release/` | Pflicht | Phase 5: Dokumente aus TPL-10 (`acceptance.md`, `go-live.md`, `release-log.md`); Unterordner `user-help/`; zunächst leer |
| `config/` | Pflicht | Unterordner `components/`, `modules/`; Dateien `app.yaml`, `permissions.yaml` (Schema siehe TPL-06) |
| `raw/`, `migration/`, `prototype/`, `src/`, `tests/` | Pflicht | leere Ordner mit Platzhalterdatei; `raw/` ist von Git ausgeschlossen |

Die Dokumente in `docs/` liegen anfangs als Gerippe nach den Vorlagen TPL-03 bis TPL-06 mit Version `0.1.0` vor, ohne Inhalt außer dem Kopf, dem Überblick-Platzhalter und dem Änderungsprotokoll. Annahme: Dokumente, die erst in einer späteren Phase gebraucht werden (z.B. `component-catalog.md`), werden erst von dem Befehl der Phase angelegt; `setup` legt nur `docs/00-project/` und die Ordner an.

### 4.1 `CLAUDE.md`

Pflichtabschnitte, kurz:

1. **Projekt:** Name und ein Satz Zweck (Verweis auf `docs/00-project/project-profile.md`).
2. **Arbeitsweise:** Das Projekt folgt AppTrellis (Plugin `apptrellis`); maßgeblich ist `apptrellis.yaml`; vor jeder Arbeit lesen: Projektkonfiguration, `docs/00-project/` (Entscheidungen, offene Fragen, Regelentscheidungen, Lücken und Ausnahmen, `ways-of-working.md`).
3. **Grundregeln in einem Satz je Regel:** Dokumentation und Konfiguration vor Code; Fachexperten setzen nur auf freigegebenen Ständen auf; Inhalte deutsch, Datei- und Ordnernamen englisch; echte Personendaten nur in `raw/`.
4. **Überschreibungen der Gesprächsführung:** leerer Abschnitt; hier kann das Projekt Anweisungen aus `rules/conversation.md` überschreiben (KI-Umsetzung 3.2).

Kann-Abschnitt: Verweis auf das Regelwerk (nur mit Regelwerk). Die Mindestregeln stehen nicht in `CLAUDE.md`, sie gelten über das Plugin (`rules/core-rules.md`).

### 4.2 `.claude/settings.json`

Pflichtinhalt:

* **Plugin-Eintrag:** `extraKnownMarketplaces` (Repo `jonazarov/apptrellis`, Marketplace-Name `apptrellis`, DEC-006) und `enabledPlugins` für `apptrellis@apptrellis`; `autoUpdate: true` (KI-Umsetzung 8).
* **Sperrregeln** (Geländer, keine Sicherheitsgrenze, KI-Umsetzung 6):
  * Tags und Merge auf `main` außerhalb von `/apptrellis:accept` (z.B. `git tag`, `git push --tags`, Merge-Befehle der GitHub CLI);
  * Server-Befehle für den Produktionsserver (z.B. `ssh`, `scp`, `rsync` auf Zielhosts); sie gelten nicht für Hosts, die in `project-profile.md` (Abschnitt „Umgebungen“) als Test-System eingetragen sind (siehe HOK-07);
  * Lesen und Schreiben von Secret-Dateien (z.B. `.env*`, `*.pem`, `*.key`, `secrets/`);
  * Hinzufügen von Dateien aus `raw/` zu Git.
* Die genauen Muster legt der Bau fest; sie sind als Annahme zu dokumentieren. Offen: Ob Sperrregeln unter Windows auch PowerShell-Befehle erfassen, ist nicht bestätigt (KI-Umsetzung 9 Nr. 3); die Vorlage nennt Muster daher für Git Bash und PowerShell.
* Der Hook-Teil (kein Code ohne freigegebenen Entwurf, Freigabestand (`approvals.yaml`) nur durch `approve`, `apptrellis.yaml` nur über `tools/project_config.py`) steht nicht hier, sondern in `hooks/hooks.json` des Plugins (KI-Umsetzung 9 Nr. 1).

### 4.3 `apptrellis.yaml`

Schema laut KI-Umsetzung 3.6: `class` (H|T|E), `protection` (`low|normal|high`), `elements` (zwölf Prozesselemente mit Variante H|T|E, `design-mockups` zusätzlich `reduced`), `synced` (`apptrellis`, `rulebook`). Die Vorlage liefert eine Datei mit Platzhaltern und Kommentar je Abweichungsvermerk (`# abweichend, DEC-nnn`), ohne Kommentarkopf (kein Status, keine Version). Erzeugt und angepasst wird sie nur über `tools/project_config.py`: `init` (durch `setup`), `set` (durch `configure`), `mark-synced` (durch `sync`). Standardwerte je Klasse und Untergrenzen je Schutzbedarf stammen aus `rules/process-elements.yaml`, nicht aus der Vorlage.

### 4.4 `.gitignore`

Pflicht: `raw/`; Annahme zusätzlich: Muster für Secret-Dateien (Dopplung zu den Sperrregeln), lokale Umgebungsordner und Scratchpad-Dateien der Werkzeuge. Technologiespezifische Einträge ergänzt Phase 4.

## 5. Ergebnisse

Ein Repo mit der Struktur aus KI-Umsetzung 4, in dem `apptrellis.yaml` ausgefüllt und angezeigt ist (durch `setup`). Der Rückbericht von `setup` nennt angelegte und übersprungene Teile.

## 6. Regeln und Grenzen

* Die Vorlage enthält keine Inhalte einer Organisation und keinen Release-Automatismus (hängt von Technologie und Regelwerk ab, Phase 4).
* Keine Secrets, keine Personendaten in der Vorlage.
* Dokumentkonventionen: TPL-02.

## 7. Abnahme

* Die Struktur entspricht KI-Umsetzung 4 (einschließlich `changes.md` und `docs/04-release/`); jeder dort genannte Pfad ist angelegt oder bewusst als „nur mit Regelwerk/Vorgänger“ ausgelassen.
* `.gitignore` enthält `raw/`; ein Versuch, eine Datei aus `raw/` zu stagen, wird gemeldet.
* `.claude/settings.json` ist gültiges JSON, enthält Plugin-Eintrag und alle vier Gruppen von Sperrregeln.
* `apptrellis.yaml` ist nach `setup` vollständig: alle zwölf Prozesselemente, `synced`-Fassungen; jede Abweichung trägt eine `DEC`-ID.
* `CLAUDE.md` enthält die vier Pflichtabschnitte und keine Mindestregeln im Wortlaut.

## 8. Annahmen und offene Punkte

* Annahme: Ablage in `plugin/templates/repo/` und Platzhalter `{{…}}`; die Quellen legen das nicht fest.
* Erledigt (A-10): Marketplace-Name `apptrellis` (KI-Umsetzung 9 Nr. 9).
* Offen: Muster der Sperrregeln und ihre Wirkung unter Windows (KI-Umsetzung 9 Nr. 3).
* Offen: Zusammenspiel mit dem Plugin eines Regelwerks (KI-Umsetzung 9 Nr. 4).
* Hinweis: Das Konzept nennt die Dateien `ways-of-working.md` und `intake-notes.md` nicht; sie stehen nur in der KI-Umsetzung.
* Beim Bau festgelegt (3f): `apptrellis.yaml` liegt nicht in der Vorlage; `setup` erzeugt sie mit `project_config.py init` (bricht bei vorhandener Datei ab).
* Beim Bau festgelegt (3f): `config/permissions.yaml` und `access-model.md` liegen nicht in der Vorlage; sie entstehen nur bei mehr als einer fachlichen Rolle (B-14). `config/app.yaml` ist enthalten.
* Beim Bau festgelegt (3f): `raw/` liegt nicht in der Vorlage (die Vorlagen-`.gitignore` schließt es auch im Plugin-Repo aus); `setup` legt den Ordner an.
* Beim Bau festgelegt (3f): Sperrregeln in `.claude/settings.json`: `deny` für Lesen/Schreiben von Secret-Dateien und für `git add` auf `raw/` sowie `git add -f`; `ask` für Tags, Release, Merge auf `main`/`master` und Server-Befehle (`ssh`, `scp`, `rsync`, Remoting u.a.), weil Einstellungen keine Hosts unterscheiden; den Produktionsserver blockiert HOK-07, Test-Systeme bleiben nach A-08 erlaubt.
* Beim Bau festgelegt (3f): Platzhalter einheitlich `{{NAME}}`, erklärt in `templates/document-conventions.md`.
* Beim Bau festgelegt (3f): Form von `extraKnownMarketplaces` (`{"apptrellis": {"source": {"source": "github", "repo": "jonazarov/apptrellis"}, "autoUpdate": true}}`) bei der Probeinstallation mit Claude Code 2.1.341 bestätigt (3g).

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-07 (`docs/04-release/`, Umgebungen), A-08 (Test-System von Sperrregel ausgenommen), A-10 (Marketplace-Name), B-01 (`project_config.py`), B-03 (`changes.md`), B-14 (`access-model.md` bedingt) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Festlegungen beim Bau (3f) |
| 1.0.2 | 2026-12-14 | 3g: extraKnownMarketplaces bestätigt |
| 1.0.3 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; Mockups des Entwurfs getrennt nach `mockups/components/` und `mockups/surfaces/`; freigegeben durch den Projektleiter |
