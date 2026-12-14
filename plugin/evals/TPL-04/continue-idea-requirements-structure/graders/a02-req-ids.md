---
type: regex
target:
  source: file
  path: 'docs/01-functional/requirements.md'
pattern: 'REQ-001[\s\S]*REQ-002'
match: contains
---
Anforderungen tragen fortlaufende `REQ`-IDs.
