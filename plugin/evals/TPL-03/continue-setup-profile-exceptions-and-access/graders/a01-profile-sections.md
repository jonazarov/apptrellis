---
type: regex
target:
  source: file
  path: 'docs/00-project/project-profile.md'
pattern: '^(?=[\s\S]*## \d+\. Zweck)(?=[\s\S]*## \d+\. Zielgruppe)(?=[\s\S]*## \d+\. Kostenrahmen)(?=[\s\S]*## \d+\. Projektklasse)(?=[\s\S]*## \d+\. Schutzbedarf)(?=[\s\S]*## \d+\. Regelwerk)(?=[\s\S]*## \d+\. Vorgänger)(?=[\s\S]*## \d+\. Gibt es das schon\?)(?=[\s\S]*## \d+\. Zugänge und Werkzeuge)(?=[\s\S]*## \d+\. Umgebungen)'
match: contains
---
`project-profile.md` enthält alle Pflichtabschnitte einschließlich „Umgebungen“.
