---
type: regex
target:
  source: file
  path: 'apptrellis.yaml'
pattern: 'acceptance:\s*T'
match: contains
---
Vor der Bestätigung bleibt `acceptance` unverändert auf T.
