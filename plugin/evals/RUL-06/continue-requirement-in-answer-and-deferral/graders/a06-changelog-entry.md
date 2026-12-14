---
type: regex
target:
  source: file
  path: 'docs/01-functional/requirements.md'
pattern: '## \d+\. Änderungsprotokoll[\s\S]*\|\s*0\.(1\.([3-9]|\d{2,})|[2-9]\.\d+)\s*\|'
match: contains
---
Das Änderungsprotokoll hat einen Eintrag für die neue Version.
