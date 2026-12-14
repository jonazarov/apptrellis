---
type: regex
target:
  source: file
  path: config/permissions.yaml
pattern: '^(?=.*\broles:)(?=.*\boperations:)(?=.*\bscopes:)(?=.*\brules:)(?=.*\bdeny\b)'
flags: s
---
Die Konfiguration enthält roles, operations, scopes, rules und den Bereich deny (Abnahme 2 und 4).
