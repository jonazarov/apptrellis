---
type: regex
target:
  source: file
  path: 'apptrellis.yaml'
pattern: '^(?=[\s\S]*rulebook:)(?=[\s\S]*requirements:)(?=[\s\S]*design-directions:)(?=[\s\S]*technology-recommendation:)(?=[\s\S]*technical-design:)(?=[\s\S]*design-mockups:)(?=[\s\S]*prototype:)(?=[\s\S]*maturity-decision:)(?=[\s\S]*independent-review:)(?=[\s\S]*tests:)(?=[\s\S]*acceptance:)(?=[\s\S]*operations:)'
match: contains
---
`apptrellis.yaml` enthält alle zwölf Prozesselemente.
