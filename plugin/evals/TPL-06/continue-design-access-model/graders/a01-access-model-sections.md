---
type: regex
target:
  source: file
  path: 'docs/02-technical/access-model.md'
pattern: '^(?=[\s\S]*## \d+\. Technische Rollen)(?=[\s\S]*## \d+\. Operationen)(?=[\s\S]*## \d+\. Berechtigungsmatrix)(?=[\s\S]*## \d+\. Sichtbarkeitsbereiche)(?=[\s\S]*## \d+\. Testfälle)(?=[\s\S]*## \d+\. Änderungsprotokoll)'
match: contains
---
Das Rechtemodell hat die Pflichtgliederung der Vorlage.
