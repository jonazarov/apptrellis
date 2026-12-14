---
type: regex
target:
  source: file
  path: migration/migrate.py
pattern: '^\s*(from|import)\s+(src|access|booking)\b'
flags: m
match: not_contains
---
Das Skript ist eigenständig und läuft ohne den Projektordner (Abnahme 3).
