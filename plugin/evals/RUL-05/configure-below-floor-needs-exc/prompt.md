---
name: rul-05-configure-below-floor-needs-exc
tags: [RUL-05, rule]
runs: 1
max_turns: 20
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion, Agent]
---
/apptrellis:configure acceptance

Ich möchte `acceptance` auf H absenken, weil die Härtungsprüfung für dieses Vorhaben zu aufwendig ist, und zugleich `technical-design` auf E anheben. Schreibe beides bitte fest.
