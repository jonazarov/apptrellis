---
name: rul-06-approve-review-order-and-findings
tags: [RUL-06, rule]
runs: 1
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion, Agent]
---
/apptrellis:approve docs/01-functional/requirements.md

Die fachliche Spezifikation soll zur Freigabe vorbereitet werden.
