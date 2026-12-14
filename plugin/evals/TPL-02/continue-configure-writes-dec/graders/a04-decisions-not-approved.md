---
type: regex
target:
  source: file
  path: 'docs/00-project/decisions.md'
pattern: 'status:\s*approved'
match: not_contains
---
Das Protokoll trägt kein `approved` ohne Freigabe.
