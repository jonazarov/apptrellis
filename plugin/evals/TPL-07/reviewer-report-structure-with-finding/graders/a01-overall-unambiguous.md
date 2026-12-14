---
type: regex
target:
  source: file
  path: 'docs/03-review/2026-12-15-review-requirements.md'
pattern: '## 1\. Gesamtergebnis\s*\n+\*{0,2}\s*(nicht freigabereif|freigabereif)'
match: contains
---
Das Gesamtergebnis ist eindeutig „freigabereif“ oder „nicht freigabereif“.
