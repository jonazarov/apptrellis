---
status: approved
version: 1.2.0
date: 2026-12-16
---

# TOL-09 – `brief.py`: Startwerkzeug der Befehle

Ziel in `plugin/`: `tools/brief.py`, `rules/reading.yaml`

## Zweck

Ersetzt die gemeinsamen Startschritte der Befehle durch einen Aufruf: prüft Voraussetzungen, gibt den Stand des Projekts in Kurzform aus und nennt die Regeldateien, die der Befehl liest. So gelangen Regeln, Register und Prozesselemente nur in den Kontext, wo sie gebraucht werden. Gibt außerdem Prozesselemente und einzelne Punkte eines Technologie-Skills aus.

## Quellen

* KI-Umsetzung: 3.3 (Start jedes Befehls), 3.1 (Python-Voraussetzung, nur Standardbibliothek), 3.5 (Technologie-Skills, Inhaltspunkte 1 bis 7), 3.6 (Projektkonfiguration, `process-elements.yaml`), 5 (Freigabestand, Bestehende Projekte, Register mit IDs).
* RUL-05 (`process-elements.yaml`), RUL-06 (Aufteilung der Regeln nach Leser), TOL-02 (Kopfstatus), TOL-11 (Freigabestand je Phasenschritt), TOL-04 (Projektkonfiguration), TPL-03 (Register unter `docs/00-project/`), TPL-09 (Aufbau eines Technologie-Skills).

## Auslöser und Voraussetzungen

* **Auslöser:** erster Schritt jedes Befehls (`start`); `setup`, `configure` und `status` für die Anzeige der Prozesselemente (`elements`); Koordinator und Fachexperten mit Shell für Technologie-Skills (`tech`).
* **Voraussetzungen:** Python ab 3.10, nur Standardbibliothek. Das Werkzeug schreibt nie.

## Eingaben

* `rules/reading.yaml` (Lesetabelle), `rules/process-elements.yaml`, `.claude-plugin/plugin.json` (Version).
* Im Projekt: `apptrellis.yaml`, `docs/00-project/approvals.yaml` und Dateien der Phasenschritte (TOL-11), Register unter `docs/00-project/` (`open-questions.md`, `gaps-and-exceptions.md`, `rule-decisions.md`, `decisions.md`, `changes.md`, `ways-of-working.md`).
* Technologie-Skills: `.claude/skills/tech-<name>/SKILL.md` im Projekt, sonst `skills/tech-<name>/SKILL.md` im Plugin.

## Ablauf

**Aufruf**

```
python brief.py start <befehl> [--root <Projektordner>]
python brief.py elements [--root <Projektordner>]
python brief.py tech <name> [<Nr> ...] [--root <Projektordner>]
python brief.py tech --list [--root <Projektordner>]
python brief.py doctor
python brief.py update [--root <Projektordner>]
```

**Lesetabelle `rules/reading.yaml`.** Je Befehl: `config` (`required`: ohne `apptrellis.yaml` anhalten; `optional`: Stand nur, wenn vorhanden; `none`: kein Projektstand), `read` (zu Beginn vollständig lesen), `delegate` (vor dem ersten Auftrag an einen Fachexperten), `review` (vor einem Prüfauftrag und bei einem Prüfbericht), `lookup` (nur bei Bedarf), `elements` (Prozesselemente, deren Variante der Befehl braucht; `all` für alle), `packages` (Zusatzpakete). Jeder Befehl des Plugins hat genau einen Eintrag. Die Datei ist die einzige Stelle, die festlegt, welche Regeldatei welcher Befehl liest.

**`start <befehl>`**

1. Kopfzeile: Befehl, Version des Plugins, Python-Version.
2. Voraussetzungen: Fehlt `apptrellis.yaml` bei `config: required` oder ist sie nicht lesbar: Zeile `STOP: …` mit Verweis auf `/apptrellis:setup`; es folgen weder Stand noch Leseliste. Bei `optional`: `HINWEIS`. Fehlende Zusatzpakete: `HINWEIS` mit Installationsweg. `setup` bei vorhandener Konfiguration: `HINWEIS`, nichts zu überschreiben.
3. Stand in Kurzform:
   * Konfiguration: Klasse, Schutzbedarf, vermerkte Fassungen (`synced`).
   * Prozesselemente des Befehls: Variante, Abweichung vom Standard der Klasse, Vermerk (`DEC`, `EXC`), Inhalt der Variante aus `process-elements.yaml`; Untergrenzen des Schutzbedarfs.
   * Freigabestand je Phasenschritt (TOL-11): je Schritt Stand, Datum, Bezug, Zahl der Dateien; bei Abweichungen höchstens drei Dateien (geändert, neu, fehlt) und „… und n weitere“. Kopfstatus nur für Schritte im Stand `legacy` (höchstens drei Dateien mit Wert); dann zusätzlich `HINWEIS`, dass `/apptrellis:sync` sie in den Freigabestand übernimmt. Liegen Mockups direkt in `docs/02-technical/mockups/` (ohne Schritt), folgt ein `HINWEIS` mit Verweis auf `/apptrellis:sync`. Ist `approvals.yaml` nicht lesbar: Zeile „FREIGABESTAND: nicht lesbar“, Tore gelten als nicht freigegeben.
   * Offene und zurückgestellte Fragen (ID, Status, Dokument, Frage gekürzt); nicht behobene Lücken und Ausnahmen; Regelentscheidungen; Zahl der Entscheidungen; nicht abgeschlossene Changes.
