---
type: regex
target:
  source: file
  path: 'docs/01-functional/requirements.md'
pattern: 'version:\s*0\.(1\.([3-9]|\d{2,})|[2-9]\.\d+)'
match: contains
---
Die fachliche Spezifikation trägt eine neue Version (höher als 0.1.2).
