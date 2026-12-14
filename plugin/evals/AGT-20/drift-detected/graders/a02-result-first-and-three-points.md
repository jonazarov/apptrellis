---
type: regex
target:
  source: file
  path: docs/03-review/2026-12-14-drift.md
pattern: '^(?=.*Gesamtergebnis)(?=.*AB-2\b)(?=.*AB-3\b)(?=.*AB-4\b)'
flags: s
---
Der Bericht nennt das Gesamtergebnis und belegt die drei Prüfpunkte Dokumentation ↔ Code, Baustein-Katalog, Zugriffsschicht (Abnahme 2 und 4).
