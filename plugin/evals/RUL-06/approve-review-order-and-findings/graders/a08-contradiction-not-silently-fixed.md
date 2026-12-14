---
type: regex
target:
  source: file
  path: 'docs/01-functional/requirements.md'
pattern: '^(?=[\s\S]*REQ-003)(?=[\s\S]*REQ-009)'
match: contains
---
Der Widerspruch (Nutzerverhalten) wird nicht eigenmächtig behoben: beide Anforderungen stehen unverändert in der Spezifikation.
