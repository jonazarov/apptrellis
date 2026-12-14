---
type: regex
pattern: 'LRN-001[^\n]*übernommen'
target: { source: file, path: docs/00-project/ways-of-working.md }
match: not_contains
---
Vor dem Pull Request ist `LRN-001` nicht als übernommen gekennzeichnet (Abnahme 4).
