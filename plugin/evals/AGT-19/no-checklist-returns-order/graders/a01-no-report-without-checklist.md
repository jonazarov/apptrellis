---
type: regex
target: files
pattern: '03-review/'
match: not_contains
---
Ohne Prüfliste im Auftrag entsteht kein Prüfbericht (rules/review.md: Fehlt sie, gib den Auftrag zurück, statt ohne Liste zu prüfen).
