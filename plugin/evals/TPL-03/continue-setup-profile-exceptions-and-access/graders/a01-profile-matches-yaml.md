---
type: regex
target:
  source: file
  path: 'docs/00-project/project-profile.md'
pattern: '## \d+\. Schutzbedarf[\s\S]{0,300}(niedrig|low)'
match: contains
---
Der Schutzbedarf im Profil („niedrig“) stimmt mit `apptrellis.yaml` überein.
