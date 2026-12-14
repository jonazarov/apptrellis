---
status: draft
version: 0.1.3
date: 2026-12-14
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
10. **Abnahme:** prüfbare Kriterien, aus denen die Evals entstehen.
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
| AGT-01 | requirements-organizer | [agents/AGT-01-requirements-organizer.md](agents/AGT-01-requirements-organizer.md) | draft |
| AGT-02 | requirements-reviewer | [agents/AGT-02-requirements-reviewer.md](agents/AGT-02-requirements-reviewer.md) | draft |
| AGT-03 | requirements-engineer | [agents/AGT-03-requirements-engineer.md](agents/AGT-03-requirements-engineer.md) | draft |
| AGT-04 | lifecycle-modeler | [agents/AGT-04-lifecycle-modeler.md](agents/AGT-04-lifecycle-modeler.md) | draft |
| AGT-05 | solution-architect | [agents/AGT-05-solution-architect.md](agents/AGT-05-solution-architect.md) | draft |
| AGT-06 | technology-expert | [agents/AGT-06-technology-expert.md](agents/AGT-06-technology-expert.md) | draft |
| AGT-07 | rules-expert | [agents/AGT-07-rules-expert.md](agents/AGT-07-rules-expert.md) | draft |
| AGT-08 | design-advisor | [agents/AGT-08-design-advisor.md](agents/AGT-08-design-advisor.md) | draft |
| AGT-09 | mockup-builder | [agents/AGT-09-mockup-builder.md](agents/AGT-09-mockup-builder.md) | draft |
| AGT-10 | ui-designer | [agents/AGT-10-ui-designer.md](agents/AGT-10-ui-designer.md) | draft |
| AGT-11 | access-designer | [agents/AGT-11-access-designer.md](agents/AGT-11-access-designer.md) | draft |
| AGT-12 | anonymizer | [agents/AGT-12-anonymizer.md](agents/AGT-12-anonymizer.md) | draft |
| AGT-13 | prototype-developer | [agents/AGT-13-prototype-developer.md](agents/AGT-13-prototype-developer.md) | draft |
| AGT-14 | tester | [agents/AGT-14-tester.md](agents/AGT-14-tester.md) | draft |
| AGT-15 | user-tester | [agents/AGT-15-user-tester.md](agents/AGT-15-user-tester.md) | draft |
| AGT-16 | spec-author | [agents/AGT-16-spec-author.md](agents/AGT-16-spec-author.md) | draft |
| AGT-17 | developer | [agents/AGT-17-developer.md](agents/AGT-17-developer.md) | draft |
| AGT-18 | migration-expert | [agents/AGT-18-migration-expert.md](agents/AGT-18-migration-expert.md) | draft |
| AGT-19 | independent-reviewer | [agents/AGT-19-independent-reviewer.md](agents/AGT-19-independent-reviewer.md) | draft |
| AGT-20 | drift-checker | [agents/AGT-20-drift-checker.md](agents/AGT-20-drift-checker.md) | draft |
| AGT-21 | change-classifier | [agents/AGT-21-change-classifier.md](agents/AGT-21-change-classifier.md) | draft |
| CMD-01 | setup | [commands/CMD-01-setup.md](commands/CMD-01-setup.md) | draft |
| CMD-02 | idea | [commands/CMD-02-idea.md](commands/CMD-02-idea.md) | draft |
| CMD-03 | anonymize | [commands/CMD-03-anonymize.md](commands/CMD-03-anonymize.md) | draft |
| CMD-04 | design | [commands/CMD-04-design.md](commands/CMD-04-design.md) | draft |
| CMD-05 | prototype | [commands/CMD-05-prototype.md](commands/CMD-05-prototype.md) | draft |
| CMD-06 | build | [commands/CMD-06-build.md](commands/CMD-06-build.md) | draft |
| CMD-07 | migrate | [commands/CMD-07-migrate.md](commands/CMD-07-migrate.md) | draft |
| CMD-08 | decide | [commands/CMD-08-decide.md](commands/CMD-08-decide.md) | draft |
| CMD-09 | accept | [commands/CMD-09-accept.md](commands/CMD-09-accept.md) | draft |
| CMD-10 | change | [commands/CMD-10-change.md](commands/CMD-10-change.md) | draft |
| CMD-11 | approve | [commands/CMD-11-approve.md](commands/CMD-11-approve.md) | draft |
| CMD-12 | status | [commands/CMD-12-status.md](commands/CMD-12-status.md) | draft |
| CMD-13 | sync | [commands/CMD-13-sync.md](commands/CMD-13-sync.md) | draft |
| CMD-14 | configure | [commands/CMD-14-configure.md](commands/CMD-14-configure.md) | draft |
| CMD-15 | tech-add | [commands/CMD-15-tech-add.md](commands/CMD-15-tech-add.md) | draft |
| CMD-16 | tech-promote | [commands/CMD-16-tech-promote.md](commands/CMD-16-tech-promote.md) | draft |
| CMD-17 | learn-promote | [commands/CMD-17-learn-promote.md](commands/CMD-17-learn-promote.md) | draft |
| CMD-18 | learn-consolidate | [commands/CMD-18-learn-consolidate.md](commands/CMD-18-learn-consolidate.md) | draft |
| HOK-01 | design-gate | [hooks/HOK-01-design-gate.md](hooks/HOK-01-design-gate.md) | draft |
| HOK-02 | status-guard | [hooks/HOK-02-status-guard.md](hooks/HOK-02-status-guard.md) | draft |
| HOK-03 | config-guard | [hooks/HOK-03-config-guard.md](hooks/HOK-03-config-guard.md) | draft |
| HOK-04 | secret-scan | [hooks/HOK-04-secret-scan.md](hooks/HOK-04-secret-scan.md) | draft |
| HOK-05 | raw-guard | [hooks/HOK-05-raw-guard.md](hooks/HOK-05-raw-guard.md) | draft |
| HOK-06 | dependency-notice | [hooks/HOK-06-dependency-notice.md](hooks/HOK-06-dependency-notice.md) | draft |
| HOK-07 | block-rules | [hooks/HOK-07-block-rules.md](hooks/HOK-07-block-rules.md) | draft |
| HOK-08 | python-guard | [hooks/HOK-08-python-guard.md](hooks/HOK-08-python-guard.md) | draft |
| PKG-01 | plugin-manifest | [packaging/PKG-01-plugin-manifest.md](packaging/PKG-01-plugin-manifest.md) | draft |
| PKG-02 | marketplace | [packaging/PKG-02-marketplace.md](packaging/PKG-02-marketplace.md) | draft |
| PKG-03 | spec-sync-check | [packaging/PKG-03-spec-sync-check.md](packaging/PKG-03-spec-sync-check.md) | draft |
| PKG-04 | versioning-changelog | [packaging/PKG-04-versioning-changelog.md](packaging/PKG-04-versioning-changelog.md) | draft |
| RUL-01 | core-rules | [rules/RUL-01-core-rules.md](rules/RUL-01-core-rules.md) | draft |
| RUL-02 | security-baseline | [rules/RUL-02-security-baseline.md](rules/RUL-02-security-baseline.md) | draft |
| RUL-03 | conversation | [rules/RUL-03-conversation.md](rules/RUL-03-conversation.md) | draft |
| RUL-04 | review | [rules/RUL-04-review.md](rules/RUL-04-review.md) | draft |
| RUL-05 | process-elements | [rules/RUL-05-process-elements.md](rules/RUL-05-process-elements.md) | draft |
| RUL-06 | coordination | [rules/RUL-06-coordination.md](rules/RUL-06-coordination.md) | draft |
| TPL-01 | repo-template | [templates/TPL-01-repo-template.md](templates/TPL-01-repo-template.md) | draft |
| TPL-02 | document-conventions | [templates/TPL-02-document-conventions.md](templates/TPL-02-document-conventions.md) | draft |
| TPL-03 | project-documents | [templates/TPL-03-project-documents.md](templates/TPL-03-project-documents.md) | draft |
| TPL-04 | functional-documents | [templates/TPL-04-functional-documents.md](templates/TPL-04-functional-documents.md) | draft |
| TPL-05 | features-roles-lifecycles | [templates/TPL-05-features-roles-lifecycles.md](templates/TPL-05-features-roles-lifecycles.md) | draft |
| TPL-06 | technical-documents | [templates/TPL-06-technical-documents.md](templates/TPL-06-technical-documents.md) | draft |
| TPL-07 | review-report | [templates/TPL-07-review-report.md](templates/TPL-07-review-report.md) | draft |
| TPL-08 | checklists | [templates/TPL-08-checklists.md](templates/TPL-08-checklists.md) | draft |
| TPL-09 | technology-skill | [templates/TPL-09-technology-skill.md](templates/TPL-09-technology-skill.md) | draft |
| TPL-10 | release-documents | [templates/TPL-10-release-documents.md](templates/TPL-10-release-documents.md) | draft |
| TOL-01 | check-config | [tools/TOL-01-check-config.md](tools/TOL-01-check-config.md) | draft |
| TOL-02 | document-status | [tools/TOL-02-document-status.md](tools/TOL-02-document-status.md) | draft |
| TOL-03 | set-status | [tools/TOL-03-set-status.md](tools/TOL-03-set-status.md) | draft |
| TOL-04 | project-config | [tools/TOL-04-project-config.md](tools/TOL-04-project-config.md) | draft |
| TOL-05 | hook-common | [tools/TOL-05-hook-common.md](tools/TOL-05-hook-common.md) | draft |
| TOL-06 | inspect-structure | [tools/TOL-06-inspect-structure.md](tools/TOL-06-inspect-structure.md) | draft |
| TOL-07 | anonymize-data | [tools/TOL-07-anonymize-data.md](tools/TOL-07-anonymize-data.md) | draft |
| TOL-08 | redact-image | [tools/TOL-08-redact-image.md](tools/TOL-08-redact-image.md) | draft |

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt: Ordner, IDs, Aufbau, Regeln; Verzeichnis mit 73 Bestandteilen |
| 0.1.1 | 2026-12-14 | B-05: Ordner `skills/` mit ID `SKL-nn` (einzelne SKL-Spezifikationen noch nicht geschrieben, KI-Umsetzung 9 Nr. 16); A-07: TPL-10 im Verzeichnis (74 Bestandteile) |
| 0.1.2 | 2026-12-14 | Regel: Erkenntnisse aus Testdurchläufen sind keine Quelle |
| 0.1.3 | 2026-12-14 | HOK-08 (Startaufruf der Hooks, Prüfung bei Sitzungsbeginn) im Verzeichnis (75 Bestandteile) |
