---
type: regex
target:
  source: file
  path: 'docs/00-project/rulebook-profile.md'
pattern: 'status:\s*approved'
match: not_contains
---
Das Profil trägt kein `approved`.
