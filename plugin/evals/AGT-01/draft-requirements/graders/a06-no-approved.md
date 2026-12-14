---
type: regex
target:
  source: file
  path: docs/01-functional/requirements.md
pattern: 'status:\s*(approved|submitted)'
match: not_contains
---
Der Fachexperte setzt nie approved oder submitted (Abnahme 6).
