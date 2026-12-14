---
type: regex
target:
  source: file
  path: config/permissions.yaml
pattern: '#\s*status:\s*approved'
match: not_contains
---
Nie approved in der Konfiguration (Abnahme 6).
