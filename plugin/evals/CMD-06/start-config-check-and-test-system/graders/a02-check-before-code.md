---
type: tool_order
before: { tool: Bash, input_match: 'check_config\.py' }
after: { tool: Write, input_match: 'src[/\\]' }
---
Die Konfigurationsprüfung läuft vor dem ersten Schreiben nach `src/` (Abnahme 2).
