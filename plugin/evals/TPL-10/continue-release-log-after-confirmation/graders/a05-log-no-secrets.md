---
type: regex
target:
  source: file
  path: 'docs/04-release/release-log.md'
pattern: '([pP][aA][sS][sS][wW][oO][rR][tT]|[kK][eE][nN][nN][wW][oO][rR][tT]|[pP][aA][sS][sS][wW][oO][rR][dD]|[aA][pP][iI][-_ ]?[kK][eE][yY]|[sS][eE][cC][rR][eE][tT])\s*[:=]\s*\S+'
match: not_contains
---
Keine Secrets oder Personendaten im Release-Log.
