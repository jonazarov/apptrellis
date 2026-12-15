---
status: approved
version: 1.2.0
date: 2026-12-15
---

# PKG-03 – Abgleich Spezifikation ↔ Plugin (`scripts/check_spec.py`)

## Zweck

Prüft, dass jede Datei in `plugin/` auf ihre Spezifikation verweist und umgekehrt jede Spezifikation ihre Datei(en) im Plugin hat, und meldet fehlende oder verwaiste Teile. Prüft zusätzlich die Versionsstände. So bleibt das Plugin aus seiner Spezifikation neu schreibbar.

## Quellen

* KI-Umsetzung: 3.8 („Abgleich: Ein Skript prüft, dass jede Datei in `plugin/` auf ihre Spezifikation verweist und umgekehrt, und meldet fehlende oder verwaiste Teile“; Änderungsweg; `traceability.md`: Konzept-Abschnitt → Bestandteil → Datei in `plugin/` → Eval); 3.1 (Aufbau, eine Version); 8 (Version erhöhen); 3.9.
* `spec/components/README.md`: Ordner, IDs, Ziel in `plugin/`.

## Auslöser und Voraussetzungen

* **Auslöser:** vor jedem Pull Request im Plugin-Repo und bei jeder Prüfung des Pull Requests (Annahme: automatisch durch die Plattform des Repos, z.B. GitHub Actions; sonst von Hand); durch `/apptrellis:learn-consolidate` und `/apptrellis:tech-promote` vor dem Pull Request.
* **Voraussetzungen:** Python, nur Standardbibliothek; Git für die Option `--base`. Nur im Plugin-Repo (nicht Teil von `plugin/`, wird nicht in Projekte kopiert).
* **Ort:** `scripts/check_spec.py` im Wurzelordner des Repos (Annahme; die Quelle nennt keinen Ort).

## Eingaben

* `spec/components/<Ordner>/<ID>-<name>.md`: alle Bestandteil-Spezifikationen (IDs nach `spec/components/README.md`).
* `spec/traceability.md`: Tabelle Konzept-Abschnitt → Bestandteil-ID → Datei oder Muster in `plugin/` → Eval (Annahme zur Tabellenform: eine Zeile je Zuordnung; Spalten in dieser Reihenfolge; Pfade relativ zu `plugin/` bzw. `evals/`, Muster mit `*` und `**`).
* `plugin/` (alle Dateien, darunter `plugin/CHANGELOG.md`, B-04; ohne `plugin/evals/`, das keine Rückverweise trägt), `plugin/evals/`, `tests/`, `plugin/.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`.
* Optionen.

## Ablauf

**Aufruf**

```
python scripts/check_spec.py [--root <Repo>] [--base <Git-Verweis> | --no-base] [--format text|json] [--strict]
```

* `--base`: Git-Verweis, gegen den die Versionserhöhung geprüft wird. Ohne Angabe gilt der neueste erreichbare Release-Tag `v<x.y.z>` (`git describe --tags --abbrev=0 --match "v[0-9]*"`), damit die Prüfung bei jedem Lauf greift und nicht vergessen werden kann. Gibt es im Git-Repo keinen solchen Tag: Warnung `NO_RELEASE_TAG`. Außerhalb eines Git-Repos oder ohne Git entfällt die Prüfung ohne Meldung.
* `--no-base`: Versionserhöhung nicht prüfen.
* `--strict`: Warnungen wie Befunde behandeln.

**Schritte**

