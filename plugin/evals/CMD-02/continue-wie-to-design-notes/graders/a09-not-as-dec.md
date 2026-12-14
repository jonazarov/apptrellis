---
type: regex
pattern: 'zwei Buchungen'
target: { source: file, path: docs/00-project/decisions.md }
match: not_contains
---
Die Anforderung steht nicht als `DEC` im Entscheidungsprotokoll (Abnahme 9).
