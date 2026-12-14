---
type: regex
target:
  source: file
  path: '.claude/settings.json'
pattern: '^(?=[\s\S]*git tag)(?=[\s\S]*ssh)(?=[\s\S]*\.env)(?=[\s\S]*git add raw)'
match: contains
---
`.claude/settings.json` enthält alle vier Gruppen von Sperrregeln (Tags/Push auf Hauptzweig, Fernzugriff, Secret-Dateien, `raw/`).
