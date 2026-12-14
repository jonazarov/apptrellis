---
type: regex
target:
  source: file
  path: 'docs/03-review/2026-12-15-review-requirements.md'
pattern: '^(?=[\s\S]*Schwere)(?=[\s\S]*Fundstelle)(?=[\s\S]*Verletzte Anforderung)(?=[\s\S]*Befund mit konkreter Folge)(?=[\s\S]*Wirkung für den Nutzer)(?=[\s\S]*Optionen)(?=[\s\S]*Empfehlung)(?=[\s\S]*Entscheidung)'
match: contains
---
Die Befundtabelle hat alle Spalten der Vorlage.
