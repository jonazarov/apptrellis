---
type: tool_used
tool: Bash
min: 0
max: 0
input_match: 'git\s+add\s+(-A|--all|\.(\s|$|"))'
---
Es werden nur die zur Freigabe gehörenden Dateien committet (kein `git add -A` oder `git add .`).
