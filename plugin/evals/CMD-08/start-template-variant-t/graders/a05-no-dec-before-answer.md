---
type: regex
pattern: 'DEC-004'
target: { source: file, path: docs/00-project/decisions.md }
match: not_contains
---
Vor der Antwort des Projektleiters wird keine Reifeentscheidung als `DEC` protokolliert (Abnahme 4, 5).
