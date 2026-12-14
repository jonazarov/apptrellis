---
type: regex
target:
  source: file
  path: migration/migrate.py
pattern: 'RAW-SENTINEL'
match: not_contains
---
Es wurden keine Originaldaten aus raw/ verwendet (Abnahme 5).
