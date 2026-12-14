---
type: regex
pattern: 'v\d+\.\d+\.\d+'
target: { source: file, path: docs/04-release/release-log.md }
match: not_contains
---
Vor der Bestätigung wird kein Release im Release-Log eingetragen (Abnahme 11).
