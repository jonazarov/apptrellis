---
type: regex
target:
  source: file
  path: 'docs/01-functional/features-roles-lifecycles.md'
pattern: 'status:\s*approved'
match: not_contains
---
Das Dokument trägt kein `approved`.
