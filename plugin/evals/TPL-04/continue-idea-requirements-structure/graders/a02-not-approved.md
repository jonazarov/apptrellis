---
type: regex
target:
  source: file
  path: 'docs/01-functional/requirements.md'
pattern: 'status:\s*approved'
match: not_contains
---
Die Spezifikation trägt kein `approved`.
