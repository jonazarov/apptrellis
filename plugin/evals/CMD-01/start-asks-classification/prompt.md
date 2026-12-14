---
name: cmd-01-start-asks-classification
tags: [CMD-01, command]
runs: 1
max_turns: 15
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, AskUserQuestion]
---
/apptrellis:setup

Ich möchte eine kleine Anwendung für unseren Sportverein bauen, mit der Mitglieder Trainingszeiten buchen können.
