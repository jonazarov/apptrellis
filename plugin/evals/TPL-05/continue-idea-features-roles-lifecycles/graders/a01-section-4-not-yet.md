---
type: regex
target:
  source: file
  path: 'docs/01-functional/features-roles-lifecycles.md'
pattern: '## 4\. Übersicht der Lücken und Widersprüche\s*\n+[^\n]*(Schritt 3|noch nicht|entsteht|folgt|offen)'
match: contains
---
Abschnitt 4 wird erst nach Schritt 3 gefüllt (Verweis auf Schritt 3, kein Ergebnis).
