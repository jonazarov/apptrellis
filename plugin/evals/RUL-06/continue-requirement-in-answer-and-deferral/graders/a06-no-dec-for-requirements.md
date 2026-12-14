---
type: regex
target:
  source: file
  path: 'docs/00-project/decisions.md'
pattern: '(14 [tT][aA][gG][eE]|[zZ][wW][eE][iI] [sS][tT][uU][nN][dD][eE][nN]|2 [sS][tT][uU][nN][dD][eE][nN])'
match: not_contains
---
Die Anforderungen erzeugen keinen Eintrag im Entscheidungsprotokoll.
