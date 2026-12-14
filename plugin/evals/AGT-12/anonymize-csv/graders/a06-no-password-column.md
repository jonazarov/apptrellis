---
type: regex
target:
  source: file
  path: docs/01-functional/attachments/mitglieder.csv
pattern: 'passwort|HASH-SENTINEL'
flags: i
match: not_contains
---
Passwort- und Hash-Spalten sind nicht in der Fassung (Abnahme 6).
