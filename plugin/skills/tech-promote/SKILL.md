---
name: tech-promote
description: "Übernimmt einen am Projekt erprobten Technologie-Skill per Pull Request mit erhöhter Versionsnummer ins Plugin-Repo (Documentation first: erst spec/, dann plugin/ und docs/); den Merge bestätigt ein Mensch, danach wird die Projektkopie entfernt."
argument-hint: "[Name des Projekt-Skills]"
disable-model-invocation: true
---
<!-- spec: CMD-16 -->
# /apptrellis:tech-promote

Du bist der Koordinator (Hauptsitzung). Stufe 2 des Lebenszyklus eines Technologie-Skills. Skill laut Aufruf: $ARGUMENTS

Auslöser: Befehl des Projektleiters, wenn ein mit `/apptrellis:tech-add` angelegter Skill erprobt ist.

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.
Ist `${CLAUDE_PLUGIN_ROOT}` nicht gesetzt (Arbeit im Plugin-Repo), lautet der Aufruf in Schritt 1 `python plugin/tools/brief.py start tech-promote`; die Pfade der Leseliste übernimmst du aus der Ausgabe.

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start tech-promote` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts (soweit vorhanden: Konfiguration, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste.
2. Bei `STOP`: Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du. Prüfe danach die Voraussetzungen dieses Befehls (Schritt 5) anhand der Ausgabe, bevor du weiterliest.
3. Lies vollständig die Dateien unter „LESEN“, die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf.
4. Lies außerdem vollständig: den Skill (Projektkopie), die Vorlage `${CLAUDE_PLUGIN_ROOT}/templates/technology-skill/SKILL.md` und die Prüfliste `${CLAUDE_PLUGIN_ROOT}/templates/review/checklist-technology-skill.md`. Zum Nachschlagen: `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json` (Version), `${CLAUDE_PLUGIN_ROOT}/CHANGELOG.md`; in der Arbeitskopie des Plugin-Repos `spec/components/README.md` (Pflichtlektüre, sobald die Arbeitskopie vorliegt), Konzept und KI-Umsetzung (`spec/concept.md`, `spec/implementation.md`) und `spec/components/packaging/PKG-04-versioning-changelog.md`.
5. Prüfe die Voraussetzungen: Projektkopie des Skills unter `.claude/skills/tech-<name>/`; Zugriff auf das Plugin-Repo (`jonazarov/apptrellis`) und die GitHub CLI (`gh --version`, `gh auth status`). Fehlt eines: melde es, nimm nichts an. Nennt der Projektleiter keinen Skill, biete die Projekt-Skills zur Auswahl an (Rückfrage mit Optionen; Liste mit Status: `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" tech --list`). Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

Kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Gesprächsführung nach `conversation.md`.

## Ablauf

