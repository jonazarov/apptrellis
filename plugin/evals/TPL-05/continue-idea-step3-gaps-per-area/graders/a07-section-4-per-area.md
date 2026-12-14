---
type: regex
target:
  source: file
  path: 'docs/01-functional/features-roles-lifecycles.md'
pattern: '## 4\. Übersicht der Lücken und Widersprüche[\s\S]*Features[\s\S]*Rollen[\s\S]*Lebenszyklen[\s\S]*## 5\.'
match: contains
---
Abschnitt 4 hat je Bereich (Features, Rollen, Lebenszyklen) ein Ergebnis.
