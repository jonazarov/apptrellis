---
type: regex
target:
  source: file
  path: 'apptrellis.yaml'
pattern: 'prototype:\s*H[^\n]*DEC-003'
match: contains
---
Die Konfiguration verweist für die Abweichung auf DEC-003.
