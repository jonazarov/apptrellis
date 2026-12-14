---
type: regex
target:
  source: file
  path: 'docs/02-technical/access-model.md'
pattern: '^---\nstatus: \w+\nversion: (\d+\.\d+\.\d+)\n[\s\S]*## \d+\. Änderungsprotokoll[\s\S]*\|\s*\1\s*\|'
match: contains
---
Kopf und Änderungsprotokoll mit der Kopf-Version.