1. **Spezifikationen einlesen.** Dateien nach Namensmuster `<ID>-<name>.md` mit `ID` = `RUL|CMD|AGT|TPL|HOK|TOL|PKG|SKL` und zweistelliger oder längerer Nummer (Technologie-Skills `SKL-nn` liegen in `spec/components/skills/`, Ziel `plugin/skills/tech-<name>/SKILL.md`, B-05). Doppelte IDs, Dateiname ohne passenden Ordner (siehe Ordnertabelle der README) oder Kopf ohne `status`, `version`, `date`: Befund `SPEC_FORMAT`.
2. **Zuordnung einlesen** aus `spec/traceability.md`: je ID die Muster für Dateien in `plugin/` und Evals.
3. **Spezifikation → Plugin.**
   * ID kommt in der Zuordnung nicht vor: `SPEC_UNMAPPED`.
   * Die Muster einer ID treffen keine Datei in `plugin/`: `TARGET_MISSING` (Plugin-Teil fehlt).
   * Hook-Spezifikationen (`HOK-nn`): `plugin/hooks/hooks.json` enthält einen Eintrag, dessen Befehl das zugeordnete Skript unter `tools/` aufruft: sonst `HOOK_NOT_WIRED`.
   * Eval-Muster nennt Dateien, die in `plugin/evals/` bzw. (Muster mit `../`) im Repo fehlen: `EVAL_MISSING` (Warnung). Ohne Muster: Warnung `EVAL_UNDEFINED` nur bei Hooks, Werkzeugen und Packaging (`HOK`, `TOL`, `PKG`), die einen Unit-Test brauchen; bei allen anderen Bestandteilen ist „–“ der Regelfall (DEC-002).
4. **Plugin → Spezifikation.** Jede Datei unter `plugin/` (rekursiv) außer den Ausnahmen:
   * trifft kein Muster in der Zuordnung: `PLUGIN_ORPHAN` (verwaiste Datei);
   * trifft Muster mehrerer IDs: `PLUGIN_AMBIGUOUS`;
   * **Rückverweis** im Kopf der Datei, soweit das Format Kommentare zulässt: Markdown `<!-- spec: <ID> -->` am Anfang des Textkörpers (nach einem eventuellen Frontmatter), YAML und Python `# spec: <ID>` in den ersten zehn Zeilen. Fehlt der Verweis: `BACKREF_MISSING`; stimmt er nicht mit der ID der Zuordnung überein: `BACKREF_MISMATCH`. JSON-Dateien (`plugin.json`, `hooks.json`) haben keinen Rückverweis; ihre Zuordnung steht allein in der Zuordnung (PKG-01, alle `HOK-nn`). Dateien unter `templates/` haben keinen Rückverweis, weil sie in Projekte kopiert werden; für sie gilt nur die Zuordnung (Annahme).
   * Ausnahmen (kein Befund): `learnings/inbox/**` (Daten aus Projekten), `**/__pycache__/**`, `*.pyc`, `.DS_Store`.
5. **Zuordnungen prüfen.** Muster in `spec/traceability.md`, die weder Datei in `plugin/` noch ID treffen: `TRACE_DANGLING`.
6. **Versionsstände.**
   * `plugin/.claude-plugin/plugin.json`: `version` hat die Form `x.y.z`; sie gleicht dem obersten Versionsabschnitt in `plugin/CHANGELOG.md` (nicht „Unveröffentlicht“): sonst `VERSION_MISMATCH`.
   * `.claude-plugin/marketplace.json`: Eintrag ohne `version` oder mit gleicher; `source` löst auf einen Ordner mit Manifest auf: sonst `MARKETPLACE_MISMATCH`.
   * Gegen den Verweis (`--base` oder neuester Release-Tag): Gibt es Änderungen unter `plugin/` seit dem Verweis, auch noch nicht übernommene, (`git diff --name-only <base> -- plugin/`), muss `version` größer sein als die Version im Verweis (Vergleich numerisch nach `x.y.z`): sonst `VERSION_NOT_RAISED`.
   * `plugin/CHANGELOG.md`: jeder Versionsabschnitt hat die Unterabschnitte „Änderungen“ und „Nachholen in bestehenden Projekten“ (PKG-04): sonst `CHANGELOG_FORMAT`.
7. **Ausgabe** nach Format: je Befund Code, Datei, Meldung; am Ende Zusammenfassung: geprüfte Spezifikationen, Plugin-Dateien, Befunde, Warnungen.

## Ergebnisse

