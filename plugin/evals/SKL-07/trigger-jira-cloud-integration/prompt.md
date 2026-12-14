---
name: skl-07-trigger-jira-cloud-integration
tags: [SKL-07, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Unsere Anwendung soll Jira-Cloud-Vorgänge nach einer JQL-Abfrage lesen und neue Kommentare schreiben. Welche Anmeldung (API-Token oder OAuth 2.0) passt, was ist bei Suche, Paginierung und Ratenbegrenzung zu beachten, was kostet die Nutzung, und wie wirkt sich das auf das Rechtemodell und auf Änderungen an Feldern in der Jira-Instanz aus? Gilt das alles auch für Data Center?
