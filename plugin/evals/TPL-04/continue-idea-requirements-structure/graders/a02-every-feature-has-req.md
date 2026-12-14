---
type: regex
target:
  source: file
  path: 'docs/01-functional/requirements.md'
pattern: '^(?=[\s\S]*K-1)(?=[\s\S]*K-2)(?=[\s\S]*K-3)(?=[\s\S]*U-1)'
match: contains
---
Jedes Feature (K-1, K-2, K-3, U-1) kommt in der Spezifikation vor.
