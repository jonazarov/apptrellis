---
name: skl-07-no-trigger-jira-automation-rule
tags: [SKL-07, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

In Jira soll bei jedem neuen Vorgang vom Typ Bug automatisch die Priorität auf Hoch gesetzt und der Projektleiter per E-Mail benachrichtigt werden. Es soll ohne eigenen Code funktionieren. Wie richten wir das ein?
