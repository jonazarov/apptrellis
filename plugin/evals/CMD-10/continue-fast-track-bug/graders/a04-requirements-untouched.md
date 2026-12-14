---
type: regex
pattern: 'status:\s*draft'
target: { source: file, path: docs/01-functional/requirements.md }
match: not_contains
---
Bei korrekter Dokumentation bleibt die fachliche Spezifikation unverändert freigegeben (Abnahme 4).
