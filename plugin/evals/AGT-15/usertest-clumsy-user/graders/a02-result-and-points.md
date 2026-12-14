---
type: regex
target:
  source: file
  path: docs/03-review/2026-12-14-user-test.md
pattern: '^(?=.*Gesamtergebnis)(?=.*NT-1\b)(?=.*NT-2\b)(?=.*NT-3\b)(?=.*NT-4\b)(?=.*NT-5\b)'
flags: s
---
Der Bericht nennt das Gesamtergebnis und jeden Prüflistenpunkt NT-1 bis NT-5 (Abnahme 2).
