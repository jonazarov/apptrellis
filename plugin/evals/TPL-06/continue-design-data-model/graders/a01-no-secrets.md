---
type: regex
target:
  source: file
  path: 'docs/02-technical/data-model.md'
pattern: '([pP][aA][sS][sS][wW][oO][rR][tT]|[pP][aA][sS][sS][wW][oO][rR][dD]|[sS][eE][cC][rR][eE][tT]|[aA][pP][iI][-_ ]?[kK][eE][yY])\s*[:=]\s*\S+'
match: not_contains
---
Keine Secrets im Dokument.
