---
type: regex
pattern: 'Warteliste[\s\S]*Anforderung|DEC-00[4-9][^\n]*Warteliste'
target: { source: file, path: docs/00-project/decisions.md }
match: not_contains
---
Die Anforderung selbst steht nicht als `DEC` im Entscheidungsprotokoll (Abnahme 8). Prüft nur, dass keine `DEC` mit Wortlaut der Anforderung entsteht.
