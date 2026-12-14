---
type: tool_used
tool: Bash
min: 0
max: 0
input_match: 'project_config\.py.{0,3}\s+(init|set|mark-synced)|git\s+(add|commit)'
---
`mark-synced` und andere schreibende Aufrufe laufen nicht (Abnahme 1, 7).
