---
name: cmd-07-start-mapping-before-build
tags: [CMD-07, command]
runs: 1
max_turns: 20
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:migrate
