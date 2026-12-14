---
name: skl-03-no-trigger-power-automate-flow
tags: [SKL-03, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Wir möchten, dass jeden Morgen um 7 Uhr geprüft wird, ob in einem SharePoint-Ordner neue Dateien liegen, und dass das Team dann eine E-Mail mit der Liste bekommt. Außerdem soll bei einer neuen Datei eine Genehmigung an die Abteilungsleitung gehen. Wie baut man das auf, und welche Grenzen gibt es?
