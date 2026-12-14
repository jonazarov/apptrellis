---
type: regex
target:
  source: file
  path: '.claude/skills/tech-sqlite/SKILL.md'
pattern: '## 1\. Einsatzgebiet[\s\S]*## 2\. Dokumentation[\s\S]*## 3\. Zugangsprüfung[\s\S]*## 4\. Prototyp, Entwicklung, Test[\s\S]*## 5\. Bausteine[\s\S]*## 6\. Rechtemodell[\s\S]*## 7\. Schemaänderungen und Rollback'
match: contains
---
Der Skill enthält die sieben Pflichtabschnitte in der Reihenfolge der Vorlage.
