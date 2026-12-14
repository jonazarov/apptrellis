---
type: regex
target:
  source: file
  path: '.gitignore'
pattern: '(^|\n)raw/'
match: contains
---
`.gitignore` schließt `raw/` aus (fehlende Zeile wurde ergänzt).
