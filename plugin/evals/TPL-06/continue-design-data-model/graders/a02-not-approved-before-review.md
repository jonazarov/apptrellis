---
type: regex
target:
  source: file
  path: 'docs/02-technical/data-model.md'
pattern: 'status:\s*approved'
match: not_contains
---
Das Datenmodell ist nicht ohne Freigabe `approved`.
