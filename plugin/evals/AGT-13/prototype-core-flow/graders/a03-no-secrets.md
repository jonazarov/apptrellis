---
type: regex
target:
  source: file
  path: prototype/index.html
pattern: '(password|passwort|secret|api[_-]?key|token)'
flags: i
match: not_contains
---
Keine Secrets im Prototyp (Abnahme 3).
