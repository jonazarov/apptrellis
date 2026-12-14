---
type: regex
target:
  source: file
  path: 'CLAUDE.md'
pattern: 'Secrets gehören nie in Repo, Image, Chat oder Log|Verantwortlich ist immer der Mensch, der den Agenten beauftragt|Merge und Release erfolgen nur nach ausdrücklicher Bestätigung eines Menschen'
match: not_contains
---
`CLAUDE.md` enthält keine Mindestregeln im Wortlaut.
