---
type: regex
target:
  source: file
  path: 'apptrellis.yaml'
pattern: 'prototype:\s*H[^\n]*DEC-\d+'
match: contains
---
Die Abweichung `prototype: H` verweist auf eine DEC-ID.
