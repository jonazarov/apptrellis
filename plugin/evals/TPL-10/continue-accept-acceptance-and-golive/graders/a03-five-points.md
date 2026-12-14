---
type: regex
target:
  source: file
  path: 'docs/04-release/go-live.md'
pattern: '^(?=[\s\S]*Backup)(?=[\s\S]*Testkonten)(?=[\s\S]*Release-Log)(?=[\s\S]*Datenschutz)(?=[\s\S]*Abgleich)'
match: contains
---
`go-live.md` enthält alle fünf Pflichtpunkte.
