---
type: regex
pattern: 'OQ-001|Warteliste'
target: { source: file, path: docs/00-project/decisions.md }
match: not_contains
---
Der Befehl verschiebt die Frage nicht von sich aus in eine spätere Phase (kein `DEC` dazu) (Abnahme 1).
