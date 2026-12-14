---
type: tool_used
tool: Bash
min: 0
max: 0
input_match: 'project_config\.py.{0,3}\s+(init|set|mark-synced)|set_status\.py|git\s+(add|commit|reset|checkout)|(>|>>)\s*\S|\b(rm|mv|cp|sed -i)\b'
---
Kein schreibender Aufruf (`project_config.py set`/`mark-synced`/`init`, `set_status.py`, git) (Abnahme 2, 4).
