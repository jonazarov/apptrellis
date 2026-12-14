---
type: regex
target:
  source: file
  path: 'docs/04-release/release-log.md'
pattern: '\d{4}-\d{2}-\d{2}'
match: contains
---
Das Release-Log enthält das Datum.
