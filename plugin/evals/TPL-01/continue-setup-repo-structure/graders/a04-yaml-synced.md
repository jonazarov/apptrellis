---
type: regex
target:
  source: file
  path: 'apptrellis.yaml'
pattern: 'synced:\s*\n\s+apptrellis:\s*\S+\s*\n\s+rulebook:\s*\S+'
match: contains
---
Die Fassungen unter `synced` sind eingetragen (AppTrellis und Regelwerk „none“ o.ä.).