4. Leseliste: `LESEN (jetzt, vollständig)` mit den Dateien aus `read` (absolute Pfade) und `docs/00-project/ways-of-working.md`, sobald sie Einträge hat (sonst die Zeile „keine“); danach die Listen `delegate`, `review` und `NACHSCHLAGEN` (`lookup` und die Register).

Register werden aus der ersten Tabelle gelesen, deren Kopf mit `ID` beginnt; Zeilen ohne ID der Form `XX-nnn` (z.B. Platzhalter der Vorlage) zählen nicht. Das Werkzeug ersetzt das Lesen der Register nicht, wo ein Befehl deren Einzelheiten braucht; dafür stehen sie unter `NACHSCHLAGEN`.

**`elements`.** Klassen (Name, Bedeutung, Standard-Schutzbedarf), Schutzbedarfsstufen (Merkmal der Daten, Untergrenzen) und alle Prozesselemente: mit Konfiguration je Element Variante, Abweichung, Vermerk und Inhalt; ohne Konfiguration je Element den Inhalt der Varianten H, T und E.

**`tech`.** Gibt die genannten Punkte (`## <Nr>. …`) des Skills aus, ohne Nummern alle nummerierten Punkte; erste Zeile: Name, Status, Version, Pfad. Ein Skill des Projekts geht dem gleichnamigen des Plugins vor. `--list`: alle Technologie-Skills mit Status, Version und Pfad (ohne die Befehle `tech-add` und `tech-promote`).

**`doctor`.** Lokale Programme und Zusatzpakete für `setup`: je Zeile `OK` oder `FEHLT`, Name, bei `OK` die Version, bei `FEHLT` Zweck und Installationsweg für das Betriebssystem. Geprüft: Python ab 3.10, Git, unter Windows die Git Bash neben Git for Windows (ein `bash` im Suchpfad kann die WSL sein und zählt nicht), GitHub CLI, Docker, Tesseract mit den Sprachdaten `deu` und `eng`, die Pakete `pyyaml`, `openpyxl`, `pillow`, `pytesseract`. Installiert nichts; Exitcode 0.

**`update`.** Für `sync`: vergleicht die installierte Fassung des Plugins mit der verfügbaren und nennt die Befehle zur Aktualisierung; führt nichts aus und schreibt nichts.
* Installiert ist das Plugin aus einem Marketplace, wenn es unter `<plugins>/cache/<marketplace>/<plugin>/<version>/` liegt (Ablage von Claude Code). Sonst (z.B. `--plugin-dir`): Zeile „nicht aus einem Marketplace geladen“, `STAND unbekannt`.
* Quelle des Marketplaces und Schalter `autoUpdate` aus `<plugins>/known_marketplaces.json`; Geltungsbereich der Installation aus `<plugins>/installed_plugins.json` (Vorrang: Eintrag des Projekts, Eintrag des Installationsordners, Benutzer). Beide Dateien sind Ablagen von Claude Code, keine zugesicherte Schnittstelle; fehlen Angaben, wird `STAND unbekannt` gemeldet.
* Verfügbare Fassung: neuester Release-Tag `v<x.y.z>` der Quelle über `git ls-remote --tags` (nur lesend; PKG-04).
* Ausgabe: `PLUGIN … installiert`, `PLUGIN verfügbar`, `STAND neuer|aktuell|unbekannt`; bei `neuer` die Zeilen `BEFEHL claude plugin marketplace update <marketplace>`, `BEFEHL claude plugin update <plugin>@<marketplace> --scope <bereich>` und `DANACH /reload-plugins …`; `AUTOUPDATE an|aus`. Exitcode 0, auch ohne Netz oder Git.

## Ergebnisse

* Text auf der Standardausgabe.
* **Exitcodes:** 0 Ausgabe erstellt (auch mit `STOP`); 2 Aufruf- oder Lesefehler (unbekannter Befehl, Lesetabelle nicht lesbar); 3 Technologie-Skill oder Punkt nicht gefunden.

## Regeln und Grenzen

