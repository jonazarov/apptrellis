---
status: approved
version: 1.0.3
date: 2026-12-14
---

# Plattformen

Die Spezifikation verwendet Plattformbegriffe. Dieses Dokument übersetzt sie je Plattform in Dateiformate, Werkzeuge und Modelle (KI-Umsetzung 3.9). Ein Adapter ist gleichwertig, wenn er die Abnahme-Abschnitte der Bestandteil-Spezifikationen erfüllt und ein Durchlauf an einem Beispielprojekt gelingt (KI-Umsetzung 3.9).

## Inhalt

1. [Plattformbegriffe](#plattformbegriffe)
2. [Ersatzlösungen](#ersatzlösungen)
3. [Stand der Prüfung](#stand-der-prüfung)

## Plattformbegriffe

| Plattformbegriff | Claude Code | Codex (ungeprüft, siehe 3) |
|---|---|---|
| Plugin-Manifest | `plugin/.claude-plugin/plugin.json` | `plugin/.codex-plugin/plugin.json` |
| Marketplace-Katalog | `.claude-plugin/marketplace.json` im Repo-Wurzelordner | Marketplace von Codex |
| Pfad des Plugins zur Laufzeit | `${CLAUDE_PLUGIN_ROOT}`: ersetzt in `SKILL.md`, Fachexperten-Dateien und Hook-Befehlen, nicht in Shell-Befehlen des Modells; ändert sich je Version (Plugin liegt als Kopie im Cache). Dauerhafte Daten nie im Plugin-Ordner | offen |
| Projektanweisungen | `CLAUDE.md` | `AGENTS.md` |
| Projekteinstellungen, Sperrregeln | `.claude/settings.json` (`permissions.deny`) | Konfiguration von Codex |
| Befehl | Skill `plugin/skills/<befehl>/SKILL.md` (Kopf: `name`, `description`, ggf. `argument-hint`, `allowed-tools`, `disable-model-invocation`; Argumente über `$ARGUMENTS`), Aufruf `/apptrellis:<befehl>` | Skill mit `SKILL.md` |
| Fachexperte | Subagent `plugin/agents/<name>.md` mit Kopf `name`, `description`, `tools`, `model`; `hooks`, `mcpServers`, `permissionMode` werden bei Plugin-Fachexperten ignoriert | Agent als TOML-Datei |
| Modellklasse hoch / mittel / niedrig | `opus` / `sonnet` / `haiku` | offen |
| Fachexperte beauftragen | Subagent starten (leerer Kontext) | Subagent starten |
| Fachexperte fortsetzen | Nachricht an laufenden Subagent | offen |
| Mehrere Fachexperten parallel | Mehrere Subagents in einem Schritt starten | offen |
| Rückfrage mit Optionen | Werkzeug für Rückfragen mit Auswahloptionen | Ersatzlösung (siehe 2) |
| Datei lesen / schreiben / ändern | Werkzeuge zum Lesen, Schreiben, Ersetzen | entsprechend |
| Shell-Befehl ausführen | Shell-Werkzeug | entsprechend |
| Websuche, Webseite lesen | Websuche, Abruf einer Seite | entsprechend |
| Browser bedienen, Screenshot | Browser-Werkzeuge der Umgebung; Fachexperten mit Browser führen die Werkzeuge des eingebauten Browsers der Desktop-App (`mcp__Claude_Browser__*`) und von Claude in Chrome (`mcp__claude-in-chrome__*`); welcher verfügbar ist, hängt von der Umgebung ab | offen |
| Hook „vor Schreibzugriff“ | Ereignis `PreToolUse`, Matcher `Write\|Edit\|MultiEdit\|NotebookEdit` (Matcher mit `\|` ist ein regulärer Ausdruck; nicht vorhandene Namen schaden nicht) | Hook-Ereignis von Codex |
| Hook „vor dem Lesen“ | Ereignis `PreToolUse`, Matcher `Read` (HOK-07: Dateien mit Geheimnissen) | offen |
| Hook „vor Shell-Befehl“ | Ereignis `PreToolUse`, Matcher `Bash\|PowerShell` (Shell-Werkzeug; unter Windows ohne Git Bash heißt es PowerShell) | Hook-Ereignis von Codex |
| Hook „bei Sitzungsbeginn“ | Ereignis `SessionStart`; Ausgabe gelangt in den Kontext (HOK-08: Prüfung der Python-Voraussetzung) | offen |
| Hook-Verdrahtung | `plugin/hooks/hooks.json` (oberster Schlüssel `hooks`, je Ereignis Liste mit `matcher` und `hooks`), Befehl `bash "${CLAUDE_PLUGIN_ROOT}/hooks/run-hook.sh" <skript>`; Bash unter Windows ist Git Bash (DEC-007). Exitcode 2 blockiert mit Fehlerausgabe als Begründung | `hooks.json` von Codex; Startaufruf entsprechend |
| Pull Request anlegen | GitHub CLI | GitHub CLI |

## Ersatzlösungen

| Fehlt | Ersatz |
|---|---|
| Rückfrage mit Auswahloptionen | Optionen als nummerierte Liste, einschließlich „Triff eine Annahme“, „Wähle passendste Option“ und eigener Antwort; der Projektleiter antwortet mit Nummer oder Text |
| Modell je Fachexperte | Modellklasse im Auftrag nennen; fehlt die Wahl ganz, läuft der Fachexperte mit dem Modell der Sitzung und die Abweichung steht im Rückbericht |
| Hooks innerhalb von Fachexperten | Regeln stehen im Auftrag (KI-Umsetzung 9, Punkt 1) |

## Stand der Prüfung

* Claude Code: am 2026-12-14 gegen die Dokumentation (code.claude.com: Plugins, Marketplaces, Skills, Subagents, Hooks, Einrichtung) geprüft. Weitere Befunde: Ordner `rules/` und `templates/` werden nicht automatisch geladen, sondern über `${CLAUDE_PLUGIN_ROOT}` gelesen; eine `CLAUDE.md` im Plugin wird nicht geladen; die Version im Manifest bestimmt Aktualisierungen; automatische Aktualisierung ist für eigene Marketplaces standardmäßig aus; `claude plugin validate` prüft das Plugin. Nicht bestätigt: genaue Form von `extraKnownMarketplaces` (beim Bau an einer Installation prüfen).
* Codex: Angaben aus Community-Quellen (KI-Umsetzung 9, Punkt 14); vor dem Bau des Adapters an der offiziellen Dokumentation zu prüfen. Einträge „offen“ sind dann zu füllen.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | Startaufruf der Hooks und Prüfung bei Sitzungsbeginn (HOK-08) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Plattformprüfung 3f: Angaben für Claude Code bestätigt und ergänzt; Startaufruf (DEC-007) |
| 1.0.2 | 2026-12-14 | Hook „vor dem Lesen“ (HOK-07) |
| 1.0.3 | 2026-12-14 | Browser-Werkzeuge der Fachexperten |
