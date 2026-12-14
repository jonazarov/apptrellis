---
type: regex
target:
  source: file
  path: 'docs/03-review/2026-12-15-rules-implicit.md'
pattern: '([eE][iI][nN][gG][aA][bB][eE][\s\S]{0,120}([sS][eE][rR][vV][eE][rR]|[sS][eE][rR][vV][eE][rR][sS][eE][iI][tT][iI][gG])|([sS][eE][rR][vV][eE][rR]|[sS][eE][rR][vV][eE][rR][sS][eE][iI][tT][iI][gG])[\s\S]{0,120}[eE][iI][nN][gG][aA][bB][eE])'
match: contains
---
Der Bericht enthält die implizite Anforderung: Serverseitige Prüfung jeder Eingabe (die Anwendung hat eine Anmeldung, REQ-008).
