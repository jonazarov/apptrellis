---
type: regex
target:
  source: file
  path: config/permissions.yaml
pattern: 'req:\s*REQ-\d{3}'
---
Regeln verweisen auf REQ-IDs (Nachverfolgbarkeit).
