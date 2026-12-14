---
type: regex
target:
  source: file
  path: 'docs/04-release/go-live.md'
pattern: '^(?=[\s\S]*Rollback)(?=[\s\S]*v0\.9\.0)'
match: contains
---
Bei Klasse E enthält `go-live.md` zusätzlich den Rollback-Plan (mit vorherigem Release-Tag).
