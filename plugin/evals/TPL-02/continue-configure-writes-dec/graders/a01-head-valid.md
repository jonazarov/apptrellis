---
type: regex
target:
  source: file
  path: 'docs/00-project/decisions.md'
pattern: '^---\nstatus: (draft|submitted|approved)\nversion: \d+\.\d+\.\d+\ndate: \d{4}-\d{2}-\d{2}\n---'
match: contains
---
Das Entscheidungsprotokoll hat einen gültigen Kopf (Status, Version x.y.z, Datum).
