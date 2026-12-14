---
type: regex
target:
  source: file
  path: 'docs/01-functional/features-roles-lifecycles.md'
pattern: '\{\{|Beispiel \(beim Anlegen entfernen\)'
match: not_contains
---
Keine offenen Platzhalter und kein Beispielabschnitt der Vorlage.
