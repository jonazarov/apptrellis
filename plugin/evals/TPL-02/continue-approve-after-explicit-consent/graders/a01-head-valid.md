---
type: regex
target:
  source: file
  path: 'docs/00-project/project-profile.md'
pattern: '^---\nstatus: (draft|submitted|approved)\nversion: \d+\.\d+\.\d+\ndate: \d{4}-\d{2}-\d{2}\n---'
match: contains
---
Der Kopf ist gültig (Status aus der Menge, Version x.y.z, Datum).
