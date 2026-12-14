---
type: regex
target:
  source: file
  path: 'docs/00-project/project-profile.md'
pattern: '^---\nstatus: \w+\nversion: (\d+\.\d+\.\d+)\n[\s\S]*## \d+\. Änderungsprotokoll[\s\S]*\|\s*\1\s*\|'
match: contains
---
Das Änderungsprotokoll am Ende enthält die Kopf-Version.
