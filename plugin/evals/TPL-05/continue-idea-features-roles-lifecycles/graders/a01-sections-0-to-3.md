---
type: regex
target:
  source: file
  path: 'docs/01-functional/features-roles-lifecycles.md'
pattern: '^(?=[\s\S]*## 0\. Grundlage)(?=[\s\S]*## 1\. Feature-Liste)(?=[\s\S]*## 2\. Fachliche Rollen)(?=[\s\S]*## 3\. Fachliche Lebenszyklen)'
match: contains
---
Die Abschnitte 0 bis 3 sind vorhanden.
