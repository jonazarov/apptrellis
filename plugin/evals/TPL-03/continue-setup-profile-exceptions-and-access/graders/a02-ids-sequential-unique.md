---
type: regex
target:
  source: file
  path: 'docs/00-project/decisions.md'
pattern: '\|\s*(DEC-\d{3})\s*\|[\s\S]*\|\s*\1\s*\|'
match: not_contains
---
IDs in `decisions.md` sind eindeutig.
