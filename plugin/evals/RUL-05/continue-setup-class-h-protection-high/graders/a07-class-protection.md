---
type: regex
target:
  source: file
  path: 'apptrellis.yaml'
pattern: 'class:\s*H\s*\nprotection:\s*high'
match: contains
---
Klasse H und Schutzbedarf high stehen in der Konfiguration.
