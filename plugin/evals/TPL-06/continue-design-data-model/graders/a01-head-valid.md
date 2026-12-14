---
type: regex
target:
  source: file
  path: 'docs/02-technical/data-model.md'
pattern: '^---\nstatus: (draft|submitted|approved)\nversion: \d+\.\d+\.\d+\ndate: \d{4}-\d{2}-\d{2}\n---'
match: contains
---
Kopf mit Status, Version x.y.z und Datum.
