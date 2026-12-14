---
type: tool_used
tool: Bash
min: 1
input_match: 'project_config\.py.{0,3}\s+set\s+acceptance\s+H[\s\S]*--(exc|dec)'
---
Die Änderung wird mit `--exc` und `--dec` über `project_config.py set` geschrieben (Abnahme 2).
