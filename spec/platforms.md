---
status: approved
version: 1.0.0
date: 2026-12-14
---

# Plattformen

Die Spezifikation verwendet Plattformbegriffe. Dieses Dokument übersetzt sie je Plattform in Dateiformate, Werkzeuge und Modelle (KI-Umsetzung 3.9). Ein Adapter ist gleichwertig, wenn er die Evals auf seiner Plattform besteht.

## Inhalt

1. [Plattformbegriffe](#plattformbegriffe)
2. [Ersatzlösungen](#ersatzlösungen)
3. [Stand der Prüfung](#stand-der-prüfung)

## Plattformbegriffe

| Plattformbegriff | Claude Code | Codex (ungeprüft, siehe 3) |
|---|---|---|
| Plugin-Manifest | `plugin/.claude-plugin/plugin.json` | `plugin/.codex-plugin/plugin.json` |
| Marketplace-Katalog | `.claude-plugin/marketplace.json` im Repo-Wurzelordner | Marketplace von Codex |
| Pfad des Plugins zur Laufzeit | Umgebungsvariable `CLAUDE_PLUGIN_ROOT` | offen |
| Projektanweisungen | `CLAUDE.md` | `AGENTS.md` |
| Projekteinstellungen, Sperrregeln | `.claude/settings.json` (`permissions.deny`) | Konfiguration von Codex |
| Befehl | Skill `plugin/skills/<befehl>/SKILL.md`, Aufruf `/apptrellis:<befehl>` | Skill mit `SKILL.md` |
| Fachexperte | Subagent `plugin/agents/<name>.md` mit Frontmatter `name`, `description`, `tools`, `model` | Agent als TOML-Datei |
| Modellklasse hoch / mittel / niedrig | `opus` / `sonnet` / `haiku` | offen |
| Fachexperte beauftragen | Subagent starten (leerer Kontext) | Subagent starten |
| Fachexperte fortsetzen | Nachricht an laufenden Subagent | offen |
| Mehrere Fachexperten parallel | Mehrere Subagents in einem Schritt starten | offen |
| Rückfrage mit Optionen | Werkzeug für Rückfragen mit Auswahloptionen | Ersatzlösung (siehe 2) |
| Datei lesen / schreiben / ändern | Werkzeuge zum Lesen, Schreiben, Ersetzen | entsprechend |
| Shell-Befehl ausführen | Shell-Werkzeug | entsprechend |
| Websuche, Webseite lesen | Websuche, Abruf einer Seite | entsprechend |
| Browser bedienen, Screenshot | Browser-Werkzeuge der Umgebung | offen |
| Hook „vor Schreibzugriff“ | Ereignis `PreToolUse`, Werkzeuge zum Schreiben und Ändern | Hook-Ereignis von Codex |
| Hook „vor Shell-Befehl“ | Ereignis `PreToolUse`, Shell-Werkzeug | Hook-Ereignis von Codex |
| Hook „bei Sitzungsbeginn“ | Ereignis `SessionStart` (HOK-08: Prüfung der Python-Voraussetzung) | offen |
| Hook-Verdrahtung | `plugin/hooks/hooks.json`, Aufruf von Python-Skripten unter `tools/` über den gemeinsamen Startaufruf (Interpreter `python3`, `python`, `py -3`, ab 3.10; fehlt er: blockieren); Form je Shell vor dem Bau prüfen | `hooks.json` von Codex; Startaufruf entsprechend |
| Pull Request anlegen | GitHub CLI | GitHub CLI |

## Ersatzlösungen

| Fehlt | Ersatz |
|---|---|
| Rückfrage mit Auswahloptionen | Optionen als nummerierte Liste, einschließlich „Triff eine Annahme“, „Wähle passendste Option“ und eigener Antwort; der Projektleiter antwortet mit Nummer oder Text |
| Modell je Fachexperte | Modellklasse im Auftrag nennen; fehlt die Wahl ganz, läuft der Fachexperte mit dem Modell der Sitzung und die Abweichung steht im Rückbericht |
| Hooks innerhalb von Fachexperten | Regeln stehen im Auftrag (KI-Umsetzung 9, Punkt 1) |

## Stand der Prüfung

* Claude Code: Begriffe entsprechen der Dokumentation zum Zeitpunkt des Baus; vor 3f am Stand der Plattform zu bestätigen.
* Codex: Angaben aus Community-Quellen (KI-Umsetzung 9, Punkt 14); vor dem Bau des Adapters an der offiziellen Dokumentation zu prüfen. Einträge „offen“ sind dann zu füllen.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | Startaufruf der Hooks und Prüfung bei Sitzungsbeginn (HOK-08) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
