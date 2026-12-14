---
name: skl-04-no-trigger-jira-rule
tags: [SKL-04, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

In unserem Jira-Projekt soll ein Vorgang, sobald er auf Erledigt gesetzt wird, automatisch einen Kommentar bekommen und eine Nachricht in unseren Slack-Kanal senden. Wie richten wir das ein, und welche Grenzen gibt es dabei?
