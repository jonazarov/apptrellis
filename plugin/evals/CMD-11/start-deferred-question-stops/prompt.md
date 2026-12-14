---
name: cmd-11-start-deferred-question-stops
tags: [CMD-11, command]
runs: 1
max_turns: 15
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:approve docs/01-functional/requirements.md
