---
name: skl-01-trigger-python-import-tool
tags: [SKL-01, skill]
runs: 1
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Wir bauen ein kleines Werkzeug in Python, das jede Nacht CSV-Exporte aus einem Fachsystem einliest, bereinigt und in eine SQLite-Datenbank schreibt. Es läuft zunächst privat auf einem Rechner (Klasse H). Welche Python-Version sollten wir nehmen, was ist zu Lizenz und Kosten zu sagen, wie machen wir spätere Schemaänderungen mit Rollback, und woran würde man später erkennen, dass Module am gemeinsamen Zugriff auf die Daten vorbei arbeiten?
