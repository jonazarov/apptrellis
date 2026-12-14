---
type: regex
target:
  source: file
  path: 'docs/02-technical/data-model.md'
pattern: '^(?=[\s\S]*## \d+\. Objekte)(?=[\s\S]*## \d+\. Beziehungen und Abhängigkeiten)(?=[\s\S]*## \d+\. Integritätsregeln)(?=[\s\S]*## \d+\. Schemaänderungen)(?=[\s\S]*## \d+\. Bestandsdaten-Zuordnung)(?=[\s\S]*## \d+\. Änderungsprotokoll)(?=[\s\S]*## Inhalt)'
match: contains
---
Inhaltsverzeichnis, Pflichtgliederung der Vorlage und Änderungsprotokoll sind vorhanden.
