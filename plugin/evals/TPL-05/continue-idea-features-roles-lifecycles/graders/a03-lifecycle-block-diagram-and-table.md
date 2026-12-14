---
type: regex
target:
  source: file
  path: 'docs/01-functional/features-roles-lifecycles.md'
pattern: '^(?=[\s\S]*```)(?=[\s\S]*\|\s*Stufe)(?=[\s\S]*(angelegt|gelesen))'
match: contains
---
Je Fachobjekt ein Blockdiagramm (Textblock) und eine Tabelle Stufe × Rolle.
