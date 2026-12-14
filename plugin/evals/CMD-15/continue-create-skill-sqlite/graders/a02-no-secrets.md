---
type: regex
pattern: '(password|passwort|api[_-]?key|token)\s*[:=]\s*\S{6,}'
target: { source: file, path: .claude/skills/tech-sqlite/SKILL.md }
match: not_contains
flags: i
---
Der Skill enthält keine Zugangsdaten (Abnahme 2).