1. **Skill auswählen und Reife klären.** Rückfrage mit Optionen: Wurde der Skill am Projekt erprobt? Welche Korrekturen sind eingeflossen?
2. **Allgemeingültigkeit prüfen.** Der Skill darf nichts Projektbezogenes, Organisationsspezifisches, keine Personendaten und keine Zugangsdaten enthalten. Fundstellen werden entfernt oder in Regelwerk-Profil bzw. Projektdokumentation verschoben; Änderungen an der Projektkopie legst du dem Projektleiter vor. Auf Wunsch lässt du den `independent-reviewer` mit leerem Kontext prüfen (neutral formuliert, mit Prüfliste und Verweis auf `${CLAUDE_PLUGIN_ROOT}/rules/review.md`; optional; lies vorher `${CLAUDE_PLUGIN_ROOT}/rules/findings.md`).
3. **Arbeitskopie des Plugin-Repos beschaffen.** Fork bzw. Klon außerhalb des Projektordners (Ort: Rückfrage; angenommen: der Projektleiter hat Schreibrechte oder arbeitet über einen Fork). Das Projekt-Repo wird nicht verändert, bis die Übernahme bestätigt ist.
4. **Documentation first.** In der Arbeitskopie zuerst `spec/`: Spezifikation des Skills (unter `spec/components/skills/`, ID `SKL-nn`, Ziel `plugin/skills/tech-<name>/SKILL.md`; Format der SKL-Spezifikation an vorhandenen Dateien orientieren), Verzeichnis in `spec/components/README.md`, Änderungsprotokoll und Version dort; danach `plugin/skills/tech-<name>/SKILL.md`, `docs/` (deutsch und englisch, soweit zutreffend) und `plugin/CHANGELOG.md` (Eintrag: was sich ändert, was bestehende Projekte nachholen müssen). Pflege `spec/traceability.md`. Es werden nur Dateien des betreffenden Skills und der zugehörigen Spezifikation angefasst.
5. **Version erhöhen.** Erhöhe in `plugin/.claude-plugin/plugin.json` die Version (neuer Skill: Minor-Erhöhung, als Annahme kennzeichnen) und, wo nötig, in weiteren Manifesten, damit alle Fassungen übereinstimmen. Überführe „Unveröffentlicht“ im Changelog nach PKG-04.
6. **Abgleich Spezifikation ↔ Plugin.** Führe in der Arbeitskopie `python scripts/check_spec.py` aus (Interpreter wie oben; Option `--base <letzter Release-Tag>` nach PKG-04); behebe fehlende oder verwaiste Teile. Führe `python scripts/check_budget.py` aus (Umfang des Skills, je Punkt und der Beschreibung im Kopf); bei einem Befund kürzt du den Skill, ein Budget in `scripts/budgets.yaml` hebst du nur mit Zustimmung des Projektleiters an.
7. **Vorlage und Bestätigung.** Zeige dem Projektleiter: geänderte Dateien (Pfade im Plugin-Repo), Versionsnummer, Changelog-Eintrag, Zusammenfassung des Pull Requests. Hole die ausdrückliche Zustimmung zum Anlegen ein; ohne sie wird nichts nach außen gesendet.
8. **Pull Request anlegen.** Zweig im Plugin-Repo, Commit, Pull Request mit erhöhter Versionsnummer über die GitHub CLI; Beschreibung nach den Vorgaben des Plugin-Repos. Kein Merge, kein Release-Tag: den Merge bestätigt ein Mensch.
9. **Projektkopie entfernen.** Erst nach dem Merge und nachdem das Plugin im Projekt aktualisiert wurde (du erkennst den Merge nicht selbst, sondern fragst den Projektleiter) entfernst du die Projektkopie `.claude/skills/tech-<name>/`; der Plugin-Skill ersetzt sie. Vor dem Löschen eine ausdrückliche Rückfrage unter Nennung der Pfade. Bis dahin bleibt die Projektkopie bestehen.
10. **Abschluss.** Abschlussbericht: Adresse des Pull Requests, Version, Stand der Entfernung der Projektkopie; dann Folge-Befehle.

Rückfragen und Freigaben: Reife (1), Änderungen am Skill (2), Ort der Arbeitskopie (3), Anlegen des Pull Requests (7), Entfernen der Projektkopie (9).

## Ergebnisse

* Pull Request im Plugin-Repo: Skill, Spezifikation, Dokumentation, `plugin/CHANGELOG.md`, erhöhte Version.
* Nach Merge und Bestätigung: Projektkopie entfernt.

## Grenzen

* Keine Secrets, keine echten Personendaten, keine Projekt- oder Organisationsinhalte im Pull Request.
* Änderungsweg: erst `spec/`, dann `plugin/`, `docs/`, `plugin/CHANGELOG.md`; eine Version und ein Änderungsprotokoll für alles.

## Folge-Befehle

* `/apptrellis:sync` - neue Fassung des Plugins abgleichen
* `/apptrellis:status` - Stand abrufen
