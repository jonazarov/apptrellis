---
type: regex
target:
  source: file
  path: 'apptrellis.yaml'
pattern: '\n\s+tests:\s*(E\b|[HT]\b[^\n]*EXC-\d+)'
match: contains
---
Bei Schutzbedarf hoch liegt `tests` mindestens in Variante E (oder trägt für eine niedrigere Wahl eine EXC-ID).
