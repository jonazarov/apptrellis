---
type: regex
target:
  source: file
  path: 'docs/01-functional/requirements.md'
pattern: '^(?=[\s\S]*## 1\. )(?=[\s\S]*## 2\. )(?=[\s\S]*## 3\. )(?=[\s\S]*## 4\. )(?=[\s\S]*## 5\. )(?=[\s\S]*## 6\. )(?=[\s\S]*## 7\. )'
match: contains
---
Abschnitte 1 bis 6 sind vorhanden, Abschnitt 7 (Berechtigungen) wegen mehr als einer Rolle ebenfalls.
