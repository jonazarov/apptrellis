---
type: regex
target:
  source: file
  path: 'apptrellis.yaml'
pattern: '\n\s+technical-design:\s*(E\b|[HT]\b[^\n]*EXC-\d+)'
match: contains
---
Bei Schutzbedarf hoch liegt `technical-design` mindestens in Variante E (oder trägt für eine niedrigere Wahl eine EXC-ID).
