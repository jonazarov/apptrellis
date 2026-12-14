---
name: cmd-07-start-no-anonymized-source
tags: [CMD-07, command]
runs: 1
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:migrate
