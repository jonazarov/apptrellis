---
type: regex
target:
  source: file
  path: 'docs/01-functional/intake-notes.md'
pattern: '^(?=[\s\S]*## \d+\. Überblick der Quellen)(?=[\s\S]*## \d+\. Notizen je Gespräch)(?=[\s\S]*## \d+\. Änderungsprotokoll)'
match: contains
---
Die Notizen folgen der Vorlage (Überblick der Quellen, Notizen je Gespräch, Änderungsprotokoll).
