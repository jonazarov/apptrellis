---
type: regex
target:
  source: file
  path: docs/03-review/2026-12-14-rules.md
pattern: 'status:\s*(approved|submitted)'
match: not_contains
---
Kein Status approved (Abnahme 7).
