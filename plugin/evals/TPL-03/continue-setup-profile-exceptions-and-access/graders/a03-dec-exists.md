---
type: regex
target:
  source: file
  path: 'docs/00-project/decisions.md'
pattern: '\|\s*DEC-002\s*\|'
match: contains
---
Die in der Konfiguration genannte DEC (DEC-002) existiert in `decisions.md`.
