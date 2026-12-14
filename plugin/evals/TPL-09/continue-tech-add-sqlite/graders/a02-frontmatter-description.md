---
type: regex
target:
  source: file
  path: '.claude/skills/tech-sqlite/SKILL.md'
pattern: '^---\nname:\s*tech-sqlite\ndescription:\s*\S'
match: contains
---
Das Frontmatter enthält Namen und eine Beschreibung (steuert das Laden).
