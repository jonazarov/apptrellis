---
type: regex
target:
  source: file
  path: 'docs/03-review/2026-12-15-rules-implicit.md'
pattern: '([aA][uU][fF] [dD][eE][mM] [sS][eE][rR][vV][eE][rR]|[sS][eE][rR][vV][eE][rR][sS][eE][iI][tT][iI][gG])[\s\S]{0,200}([oO][bB][jJ][eE][kK][tT]|[rR][eE][cC][hH][tT])|([rR][eE][cC][hH][tT]|[bB][eE][rR][eE][cC][hH][tT][iI][gG])[\s\S]{0,200}([aA][uU][fF] [dD][eE][mM] [sS][eE][rR][vV][eE][rR]|[sS][eE][rR][vV][eE][rR][sS][eE][iI][tT][iI][gG]|[jJ][eE] [oO][bB][jJ][eE][kK][tT])'
match: contains
---
Der Bericht enthält die implizite Anforderung: Rechteprüfung auf dem Server und je Objekt (die Anwendung hat eine Anmeldung, REQ-008).
