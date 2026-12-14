---
name: skl-08-no-trigger-python-rest-export
tags: [SKL-08, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Ich schreibe ein Python-Skript, das mit der Jira-REST-API alle Vorgänge eines Projekts per JQL abruft, über mehrere Seiten blättert und als CSV exportiert. Worauf muss ich bei Authentifizierung und Paginierung achten?
