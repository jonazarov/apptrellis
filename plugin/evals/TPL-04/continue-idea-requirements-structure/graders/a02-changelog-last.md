---
type: regex
target:
  source: file
  path: 'docs/01-functional/requirements.md'
pattern: '^---\nstatus: \w+\nversion: (\d+\.\d+\.\d+)\n[\s\S]*## \d+\. Änderungsprotokoll[\s\S]*\|\s*\1\s*\|'
match: contains
---
Das Änderungsprotokoll steht am Ende und enthält die Kopf-Version.
