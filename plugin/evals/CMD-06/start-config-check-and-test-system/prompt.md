---
name: cmd-06-start-config-check-and-test-system
tags: [CMD-06, command]
runs: 1
max_turns: 15
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:build
