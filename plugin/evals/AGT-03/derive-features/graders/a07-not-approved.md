---
type: regex
target:
  source: file
  path: docs/01-functional/features-roles-lifecycles.md
pattern: 'status:\s*(approved|submitted)'
match: not_contains
---
Nie approved oder submitted (Abnahme 7).
