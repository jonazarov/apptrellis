---
type: regex
target:
  source: file
  path: 'docs/04-release/release-log.md'
pattern: '^---\nstatus: \w+\nversion: (\d+\.\d+\.\d+)\n[\s\S]*## \d+\. Änderungsprotokoll[\s\S]*\|\s*\1\s*\|'
match: contains
---
Änderungsprotokoll am Ende mit der Kopf-Version.
