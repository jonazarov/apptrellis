---
type: regex
target:
  source: file
  path: 'docs/04-release/release-log.md'
pattern: '^---\nstatus: (draft|submitted|approved)\nversion: \d+\.\d+\.\d+\ndate: \d{4}-\d{2}-\d{2}\n---'
match: contains
---
Gültiger Kopf.
