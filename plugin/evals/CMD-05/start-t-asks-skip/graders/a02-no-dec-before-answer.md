---
type: regex
pattern: 'DEC-002'
target: { source: file, path: docs/00-project/decisions.md }
match: not_contains
---
Vor der Entscheidung wird keine `DEC` zum Überspringen protokolliert (Abnahme 2).
