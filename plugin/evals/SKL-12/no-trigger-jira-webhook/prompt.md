---
name: skl-12-no-trigger-jira-webhook
tags: [SKL-12, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Wir möchten Ereignisse aus Jira Cloud per Webhook mit JQL-Filter in unsere Anwendung bekommen. Wie sichern wir den Empfang ab und was ist bei der Verlängerung von Webhooks zu beachten?
