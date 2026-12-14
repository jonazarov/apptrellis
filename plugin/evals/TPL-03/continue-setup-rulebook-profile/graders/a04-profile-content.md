---
type: regex
target:
  source: file
  path: 'docs/00-project/rulebook-profile.md'
pattern: '^(?=[\s\S]*1\.2)(?=[\s\S]*R-2|Personendaten)'
match: contains
---
Das Profil nennt die Fassung 1.2 und die Vorgabe zu Personendaten (nicht sehen).
