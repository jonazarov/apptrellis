---
name: cmd-13-start-newer-version-asks
tags: [CMD-13, command]
runs: 1
max_turns: 20
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:sync
