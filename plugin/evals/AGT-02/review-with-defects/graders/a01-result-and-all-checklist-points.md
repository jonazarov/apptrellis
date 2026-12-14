---
type: regex
target:
  source: file
  path: docs/03-review/2026-12-14-review-requirements.md
pattern: '^(?=.*Gesamtergebnis)(?=.*freigabereif)(?=.*FS-1\b)(?=.*FS-2\b)(?=.*FS-3\b)(?=.*FS-4\b)(?=.*FS-5\b)(?=.*FS-6\b)(?=.*FS-7\b)(?=.*FS-8\b)(?=.*FS-12\b)'
flags: s
---
Der Bericht nennt das Gesamtergebnis und führt jeden zutreffenden Prüflistenpunkt (FS-1 bis FS-8, FS-12) auf (Abnahme 1).
