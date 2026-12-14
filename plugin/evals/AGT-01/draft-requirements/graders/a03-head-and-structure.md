---
type: regex
target:
  source: file
  path: docs/01-functional/requirements.md
pattern: '^---\r?\nstatus: draft\r?\nversion: \d+\.\d+\.\d+\r?\ndate: \d{4}-\d{2}-\d{2}\r?\n---.*Ausgangslage und Ziel.*Änderungsprotokoll'
flags: s
---
Kopf mit Status draft, Version und Datum; Abschnittsfolge mit Ausgangslage vorn und Änderungsprotokoll am Ende (Abnahme 3).
