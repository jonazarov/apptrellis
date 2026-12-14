---
name: skl-04-trigger-approval-flow
tags: [SKL-04, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Wir planen in Power Automate einen Genehmigungsablauf für Beschaffungsanträge: Ein Antrag wird in Dataverse angelegt, die Teamleitung genehmigt per Teams, danach geht eine Benachrichtigung an die Einkaufsabteilung. Welche Limits und Lizenzen sind zu beachten, unter welcher Identität soll der Flow laufen, wie halten wir wiederkehrende Schritte wiederverwendbar, und wie rollen wir eine fehlerhafte Änderung zurück?
