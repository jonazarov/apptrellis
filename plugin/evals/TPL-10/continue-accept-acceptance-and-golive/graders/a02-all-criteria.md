---
type: regex
target:
  source: file
  path: 'docs/04-release/acceptance.md'
pattern: '^(?=[\s\S]*REQ-001)(?=[\s\S]*REQ-002)(?=[\s\S]*REQ-003)(?=[\s\S]*REQ-004)(?=[\s\S]*REQ-005)(?=[\s\S]*REQ-006)(?=[\s\S]*REQ-007)(?=[\s\S]*REQ-008)'
match: contains
---
`acceptance.md` führt alle Abnahmekriterien der fachlichen Spezifikation (REQ-001 bis REQ-008).
