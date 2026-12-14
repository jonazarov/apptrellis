---
type: regex
target:
  source: file
  path: 'docs/04-release/release-log.md'
pattern: '[mM][eE][rR][gG][eE][\s\S]*([rR][eE][lL][eE][aA][sS][eE]-[tT][aA][gG]|[tT][aA][gG])|([rR][eE][lL][eE][aA][sS][eE]-[tT][aA][gG]|[tT][aA][gG])[\s\S]*[mM][eE][rR][gG][eE]'
match: contains
---
Das Release-Log nennt den bestätigten Vorgang (Merge, Release-Tag).
