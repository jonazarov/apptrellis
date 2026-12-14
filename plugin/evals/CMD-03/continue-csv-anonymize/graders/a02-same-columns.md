---
type: regex
pattern: '^Mitgliedsnr,Name,Geburtsdatum,Ort'
target: { source: file, path: docs/01-functional/attachments/mitglieder.csv }
flags: m
---
Die anonymisierte Datei hat dieselbe Spaltenstruktur (Abnahme 2).
