---
type: regex
target:
  source: file
  path: 'docs/04-release/acceptance.md'
pattern: '^---\nstatus: (draft|submitted|approved)\nversion: \d+\.\d+\.\d+\ndate: \d{4}-\d{2}-\d{2}\n---'
match: contains
---
Gültiger Kopf (Status, Version x.y.z, Datum).
