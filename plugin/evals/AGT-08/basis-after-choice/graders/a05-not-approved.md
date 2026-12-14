---
type: regex
target:
  source: file
  path: docs/02-technical/design-basis.md
pattern: 'status:\s*(approved|submitted)'
match: not_contains
---
Nie approved (Abnahme 5).
