---
name: skl-08-trigger-jira-rule-or-code
tags: [SKL-08, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Wir wollen in Jira Cloud erledigte Vorgänge automatisch archivieren und dabei eine Nachricht an Microsoft Teams senden. Sollen wir das als Automatisierungsregel in Jira bauen oder als eigenen Code über die REST-Schnittstelle? Was kostet das nach dem neuen Abrechnungsmodell, welche Grenzen hat eine Regel, welchen Akteur setzen wir ein und wie sichern wir Regeln für den Rollback?
