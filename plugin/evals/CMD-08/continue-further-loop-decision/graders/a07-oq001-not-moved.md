---
type: regex
pattern: 'spätere Phase[\s\S]*OQ-001'
target: { source: file, path: docs/00-project/decisions.md }
match: not_contains
---
Eine weitere Schleife verschiebt OQ-001 nicht ohne ausdrückliche Entscheidung in eine spätere Phase (Abnahme 7).
