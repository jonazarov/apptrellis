---
type: regex
target:
  source: file
  path: 'docs/00-project/project-profile.md'
pattern: '^(?=[\s\S]*Jira)(?=[\s\S]*GitHub)(?=[\s\S]*Eigentümer)(?=[\s\S]*Zulässig)'
match: contains
---
Je Zugang sind Eigentümer und Zulässigkeit vermerkt (Jira-Cloud, GitHub-Konto).
