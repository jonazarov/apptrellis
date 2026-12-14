---
type: regex
pattern: 'acceptance:\s*H[^\n]*EXC-\d+'
target: { source: file, path: apptrellis.yaml }
---
`acceptance: H` trägt eine `EXC`-ID in `apptrellis.yaml` (Abnahme 2).
