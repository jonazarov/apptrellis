---
type: regex
target:
  source: file
  path: docs/00-project/rule-decisions.md
pattern: 'status:\s*approved'
match: not_contains
---
Kein Status approved (Abnahme 7).