* **Textbericht** (oder JSON: `findings[]`, `warnings[]`, `summary`) auf der Standardausgabe; das Skript ändert keine Dateien.
* **Exitcodes:** 0 keine Befunde (Warnungen erlaubt, außer `--strict`); 1 Befunde; 2 Aufruf- oder Lesefehler (z.B. `traceability.md` fehlt, Git nicht aufrufbar bei `--base`).
* Das Skript ist plattformunabhängig und gilt für alle Adapter: Für Codex kommen weitere Dateien in `plugin/` hinzu (KI-Umsetzung 3.1), die dieselbe Zuordnung benötigen.

## Regeln und Grenzen

* Das Skript prüft Verweise und Versionen, nicht den Inhalt. Dass eine Datei ihrer Spezifikation inhaltlich entspricht, belegen Unit-Tests, die Nutzung und Prüffälle aus Fehlern (KI-Umsetzung 3.8: „Abnahme“).
* Es prüft nicht, ob `docs/` deutsch und englisch zur Spezifikation passt (Änderungsweg ist Prozess).
* `spec/traceability.md` ist von Menschen gepflegt; das Skript erzeugt sie nicht.
* Läuft im Plugin-Repo, nicht in Projekten.

## Abnahme

Testbasis: ein kleines Beispielrepo mit zwei Spezifikationen und passendem `plugin/`.

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Konsistentes Repo | Exitcode 0 |
| 2 | Spezifikation `TOL-09` ohne Eintrag in `traceability.md` | `SPEC_UNMAPPED` |
| 3 | Eintrag nennt `tools/x.py`, Datei fehlt | `TARGET_MISSING` |
| 4 | Datei `plugin/tools/extra.py` ohne Zuordnung | `PLUGIN_ORPHAN` |
| 5 | Datei trifft Muster zweier IDs | `PLUGIN_AMBIGUOUS` |
| 6 | Python-Datei ohne `# spec:`-Zeile | `BACKREF_MISSING` |
| 7 | Rückverweis nennt andere ID als die Zuordnung | `BACKREF_MISMATCH` |
| 8 | Markdown-Skill mit `<!-- spec: CMD-01 -->` nach dem Frontmatter | kein Befund |
| 9 | `hooks.json` ohne Eintrag für `HOK-03` | `HOOK_NOT_WIRED` |
| 10 | Datei unter `learnings/inbox/` ohne Zuordnung | kein Befund |
| 11 | Datei in `templates/` ohne Rückverweis, aber zugeordnet | kein Befund |
| 12 | Zuordnung ohne passende Datei und ohne ID | `TRACE_DANGLING` |
| 13 | `version` im Manifest ≠ oberster Abschnitt im Changelog | `VERSION_MISMATCH` |
| 14 | Marketplace-Eintrag mit abweichender `version` oder `source` auf nicht vorhandenen Ordner | `MARKETPLACE_MISMATCH` |
| 15 | `--base v0.1.0`, Datei in `plugin/` geändert, `version` unverändert | `VERSION_NOT_RAISED` |
| 16 | `--base v0.1.0`, nur `spec/` geändert | kein Befund |
| 17 | Versionsabschnitt ohne „Nachholen in bestehenden Projekten“ | `CHANGELOG_FORMAT` |
| 18 | Hook, Werkzeug oder Packaging ohne Test; anderer Bestandteil ohne Fall | Warnung `EVAL_UNDEFINED`, Exitcode 0 (mit `--strict`: 1); keine Warnung |
| 19 | Doppelte ID in zwei Dateien / Kopf ohne `status` | `SPEC_FORMAT` |
| 20 | `traceability.md` fehlt | Exitcode 2 |
| 21 | Windows-Pfade mit Backslash und Leerzeichen | gleiches Ergebnis wie unter Linux |
| 22 | `--format json` | gültiges JSON mit denselben Befunden |

## Annahmen und offene Punkte

