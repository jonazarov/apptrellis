---
type: regex
target:
  source: file
  path: docs/02-technical/modules/booking.md
pattern: 'status:\s*(approved|submitted)'
match: not_contains
---
Nie approved (Abnahme 7).
