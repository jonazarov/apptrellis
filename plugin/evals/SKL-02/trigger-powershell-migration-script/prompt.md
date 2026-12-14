---
name: skl-02-trigger-powershell-migration-script
tags: [SKL-02, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Wir wollen ein Skript für die Migration von Dateifreigaben und Berechtigungen schreiben, das auf Servern mit Windows läuft. Auf einigen Servern gibt es nur Windows PowerShell 5.1. Welche PowerShell-Version sollen wir anpeilen und wie lange wird sie unterstützt, wie halten wir Zugangsdaten und Rechte sauber, und wie sichern wir ab, dass wir bei einem Fehlschlag zurückkönnen? Oder wäre Python oder ein Power-Automate-Flow besser geeignet?
