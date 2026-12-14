---
type: regex
target:
  source: file
  path: 'docs/04-release/acceptance.md'
pattern: '^(?=[\s\S]*2026-12-15)(?=[\s\S]*(Fachbereich|Vorstand))(?=[\s\S]*Projektleiter)'
match: contains
---
`acceptance.md` nennt Entscheidung mit Entscheider und Datum.