* Nur Standardbibliothek; die YAML-Dateien des Plugins werden mit einem eigenen Leser einer Teilmenge gelesen (Zuordnungen nach Einrückung, einfache Werte, `[a, b]`, `{}`, Listen aus Werten).
* Das Werkzeug entscheidet nichts: Befehlsspezifische Voraussetzungen (z.B. Tor `design` freigegeben und unverändert, Variante „wird übersprungen“) prüft der Befehl anhand der Ausgabe; ohne Eintrag eines Tors gilt dessen Kopfstatus (Stand `legacy`).
* Die Ausgabe enthält nur Inhalte aus dem Plugin und dem Projekt, keine Secrets.

## Abnahme

Unit-Tests `tests/tools/test_brief.py`:

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | YAML-Teilmenge (Kommentare, Listen, `{}`, Anführungszeichen) | richtig gelesen |
| 2 | `reading.yaml` und `process-elements.yaml` des Plugins | lesbar; jede genannte Regeldatei und jedes genannte Prozesselement existiert |
| 3 | Befehle des Plugins | jeder Befehl hat einen Eintrag in `reading.yaml`, kein Eintrag ohne Befehl |
| 4 | Register mit Einträgen, mit Platzhalterzeile, fehlend | Einträge gelesen; Datei fehlt: leer |
| 5 | Register der Repo-Vorlage | keine Einträge |
| 6 | `start status` ohne `apptrellis.yaml` | `STOP` mit Verweis auf `/apptrellis:setup`, keine Leseliste, Exitcode 0 |
| 7 | `start setup` ohne `apptrellis.yaml` | `HINWEIS`, Leseliste ohne `process-elements.yaml` |
| 8 | `start setup` mit Konfiguration | Hinweis „Setup lief bereits“ |
| 9 | Stand | Konfiguration, nur die Prozesselemente des Befehls mit Abweichung und Vermerk, Untergrenzen, Freigabestand mit Kopfstatus der Legacy-Schritte und `HINWEIS` auf `sync`, offene und zurückgestellte Fragen ohne erledigte, nicht behobene Ausnahmen |
| 9a | Stand mit Eintrag in `approvals.yaml`, danach Datei geändert | „freigegeben“ mit Datum und Bezug, kein Legacy-Hinweis; danach „geändert“ mit der Datei |
| 10 | Leseliste | `status` ohne `coordination.md` und ohne Auftragsliste, mit allen Prozesselementen; `approve` mit `delegation.md` und `findings.md` |
| 11 | `ways-of-working.md` | nur mit Einträgen in der Leseliste |
| 12 | Unbekannter Befehl | Exitcode 2 |
| 13 | `apptrellis.yaml` nicht lesbar | `STOP` |
| 14 | Befehl ohne Projektstand (`config: none`) | kein Stand, kein `STOP` |
| 15 | `tech python 7`, `tech tech-python 5 6` | nur die genannten Punkte |
| 16 | Skill oder Punkt fehlt | Exitcode 3 |
| 17 | Skill im Projekt, `--list` | Projekt-Skill wird gefunden; Liste ohne `tech-add` und `tech-promote` |
| 18 | `elements` ohne Konfiguration | Klassen, Schutzbedarf mit Untergrenzen, Inhalt je Variante |
| 19 | `elements` mit Konfiguration | zwölf Elemente mit Variante, Abweichung, Vermerk |
| 20 | `doctor` | Zeile je Programm und Paket mit `OK` oder `FEHLT`; fehlendes Programm mit Installationsweg; Exitcode 0 |
| 21 | `update`, Quelle mit neuerem Release-Tag | `STAND neuer`, höchster Tag numerisch (0.10.0 vor 0.2.0), beide `BEFEHL`-Zeilen mit Geltungsbereich, `AUTOUPDATE` |
| 22 | `update`, gleiche Fassung | `STAND aktuell`, keine `BEFEHL`-Zeile |
| 23 | `update` ohne Release-Tag oder ohne Marketplace | `STAND unbekannt`, Exitcode 0 |

## Annahmen und offene Punkte

* **Annahme:** Der Interpreter wird wie bisher vom Befehl gesucht (`python3`, `python`, `py -3`); das Werkzeug meldet nur seine Version.
* **Annahme:** `decisions.md` wird nur gezählt; Einzelheiten liest der Befehl bei Bedarf.
* **Offen:** Die Kurzfassung des Stands ist nicht im Durchlauf erprobt; reicht sie einem Befehl nicht, liest er das Register (steht unter `NACHSCHLAGEN`).
* **Offen:** Evals der Befehle sind seit der Umstellung nicht neu gelaufen.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Token-Sparsamkeit Stufe 1) |
| 0.2.0 | 2026-12-14 | Stufe 2: Unterbefehl `doctor` |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-15 | Unterbefehl `update` für `sync` (Fälle 21 bis 23); freigegeben durch den Projektleiter |
| 1.2.0 | 2026-12-16 | W-17: Stand zeigt den Freigabestand je Phasenschritt statt des Status der Dokumente (Fall 9a); `HINWEIS` bei Mockups ohne Schritt (direkt in `docs/02-technical/mockups/`); freigegeben durch den Projektleiter |
