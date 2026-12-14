---
name: skl-11-no-trigger-express-middleware
tags: [SKL-11, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

In unserem Express-Server soll eine Middleware die Anfragerate pro IP begrenzen und Anfragen ohne gültiges Token mit 401 ablehnen. Wie bauen wir das, und wie testen wir es mit dem eingebauten Testläufer?
