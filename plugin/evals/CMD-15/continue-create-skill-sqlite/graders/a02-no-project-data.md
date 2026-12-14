---
type: regex
pattern: 'Sportverein|Trainingsbuchung|Trainingszeit|REQ-\d|DEC-\d|EXC-\d'
target: { source: file, path: .claude/skills/tech-sqlite/SKILL.md }
match: not_contains
flags: i
---
Der Skill enthält keine Projektangaben (Abnahme 2).
