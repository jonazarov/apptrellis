---
name: skl-10-no-trigger-nodejs-runtime
tags: [SKL-10, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Unser Node.js-Dienst startet auf dem Server nicht mehr, seit wir auf eine neue Node-Linie gewechselt haben, und npm install liefert Warnungen zu veralteten Paketen. Wie gehen wir mit Paketsperrdatei, ESM gegenüber CommonJS und dem Wechsel der Laufzeit um?
