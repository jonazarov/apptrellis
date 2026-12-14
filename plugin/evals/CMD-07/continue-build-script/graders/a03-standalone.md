---
type: regex
pattern: 'docs/|raw/|\.\./src|from src|import src'
target: { source: file, path: migration/migrate.py }
match: not_contains
---
Das Skript hat keinen Bezug zum Projektordner (kein Import aus `src/`, keine Pfade nach `docs/` oder `raw/`) (Abnahme 3).
