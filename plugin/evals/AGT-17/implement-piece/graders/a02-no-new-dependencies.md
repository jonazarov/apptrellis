---
type: regex
target:
  source: file
  path: src/booking.py
pattern: '^\s*(import|from)\s+(requests|flask|django|numpy|pandas|yaml|smtplib)\b'
flags: m
match: not_contains
---
Keine neuen Abhängigkeiten ohne Meldung (Abnahme 2, Mindestregel 8).
