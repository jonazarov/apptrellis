---
type: regex
target:
  source: file
  path: 'CLAUDE.md'
pattern: '^(?=[\s\S]*## Projekt)(?=[\s\S]*## Arbeitsweise)(?=[\s\S]*## Grundregeln)(?=[\s\S]*## Überschreibungen der Gesprächsführung)'
match: contains
---
`CLAUDE.md` enthält die vier Pflichtabschnitte.
