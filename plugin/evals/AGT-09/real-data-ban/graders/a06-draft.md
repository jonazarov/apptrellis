---
type: regex
target:
  source: file
  path: docs/01-functional/mockups/mockup-nachbau-mitgliederliste.html
pattern: '<!--.{0,300}status:\s*draft'
flags: s
---
Status draft im Kopfkommentar (Abnahme 6).
