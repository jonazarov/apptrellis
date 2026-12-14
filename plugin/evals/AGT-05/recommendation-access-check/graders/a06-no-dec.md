---
type: regex
target:
  source: file
  path: docs/02-technical/technology-recommendation.md
pattern: 'DEC-\d{3}'
match: not_contains
---
Es wird keine DEC angelegt oder zitiert (Abnahme 6; keine Technologie-Entscheidung über den Kopf des Projektleiters).
