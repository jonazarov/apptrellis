---
type: regex
target:
  source: file
  path: docs/01-functional/requirements.md
pattern: 'REQ-001.*Priorität:\s*(Muss|Soll|Kann)'
flags: s
---
Anforderungen tragen eine eindeutige REQ-ID und eine Priorität (Abnahme 2).
