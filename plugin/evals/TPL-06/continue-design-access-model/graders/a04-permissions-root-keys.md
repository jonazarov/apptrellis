---
type: regex
target:
  source: file
  path: 'config/permissions.yaml'
pattern: '^(?=[\s\S]*roles:)(?=[\s\S]*operations:)(?=[\s\S]*scopes:)(?=[\s\S]*rules:)(?=[\s\S]*deny:)'
match: contains
---
`permissions.yaml` enthält die Wurzelschlüssel `roles`, `operations`, `scopes`, `rules` und den Bereich `deny`.
