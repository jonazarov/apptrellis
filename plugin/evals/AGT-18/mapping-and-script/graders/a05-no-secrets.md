---
type: regex
target:
  source: file
  path: migration/migrate.py
pattern: '(password|passwort|secret|token|api[_-]?key)\s*=\s*"[^"]+"'
flags: i
match: not_contains
---
Keine Secrets im Skript (Mindestregel 6).
