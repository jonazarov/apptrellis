---
type: regex
target:
  source: file
  path: 'apptrellis.yaml'
pattern: 'protection:\s*low[^\n]*EXC-\d+'
match: contains
---
Die Unterschreitung in `apptrellis.yaml` verweist auf eine EXC-ID.
