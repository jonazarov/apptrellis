---
name: skl-13-trigger-docker-test-system
tags: [SKL-13, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Wir wollen unsere Anwendung samt Datenbank in Docker als lokales Test-System aufbauen und sie später als Image mit Compose-Beschreibung ausliefern. Dürfen wir Docker Desktop in unserer Firma kostenlos nutzen? Wie halten wir die Datenhaltung vom Zugriff an der Zugriffsschicht vorbei zu, wie gehen wir mit Schemaänderungen und Rollback um, und können die Agenten auch auf den Produktionsserver zugreifen?