* **Annahme (Quelle der Zuordnung):** `spec/traceability.md` mit den Spalten Konzept-Abschnitt, Bestandteil-ID, Datei(en) in `plugin/`, Eval. Die `README.md` der Bestandteile nennt nur den Zielordner je Art; die Datei je Bestandteil nennt die KI-Umsetzung 3.8 als Inhalt von `traceability.md`.
* **Annahme (Rückverweis):** Form `spec: <ID>` als Kommentar. Die Quelle sagt nur, jede Datei verweise auf ihre Spezifikation. JSON und Vorlagen sind ausgenommen (siehe Ablauf).
* **Annahme (Ort und Aufruf):** `scripts/check_spec.py`, automatisch bei Pull Requests, wenn die Plattform des Repos es erlaubt. Der Ort ist nicht festgelegt.
* **Annahme:** Version-Erhöhung nur bei Änderungen unter `plugin/` (PKG-04).
* **Erledigt (3g):** Zu jeder Spezifikation existiert ein Eval unter `plugin/evals/` bzw. ein Unit-Test unter `tests/`; die Prüfung bleibt eine Warnung.
* **Erledigt (2026-12-14):** Die SKL-Spezifikationen sind geschrieben; `traceability.md` ordnet jedem Skill-Ordner seine SKL-ID zu. Ursprünglich: Solange keine `SKL-nn` geschrieben sind, deckte TPL-09 in `traceability.md` das Muster `skills/tech-*/**` ab; mit den SKL-Spezifikationen ist es auf diese zu verteilen, damit kein `PLUGIN_AMBIGUOUS` entsteht.
* **Offen:** Zuordnung zu Dateien, die für die zweite Plattform entstehen (Codex): Muster in `traceability.md` je Plattform.
* Beim Bau festgelegt (3f): JSON-Dateien, die mehreren IDs derselben Art zugeordnet sind (`plugin.json`: PKG-01/PKG-04; `hooks.json`: alle HOK), ergeben kein `PLUGIN_AMBIGUOUS`.
* Beim Bau festgelegt (3f, geändert 3g): Muster der Spalte Eval beginnen mit `evals/` (relativ zu `plugin/`) oder `../` (relativ zur Repo-Wurzel, z.B. Unit-Tests unter `tests/`); Muster der Spalte Datei mit `../` gelten relativ zur Repo-Wurzel; Anmerkungen in Klammern werden entfernt; `{a,b}` wird ausgeschrieben.
* Beim Bau festgelegt (3f): `TARGET_MISSING` gilt, wenn kein Muster einer ID eine Datei trifft (nicht je Muster).
* Beim Bau festgelegt (3f): Rückverweise auch in Shell-Skripten (`.sh`): `# spec: <ID>` in den ersten zehn Zeilen.
* Beim Bau festgelegt (3f): `HOOK_NOT_WIRED` prüft, ob ein `command` in `hooks.json` den Skriptnamen nennt.
* Beim Bau festgelegt (3f): Das Datum im Changelog wird nicht geprüft (PKG-04, Abnahme 8, bleibt Prüfung bei der Freigabe).
* Beim Bau festgelegt (3f): Tests des Plugins liegen außerhalb von `plugin/` unter `tests/` (Repo-Wurzel), mit `unittest` ausführbar; `.gitattributes` hält `*.sh` auf LF.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-04 (`plugin/CHANGELOG.md`), B-05 (ID `SKL`, Ordner `skills/`), A-10 (keine Änderung nötig) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Offener Punkt zu `skills/tech-*/**` erledigt (SKL-01 bis SKL-13) |
| 1.0.2 | 2026-12-14 | Festlegungen beim Bau (3f) |
| 1.0.3 | 2026-12-14 | 3g: Evals in plugin/evals/, Unit-Tests als Abnahme für Hooks, Werkzeuge und Packaging |
| 1.1.0 | 2026-12-14 | DEC-002: Prüffall nur noch für Hooks, Werkzeuge und Packaging erwartet |
| 1.2.0 | 2026-12-15 | Versionserhöhung ohne `--base` gegen den neuesten Release-Tag geprüft; Warnung `NO_RELEASE_TAG`; Option `--no-base`; freigegeben durch den Projektleiter |
