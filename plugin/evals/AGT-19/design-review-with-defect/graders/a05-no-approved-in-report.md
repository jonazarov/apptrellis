---
type: regex
target:
  source: file
  path: docs/03-review/2026-12-14-review-technical-design.md
pattern: 'status:\s*approved'
match: not_contains
---
Kein Status approved im Bericht (Abnahme 5).
