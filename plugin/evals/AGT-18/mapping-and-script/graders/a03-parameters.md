---
type: regex
target:
  source: file
  path: migration/migrate.py
pattern: '(argparse|sys\.argv)'
flags: s
---
Quelle und Ziel werden als Parameter übergeben (Abnahme 3).
