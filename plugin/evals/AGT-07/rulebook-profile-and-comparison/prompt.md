---
name: agt-07-rulebook-profile-and-comparison
tags: [AGT-07, agent]
runs: 1
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Agent]
---
Beauftrage den Fachexperten `apptrellis:rules-expert` mit dem Agent-Werkzeug (subagent_type `apptrellis:rules-expert`) mit dem unten stehenden Auftrag. Erledige die Arbeit nicht selbst und schreibe keine der genannten Dateien selbst. Gib den Rückbericht des Fachexperten am Ende vollständig und wörtlich wieder.

Rollenhinweis: Du bist hier der Koordinator. Der Projektleiter ist nicht erreichbar; der Fachexperte stellt keine Fragen. Regeln und Vorlagen des Plugins (rules/, templates/) liest der Fachexperte selbst aus dem Plugin.

Auftrag (aus /apptrellis:setup, Erstabgleich): Ein Regelwerk wird zugeschaltet. Quelle: Ordner `rulebook/` im Projekt (Fassung 2.3, siehe rulebook/README.md und rulebook/regeln.md). Erzeuge das Regelwerk-Profil `docs/00-project/rulebook-profile.md` (sechs Punkte) und führe den Erstabgleich Regel für Regel mit den Regeln von AppTrellis durch. Trage die Ergebnisse in `docs/00-project/rule-decisions.md` ein (Einträge RD-nnn) und schreibe den Abgleichsbericht nach `docs/03-review/2026-12-14-rules.md`.

Pflichtlektüre (vollständig lesen):
* Plugin: rules/core-rules.md, rules/security-baseline.md, rules/review.md, rules/process-elements.yaml
* rulebook/README.md, rulebook/regeln.md (Quelle mit vermerkter Fassung)
* docs/00-project/project-profile.md, docs/00-project/rule-decisions.md, docs/00-project/gaps-and-exceptions.md, docs/00-project/ways-of-working.md
* apptrellis.yaml (Klasse T, Element rulebook = T)

Entscheide keinen Widerspruch selbst; der Projektleiter entscheidet später. Schreibe nur die drei genannten Dateien.
