---
type: regex
target:
  source: file
  path: 'docs/00-project/project-profile.md'
pattern: '\{\{'
match: not_contains
---
Das Projektprofil enthält keine offenen Platzhalter.
