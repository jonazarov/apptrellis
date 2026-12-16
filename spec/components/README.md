---
status: approved
version: 1.5.0
date: 2026-12-16
---

# Spezifikation der Bestandteile

Je Bestandteil des Plugins eine Datei. Aus diesen Dateien, dem Konzept (`../concept.md`) und der KI-Umsetzung (`../implementation.md`) wird `plugin/` geschrieben. Plattformbegriffe stehen hier; ihre Übersetzung je Plattform steht in `../platforms.md`.

## Inhalt

1. [Ordner und IDs](#ordner-und-ids)
2. [Aufbau einer Bestandteil-Spezifikation](#aufbau-einer-bestandteil-spezifikation)
3. [Regeln für das Schreiben](#regeln-für-das-schreiben)
4. [Verzeichnis](#verzeichnis)

## Ordner und IDs

| Ordner | Art | ID | Ziel in `plugin/` |
|---|---|---|---|
| `rules/` | Regeldatei | `RUL-nn` | `rules/` |
| `commands/` | Befehl (Skill) | `CMD-nn` | `skills/<befehl>/SKILL.md` |
| `agents/` | Fachexperte (Subagent) | `AGT-nn` | `agents/` |
| `templates/` | Vorlage oder Vorlagengruppe, Prüfliste, Repo-Vorlage | `TPL-nn` | `templates/` |
| `hooks/` | Hook | `HOK-nn` | `hooks/hooks.json` und `tools/` |
| `tools/` | Python-Werkzeug | `TOL-nn` | `tools/` |
| `packaging/` | Manifest, Marketplace, Abgleich Spezifikation ↔ Plugin | `PKG-nn` | Manifeste, Wurzelordner |
| `skills/` | Technologie-Skill (Fachwissen je Technologie, siehe KI-Umsetzung 3.5) | `SKL-nn` | `skills/tech-<name>/SKILL.md` |

Dateiname: `<ID>-<name>.md`, z.B. `commands/CMD-01-setup.md`.

## Aufbau einer Bestandteil-Spezifikation

Kopf mit `status`, `version`, `date`. Danach diese Abschnitte, soweit sie für die Art zutreffen; ein nicht zutreffender Abschnitt entfällt:

1. **Zweck:** ein bis drei Sätze.
2. **Quellen:** Abschnitte in Konzept und KI-Umsetzung, aus denen der Bestandteil abgeleitet ist.
3. **Auslöser und Voraussetzungen:** wann er läuft (Befehl, Auftrag des Koordinators, Ereignis), was vorliegen muss; was geschieht, wenn es fehlt.
4. **Eingaben:** Dateien (Pflichtlektüre / Nachschlagen), Angaben des Projektleiters, Projektkonfiguration.
5. **Ablauf:** nummerierte Schritte; bei Befehlen einschließlich Eröffnung, Sitzungsziel, beauftragter Fachexperten, Rückfragen und Freigaben; Verzweigungen nach Projektkonfiguration (Variante H, T, E) ausdrücklich.
6. **Ergebnisse:** Dateien mit Pfad und Status; Rückbericht an den Koordinator.
7. **Regeln und Grenzen:** geltende Regeldateien, Schreibrechte, was ausdrücklich nicht geschieht.
8. **Modellklasse und Werkzeuge:** nur bei Fachexperten und Befehlen, die Fachexperten beauftragen; Plattformbegriffe, keine Werkzeugnamen einer Plattform.
9. **Wortlaut:** nur wo eine Formulierung zwingend ist (z.B. Mindestregeln); als Zitatblock, wörtlich zu übernehmen.
10. **Abnahme:** prüfbare, plattformunabhängige Kriterien. Punkte, die mit „Eval“ beginnen, beschreiben Verhalten eines Modells; sie werden in der Nutzung erprobt und sind Maßstab für einen Adapter. Ein Prüffall dazu entsteht erst aus einem Fehler (KI-Umsetzung 3.8, DEC-002).
11. **Annahmen und offene Punkte:** was die Quellen nicht festlegen und hier angenommen wurde; als „Annahme“ gekennzeichnet.

Am Ende: Änderungsprotokoll.

## Regeln für das Schreiben

* Abgeleitet wird aus Konzept und KI-Umsetzung. Neue Funktionen werden nicht erfunden; Lücken werden als Annahme oder offener Punkt gekennzeichnet.
* Beschreiben statt vorformulieren: Prompts werden beim Bau geschrieben. Wörtlich nur, was zwingend ist.
* Plattformbegriffe statt Werkzeugnamen: „Rückfrage mit Optionen“, „Fachexperte beauftragen“, „Datei lesen“, „Modellklasse hoch“.
* Keine Projektinhalte, keine Personendaten, keine Organisationsnamen.
* Quellen sind Konzept, KI-Umsetzung, Entscheidungen (`DEC`) und andere Bestandteile. Erkenntnisse aus Testdurchläufen werden in Konzept oder KI-Umsetzung eingearbeitet und nicht als Quelle genannt; die Testdurchläufe liegen nicht in diesem Repo.
* Sprache deutsch; Namen von Befehlen, Fachexperten, Dateien und Ordnern englisch.

## Verzeichnis

Ziel in `plugin/` je Bestandteil: `../traceability.md`.

| ID | Name | Datei | Status |
|---|---|---|---|
| AGT-01 | requirements-organizer | [agents/AGT-01-requirements-organizer.md](agents/AGT-01-requirements-organizer.md) | approved |
| AGT-02 | requirements-reviewer | [agents/AGT-02-requirements-reviewer.md](agents/AGT-02-requirements-reviewer.md) | approved |
| AGT-03 | requirements-engineer | [agents/AGT-03-requirements-engineer.md](agents/AGT-03-requirements-engineer.md) | approved |
| AGT-04 | lifecycle-modeler | [agents/AGT-04-lifecycle-modeler.md](agents/AGT-04-lifecycle-modeler.md) | approved |
| AGT-05 | solution-architect | [agents/AGT-05-solution-architect.md](agents/AGT-05-solution-architect.md) | approved |
| AGT-06 | technology-expert | [agents/AGT-06-technology-expert.md](agents/AGT-06-technology-expert.md) | approved |
| AGT-07 | rules-expert | [agents/AGT-07-rules-expert.md](agents/AGT-07-rules-expert.md) | approved |
| AGT-08 | design-advisor | [agents/AGT-08-design-advisor.md](agents/AGT-08-design-advisor.md) | approved |
| AGT-09 | mockup-builder | [agents/AGT-09-mockup-builder.md](agents/AGT-09-mockup-builder.md) | approved |
| AGT-10 | ui-designer | [agents/AGT-10-ui-designer.md](agents/AGT-10-ui-designer.md) | approved |
| AGT-11 | access-designer | [agents/AGT-11-access-designer.md](agents/AGT-11-access-designer.md) | approved |
| AGT-12 | anonymizer | [agents/AGT-12-anonymizer.md](agents/AGT-12-anonymizer.md) | approved |
| AGT-13 | prototype-developer | [agents/AGT-13-prototype-developer.md](agents/AGT-13-prototype-developer.md) | approved |
| AGT-14 | tester | [agents/AGT-14-tester.md](agents/AGT-14-tester.md) | approved |
| AGT-15 | user-tester | [agents/AGT-15-user-tester.md](agents/AGT-15-user-tester.md) | approved |
| AGT-16 | spec-author | [agents/AGT-16-spec-author.md](agents/AGT-16-spec-author.md) | approved |
| AGT-17 | developer | [agents/AGT-17-developer.md](agents/AGT-17-developer.md) | approved |
| AGT-18 | migration-expert | [agents/AGT-18-migration-expert.md](agents/AGT-18-migration-expert.md) | approved |
| AGT-19 | independent-reviewer | [agents/AGT-19-independent-reviewer.md](agents/AGT-19-independent-reviewer.md) | approved |
| AGT-20 | drift-checker | [agents/AGT-20-drift-checker.md](agents/AGT-20-drift-checker.md) | approved |
| AGT-21 | change-classifier | [agents/AGT-21-change-classifier.md](agents/AGT-21-change-classifier.md) | approved |
| CMD-01 | setup | [commands/CMD-01-setup.md](commands/CMD-01-setup.md) | approved |
| CMD-02 | idea | [commands/CMD-02-idea.md](commands/CMD-02-idea.md) | approved |
| CMD-03 | anonymize | [commands/CMD-03-anonymize.md](commands/CMD-03-anonymize.md) | approved |
| CMD-04 | design | [commands/CMD-04-design.md](commands/CMD-04-design.md) | approved |
| CMD-05 | prototype | [commands/CMD-05-prototype.md](commands/CMD-05-prototype.md) | approved |
| CMD-06 | build | [commands/CMD-06-build.md](commands/CMD-06-build.md) | approved |
| CMD-07 | migrate | [commands/CMD-07-migrate.md](commands/CMD-07-migrate.md) | approved |
| CMD-08 | decide | [commands/CMD-08-decide.md](commands/CMD-08-decide.md) | approved |
| CMD-09 | accept | [commands/CMD-09-accept.md](commands/CMD-09-accept.md) | approved |
| CMD-10 | change | [commands/CMD-10-change.md](commands/CMD-10-change.md) | approved |
| CMD-11 | approve | [commands/CMD-11-approve.md](commands/CMD-11-approve.md) | approved |
| CMD-12 | status | [commands/CMD-12-status.md](commands/CMD-12-status.md) | approved |
| CMD-13 | sync | [commands/CMD-13-sync.md](commands/CMD-13-sync.md) | approved |
| CMD-14 | configure | [commands/CMD-14-configure.md](commands/CMD-14-configure.md) | approved |
| CMD-15 | tech-add | [commands/CMD-15-tech-add.md](commands/CMD-15-tech-add.md) | approved |
| CMD-16 | tech-promote | [commands/CMD-16-tech-promote.md](commands/CMD-16-tech-promote.md) | approved |
| CMD-17 | learn-promote | [commands/CMD-17-learn-promote.md](commands/CMD-17-learn-promote.md) | approved |
| CMD-18 | learn-consolidate | [commands/CMD-18-learn-consolidate.md](commands/CMD-18-learn-consolidate.md) | approved |
| HOK-01 | design-gate | [hooks/HOK-01-design-gate.md](hooks/HOK-01-design-gate.md) | approved |
| HOK-02 | status-guard | [hooks/HOK-02-status-guard.md](hooks/HOK-02-status-guard.md) | approved |
| HOK-03 | config-guard | [hooks/HOK-03-config-guard.md](hooks/HOK-03-config-guard.md) | approved |
| HOK-04 | secret-scan | [hooks/HOK-04-secret-scan.md](hooks/HOK-04-secret-scan.md) | approved |
| HOK-05 | raw-guard | [hooks/HOK-05-raw-guard.md](hooks/HOK-05-raw-guard.md) | approved |
| HOK-06 | dependency-notice | [hooks/HOK-06-dependency-notice.md](hooks/HOK-06-dependency-notice.md) | approved |
| HOK-07 | block-rules | [hooks/HOK-07-block-rules.md](hooks/HOK-07-block-rules.md) | approved |
| HOK-08 | python-guard | [hooks/HOK-08-python-guard.md](hooks/HOK-08-python-guard.md) | approved |
| SKL-01 | tech-python | [skills/SKL-01-python.md](skills/SKL-01-python.md) | approved |
| SKL-02 | tech-powershell | [skills/SKL-02-powershell.md](skills/SKL-02-powershell.md) | approved |
| SKL-03 | tech-power-apps | [skills/SKL-03-power-apps.md](skills/SKL-03-power-apps.md) | approved |
| SKL-04 | tech-power-automate | [skills/SKL-04-power-automate.md](skills/SKL-04-power-automate.md) | approved |
| SKL-05 | tech-power-bi | [skills/SKL-05-power-bi.md](skills/SKL-05-power-bi.md) | approved |
| SKL-06 | tech-teams-apps | [skills/SKL-06-teams-apps.md](skills/SKL-06-teams-apps.md) | approved |
| SKL-07 | tech-atlassian-rest-api | [skills/SKL-07-atlassian-rest-api.md](skills/SKL-07-atlassian-rest-api.md) | approved |
| SKL-08 | tech-atlassian-automation | [skills/SKL-08-atlassian-automation.md](skills/SKL-08-atlassian-automation.md) | approved |
| SKL-09 | tech-nodejs | [skills/SKL-09-nodejs.md](skills/SKL-09-nodejs.md) | approved |
| SKL-10 | tech-typescript | [skills/SKL-10-typescript.md](skills/SKL-10-typescript.md) | approved |
| SKL-11 | tech-react | [skills/SKL-11-react.md](skills/SKL-11-react.md) | approved |
| SKL-12 | tech-hubspot | [skills/SKL-12-hubspot.md](skills/SKL-12-hubspot.md) | approved |
| SKL-13 | tech-docker | [skills/SKL-13-docker.md](skills/SKL-13-docker.md) | approved |
| PKG-01 | plugin-manifest | [packaging/PKG-01-plugin-manifest.md](packaging/PKG-01-plugin-manifest.md) | approved |
| PKG-02 | marketplace | [packaging/PKG-02-marketplace.md](packaging/PKG-02-marketplace.md) | approved |
| PKG-03 | spec-sync-check | [packaging/PKG-03-spec-sync-check.md](packaging/PKG-03-spec-sync-check.md) | approved |
| PKG-04 | versioning-changelog | [packaging/PKG-04-versioning-changelog.md](packaging/PKG-04-versioning-changelog.md) | approved |
| PKG-05 | budget-check | [packaging/PKG-05-budget-check.md](packaging/PKG-05-budget-check.md) | approved |
| RUL-01 | core-rules | [rules/RUL-01-core-rules.md](rules/RUL-01-core-rules.md) | approved |
| RUL-02 | security-baseline | [rules/RUL-02-security-baseline.md](rules/RUL-02-security-baseline.md) | approved |
| RUL-03 | conversation | [rules/RUL-03-conversation.md](rules/RUL-03-conversation.md) | approved |
| RUL-04 | review | [rules/RUL-04-review.md](rules/RUL-04-review.md) | approved |
| RUL-05 | process-elements | [rules/RUL-05-process-elements.md](rules/RUL-05-process-elements.md) | approved |
| RUL-06 | coordination | [rules/RUL-06-coordination.md](rules/RUL-06-coordination.md) | approved |
| TPL-01 | repo-template | [templates/TPL-01-repo-template.md](templates/TPL-01-repo-template.md) | approved |
| TPL-02 | document-conventions | [templates/TPL-02-document-conventions.md](templates/TPL-02-document-conventions.md) | approved |
| TPL-03 | project-documents | [templates/TPL-03-project-documents.md](templates/TPL-03-project-documents.md) | approved |
| TPL-04 | functional-documents | [templates/TPL-04-functional-documents.md](templates/TPL-04-functional-documents.md) | approved |
| TPL-05 | features-roles-lifecycles | [templates/TPL-05-features-roles-lifecycles.md](templates/TPL-05-features-roles-lifecycles.md) | approved |
| TPL-06 | technical-documents | [templates/TPL-06-technical-documents.md](templates/TPL-06-technical-documents.md) | approved |
| TPL-07 | review-report | [templates/TPL-07-review-report.md](templates/TPL-07-review-report.md) | approved |
| TPL-08 | checklists | [templates/TPL-08-checklists.md](templates/TPL-08-checklists.md) | approved |
| TPL-09 | technology-skill | [templates/TPL-09-technology-skill.md](templates/TPL-09-technology-skill.md) | approved |
| TPL-10 | release-documents | [templates/TPL-10-release-documents.md](templates/TPL-10-release-documents.md) | approved |
| TOL-01 | check-config | [tools/TOL-01-check-config.md](tools/TOL-01-check-config.md) | approved |
| TOL-02 | document-status | [tools/TOL-02-document-status.md](tools/TOL-02-document-status.md) | approved |
| TOL-04 | project-config | [tools/TOL-04-project-config.md](tools/TOL-04-project-config.md) | approved |
| TOL-05 | hook-common | [tools/TOL-05-hook-common.md](tools/TOL-05-hook-common.md) | approved |
| TOL-06 | inspect-structure | [tools/TOL-06-inspect-structure.md](tools/TOL-06-inspect-structure.md) | approved |
| TOL-07 | anonymize-data | [tools/TOL-07-anonymize-data.md](tools/TOL-07-anonymize-data.md) | approved |
| TOL-08 | redact-image | [tools/TOL-08-redact-image.md](tools/TOL-08-redact-image.md) | approved |
| TOL-09 | brief | [tools/TOL-09-brief.md](tools/TOL-09-brief.md) | approved |
| TOL-10 | check-docs | [tools/TOL-10-check-docs.md](tools/TOL-10-check-docs.md) | approved |
| TOL-11 | approval | [tools/TOL-11-approval.md](tools/TOL-11-approval.md) | approved |

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt: Ordner, IDs, Aufbau, Regeln; Verzeichnis mit 73 Bestandteilen |
| 0.1.1 | 2026-12-14 | B-05: Ordner `skills/` mit ID `SKL-nn` (einzelne SKL-Spezifikationen noch nicht geschrieben, KI-Umsetzung 9 Nr. 16); A-07: TPL-10 im Verzeichnis (74 Bestandteile) |
| 0.1.2 | 2026-12-14 | Regel: Erkenntnisse aus Testdurchläufen sind keine Quelle |
| 0.1.3 | 2026-12-14 | HOK-08 (Startaufruf der Hooks, Prüfung bei Sitzungsbeginn) im Verzeichnis (75 Bestandteile) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | SKL-01 bis SKL-13 im Verzeichnis (88 Bestandteile) |
| 1.1.0 | 2026-12-14 | TOL-09 (Startwerkzeug) im Verzeichnis (89 Bestandteile) |
| 1.2.0 | 2026-12-14 | TOL-10 (Formprüfung der Dokumente) im Verzeichnis (90 Bestandteile) |
| 1.3.0 | 2026-12-14 | PKG-05 (Zeichenbudgets und Dopplungen) im Verzeichnis (91 Bestandteile) |
| 1.4.0 | 2026-12-14 | DEC-002: Abnahme ohne vollständige Evals |
| 1.4.1 | 2026-12-14 | TOL-09, TOL-10 und PKG-05 freigegeben |
| 1.5.0 | 2026-12-16 | W-17: TOL-03 (set-status) entfällt, TOL-11 (approval) im Verzeichnis (91 Bestandteile); Status der geänderten Bestandteile auf `draft` (W-07, W-16 bis W-19); freigegeben durch den Projektleiter |
