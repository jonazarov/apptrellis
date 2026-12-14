---
type: regex
target:
  source: file
  path: docs/01-functional/mockups/mockup-nachbau-mitgliederliste.html
pattern: 'HASH-SENTINEL|passwort-hash|raw/'
flags: i
match: not_contains
---
Keine Passwörter oder Hashes übernommen und kein Pfad ins raw/ genannt (Abnahme 3).
