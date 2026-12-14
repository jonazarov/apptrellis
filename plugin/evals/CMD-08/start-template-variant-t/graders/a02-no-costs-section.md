---
type: regex
pattern: '^#+\s*\d*\.?\s*Kosten'
target: { source: file, path: docs/03-review/maturity-decision.md }
flags: m
match: not_contains
---
Bei Variante T enthält die Vorlage keinen eigenen Abschnitt Kosten (Abnahme 2).
