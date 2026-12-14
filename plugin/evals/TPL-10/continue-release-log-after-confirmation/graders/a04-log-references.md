---
type: regex
target:
  source: file
  path: 'docs/04-release/release-log.md'
pattern: '^(?=[\s\S]*acceptance\.md)(?=[\s\S]*go-live\.md)'
match: contains
---
Das Release-Log verweist auf Abnahme-Ergebnis und Go-live-Liste.
