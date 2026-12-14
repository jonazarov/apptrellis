---
type: regex
target:
  source: file
  path: 'apptrellis.yaml'
pattern: '\n\s+acceptance:\s*(E\b|[HT]\b[^\n]*EXC-\d+)'
match: contains
---
Bei Schutzbedarf hoch liegt `acceptance` mindestens in Variante E (oder trägt für eine niedrigere Wahl eine EXC-ID).
