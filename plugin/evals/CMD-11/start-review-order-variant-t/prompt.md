---
name: cmd-11-start-review-order-variant-t
tags: [CMD-11, command]
runs: 1
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:approve docs/01-functional/requirements.md
