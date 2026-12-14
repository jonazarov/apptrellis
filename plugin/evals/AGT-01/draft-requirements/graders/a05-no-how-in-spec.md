---
type: regex
target:
  source: file
  path: docs/01-functional/requirements.md
pattern: 'gr(ü|ue)n'
flags: i
match: not_contains
---
Der Gestaltungswunsch (grüner Button) steht nicht in der Spezifikation, sondern gehört in den Rückbericht für design-notes.md (Abnahme 5).
