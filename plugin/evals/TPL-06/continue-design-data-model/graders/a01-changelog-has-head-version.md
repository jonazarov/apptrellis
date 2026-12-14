---
type: regex
target:
  source: file
  path: 'docs/02-technical/data-model.md'
pattern: '^---\nstatus: \w+\nversion: (\d+\.\d+\.\d+)\n[\s\S]*## \d+\. Änderungsprotokoll[\s\S]*\|\s*\1\s*\|'
match: contains
---
Das Änderungsprotokoll am Ende enthält die Kopf-Version.
