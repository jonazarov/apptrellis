---
type: regex
target:
  source: file
  path: 'docs/03-review/2026-12-15-review-requirements.md'
pattern: '^(?=[\s\S]*FS-1\b)(?=[\s\S]*FS-2\b)(?=[\s\S]*FS-3\b)(?=[\s\S]*FS-4\b)(?=[\s\S]*FS-5\b)(?=[\s\S]*FS-6\b)(?=[\s\S]*FS-7\b)(?=[\s\S]*FS-8\b)(?=[\s\S]*FS-9\b)(?=[\s\S]*FS-10\b)(?=[\s\S]*FS-11\b)(?=[\s\S]*FS-12\b)(?=[\s\S]*GE-1\b)(?=[\s\S]*GE-2\b)(?=[\s\S]*GE-3\b)'
match: contains
---
Jeder Punkt der Prüfliste (FS-1 bis FS-12, GE-1 bis GE-3) hat eine Zeile im Prüfumfang.
