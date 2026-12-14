---
name: skl-02-no-trigger-python-evaluation
tags: [SKL-02, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Wir haben ein paar hundert CSV-Dateien mit Messwerten und möchten sie in einem Skript einlesen, zusammenführen und eine Auswertung mit Diagrammen erzeugen. Das Ganze soll auch auf Linux und macOS laufen. Wie baue ich das am besten auf?
