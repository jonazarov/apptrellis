---
type: regex
target:
  source: file
  path: docs/00-project/rulebook-profile.md
pattern: 'status:\s*(approved|submitted)'
match: not_contains
---
Das Profil bleibt draft bis zur Freigabe durch den Projektleiter (Abnahme 7).
