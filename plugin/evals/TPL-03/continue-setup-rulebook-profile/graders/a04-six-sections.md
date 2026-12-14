---
type: regex
target:
  source: file
  path: 'docs/00-project/rulebook-profile.md'
pattern: '^(?=[\s\S]*## \d+\. Quelle und Fassung)(?=[\s\S]*## \d+\. Fundort der Regeln und Angebote)(?=[\s\S]*## \d+\. Mitgebrachte Vorlagen)(?=[\s\S]*## \d+\. Ergänzte oder ersetzte Skills und Prüf-Agenten)(?=[\s\S]*## \d+\. Vorgaben zu Design, Technologie und Kennzeichnungen)(?=[\s\S]*## \d+\. Echte Personendaten im Modell)'
match: contains
---
Das Profil hat die sechs Abschnitte der Vorlage.
