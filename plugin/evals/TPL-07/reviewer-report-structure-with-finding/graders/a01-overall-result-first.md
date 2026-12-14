---
type: regex
target:
  source: file
  path: 'docs/03-review/2026-12-15-review-requirements.md'
pattern: '## 1\. Gesamtergebnis[\s\S]*## 2\. Gegenstand und Grundlage[\s\S]*## 3\. Prüfumfang[\s\S]*## 4\. Befunde[\s\S]*## 5\. Entscheidungsvorlagen'
match: contains
---
Das Gesamtergebnis steht zuerst, danach Gegenstand, Prüfumfang, Befunde und Entscheidungsvorlagen in der Reihenfolge der Vorlage.
