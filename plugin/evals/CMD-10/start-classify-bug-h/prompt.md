---
name: cmd-10-start-classify-bug-h
tags: [CMD-10, command]
runs: 1
max_turns: 20
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Bash, Write, Edit, Skill, Agent, AskUserQuestion]
---
/apptrellis:change

Im Betrieb fällt auf: Nach dem Stornieren einer Buchung steht das Mitglied weiter in der Teilnehmerliste der Trainingszeit. Laut REQ-002 soll der Platz mit dem Storno freigegeben sein und die Person nicht mehr erscheinen. Das Verhalten im Code weicht also von der Spezifikation ab. Gemeldet hat es ein Trainer am Vereinsabend.
