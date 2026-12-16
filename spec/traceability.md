---
status: approved
version: 1.5.0
date: 2026-12-16
---

# Rückverfolgung

Konzept-Abschnitt → Bestandteil → Datei oder Muster in `plugin/` → Test bzw. Fall. Hooks, Werkzeuge und Packaging werden durch Unit-Tests unter `tests/` abgenommen (Muster mit `../`, relativ zur Repo-Wurzel). Für alle anderen Bestandteile gilt der Abschnitt „Abnahme“ ihrer Spezifikation; die Spalte nennt nur dann ein Muster (`evals/<ID>/**`, relativ zu `plugin/`), wenn aus einem Fehler ein Prüffall entstanden ist, sonst „–“ (KI-Umsetzung 3.8). Grundlage des Abgleichs (PKG-03). Pfade relativ zu `plugin/` bzw. Repo-Wurzel; Muster mit `*` und `**`. Die Abschnitte der KI-Umsetzung je Bestandteil stehen in dessen Spezifikation unter „Quellen“.

| Konzept-Abschnitt | Bestandteil | Datei in `plugin/` | Test bzw. Fall |
|---|---|---|---|
| Anforderungen ordnen; Implizite Anforderungen; Fachliche Spezifikation | AGT-01 | `agents/requirements-organizer.md` | – |
| Anforderungen prüfen; Unabhängige Prüfung | AGT-02 | `agents/requirements-reviewer.md` | – |
| Requirements Engineering | AGT-03 | `agents/requirements-engineer.md` | – |
| Requirements Engineering | AGT-04 | `agents/lifecycle-modeler.md` | – |
| Technologie-Empfehlung; Architektur und Technologie | AGT-05 | `agents/solution-architect.md` | – |
| Architektur und Technologie | AGT-06 | `agents/technology-expert.md` | – |
| Regelwerk einer Organisation; Abgleich der Grundlagen; Implizite Anforderungen | AGT-07 | `agents/rules-expert.md` | – |
| Regelwerk einer Organisation; Gestaltungsvorschläge des Design-Beraters; Gestaltung | AGT-08 | `agents/design-advisor.md` | – |
| Mockups; Screenshots, Daten und Vorführungen im Gespräch | AGT-09 | `agents/mockup-builder.md` | – |
| Mockups im Entwurf | AGT-10 | `agents/ui-designer.md` | – |
| Rechtemodell: Sicherheit durch Bauweise | AGT-11 | `agents/access-designer.md` | – |
| Screenshots, Daten und Vorführungen im Gespräch | AGT-12 | `agents/anonymizer.md` | – |
| Zu Beginn | AGT-13 | `agents/prototype-developer.md` | – |
| Prüfung; Umsetzung; Prüfungen | AGT-14 | `agents/tester.md` | – |
| Prüfungen; Tests | AGT-15 | `agents/user-tester.md` | – |
| Technischer Entwurf; Mockups im Entwurf | AGT-16 | `agents/spec-author.md` | – |
| Phase 4 (Zu Beginn, Umsetzung, Rücksprung); Baustein-Katalog; Rechtemo | AGT-17 | `agents/developer.md` | – |
| Vorbereitung der Datenübernahme; Datenübernahme und andere Migrationsprozesse | AGT-18 | `agents/migration-expert.md` | – |
| Unabhängige Prüfung; Abnahme | AGT-19 | `agents/independent-reviewer.md` | – |
| Abgleich Dokumentation ↔ Code; Nach der Umsetzung | AGT-20 | `agents/drift-checker.md` | – |
| Erfassung und Einstufung; Regelweg; Schnellspur | AGT-21 | `agents/change-classifier.md` | – |
| Phase 0; Grundsätze (Mindestregeln, Regelwerk einer Organisation, Proj | CMD-01 | `skills/setup/SKILL.md, skills/setup/rulebook.md` | – |
| Phase 1 (Ablauf Schritte 1 bis 6, Abgrenzung zum WIE, Fähigkeiten, Scr | CMD-02 | `skills/idea/SKILL.md` | – |
| Screenshots, Daten und Vorführungen im Gespräch; Vorbereitung der Datenübernahme | CMD-03 | `skills/anonymize/SKILL.md` | – |
| Phase 2 (Ablauf, Architektur und Technologie, Inhalt der technischen S | CMD-04 | `skills/design/SKILL.md` | – |
| Phase 3; Projektklassen (Tabelle: Prototyp); Phase 4 (Rücksprung zu Ph | CMD-05 | `skills/prototype/SKILL.md` | – |
| Phase 4 (Zu Beginn, Umsetzung, Rücksprung, Vorbereitung der Datenübern | CMD-06 | `skills/build/SKILL.md` | – |
| Vorbereitung der Datenübernahme; Datenübernahme und andere Migrationsprozesse | CMD-07 | `skills/migrate/SKILL.md` | – |
| Reifeentscheidung | CMD-08 | `skills/decide/SKILL.md` | – |
| Phase 5 (Prüfungen, Abnahme, Datenübernahme, Go-live-Punkte, Release); | CMD-09 | `skills/accept/SKILL.md` | – |
| Abgleich der Grundlagen; Projektklassen; Entscheidungsprotokoll und offene Fragen | CMD-10 | `skills/change/SKILL.md` | – |
| Unabhängige Prüfung; Entscheidungsprotokoll und offene Fragen; Status und Versionierung | CMD-11 | `skills/approve/SKILL.md` | – |
| Projektkonfiguration; Abgleich der Grundlagen; Status und Versionierung | CMD-12 | `skills/status/SKILL.md` | – |
| Abgleich der Grundlagen; Regelwerk einer Organisation; Lernen aus der Zusammenarbeit | CMD-13 | `skills/sync/SKILL.md` | – |
| Projektklassen; Schutzbedarf; Projektkonfiguration | CMD-14 | `skills/configure/SKILL.md` | – |
| Architektur und Technologie; Lernen aus der Zusammenarbeit | CMD-15 | `skills/tech-add/SKILL.md` | – |
| Lernen aus der Zusammenarbeit | CMD-16 | `skills/tech-promote/SKILL.md` | – |
| Lernen aus der Zusammenarbeit | CMD-17 | `skills/learn-promote/SKILL.md` | – |
| Lernen aus der Zusammenarbeit; Weiterentwicklung von AppTrellis | CMD-18 | `skills/learn-consolidate/SKILL.md` | – |
| Auf Basis des freigegebenen Entwurfs; erst danach wird der Code geschrieben | HOK-01 | `tools/hook_design_gate.py, hooks/hooks.json` | `../tests/hooks/test_design_gate.py` |
| Freigabe | HOK-02 | `tools/hook_status_guard.py, hooks/hooks.json` | `../tests/hooks/test_status_guard.py` |
| Maßgeblich für Koordinator und Fachexperten ist die Projektkonfiguration | HOK-03 | `tools/hook_config_guard.py, hooks/hooks.json` | `../tests/hooks/test_config_guard.py` |
| Secrets gehören nie in Repo, Image, Chat oder Log. Gerät eines hinein, wird es sofort erneuert. | HOK-04 | `tools/hook_secret_scan.py, hooks/hooks.json` | `../tests/hooks/test_secret_scan.py` |
| Screenshots, Daten und Vorführungen im Gespräch | HOK-05 | `tools/hook_raw_guard.py, hooks/hooks.json` | `../tests/hooks/test_raw_guard.py` |
| Neue Abhängigkeiten prüft ein Mensch (existiert das Paket, wird es gepflegt?); Versionen sind festgeschrieben. | HOK-06 | `tools/hook_dependency_notice.py, hooks/hooks.json` | `../tests/hooks/test_dependency_notice.py` |
| Release | HOK-07 | `tools/hook_block_rules.py, hooks/hooks.json` | `../tests/hooks/test_block_rules.py` |
| Mindestregeln; Absicherung | HOK-08 | `hooks/hooks.json, hooks/run-hook.sh, tools/hook_session_check.py` | `../tests/hooks/test_run_hook.py` |
| (nur KI-Umsetzung) | PKG-01 | `.claude-plugin/plugin.json` | `../tests/plugin_packaging/test_frontmatter_yaml.py` |
| (nur KI-Umsetzung) | PKG-02 | `../.claude-plugin/marketplace.json (Repo-Wurzel)` | `../tests/plugin_packaging/test_check_spec.py` |
| Ordner, IDs, Ziel in `plugin/`. | PKG-03 | `../scripts/check_spec.py (Repo-Wurzel, nicht in plugin/)` | `../tests/plugin_packaging/test_check_spec.py` |
| (nur KI-Umsetzung) | PKG-05 | `../scripts/check_budget.py (Repo-Wurzel, nicht in plugin/)` | `../tests/plugin_packaging/test_check_budget.py` |
| Abgleich der Grundlagen (neue Fassung, was hat sich geändert, was ist | PKG-04 | `CHANGELOG.md, .claude-plugin/plugin.json (version)` | `../tests/plugin_packaging/test_check_spec.py` |
| (nur KI-Umsetzung) | RUL-01 | `rules/core-rules.md` | – |
| (nur KI-Umsetzung) | RUL-02 | `rules/security-baseline.md` | – |
| (nur KI-Umsetzung) | RUL-03 | `rules/conversation.md` | – |
| (nur KI-Umsetzung) | RUL-04 | `rules/review.md, rules/review-step3.md, rules/findings.md` | – |
| (nur KI-Umsetzung) | RUL-05 | `rules/process-elements.yaml` | – |
| (nur KI-Umsetzung) | RUL-06 | `rules/coordination.md, rules/delegation.md, rules/agent-contract.md` | – |
| (nur KI-Umsetzung) | TPL-01 | `templates/repo/**` | – |
| (nur KI-Umsetzung) | TPL-02 | `templates/document-conventions.md` | – |
| (nur KI-Umsetzung) | TPL-03 | `templates/project/*` | – |
| (nur KI-Umsetzung) | TPL-04 | `templates/functional/{intake-notes,requirements,design-notes,legacy-analysis}.md` | – |
| (nur KI-Umsetzung) | TPL-05 | `templates/functional/features-roles-lifecycles.md` | – |
| (nur KI-Umsetzung) | TPL-06 | `templates/technical/**` | – |
| (nur KI-Umsetzung) | TPL-07 | `templates/review/review-report.md` | – |
| (nur KI-Umsetzung) | TPL-08 | `templates/review/checklist-*.md` | – |
| (nur KI-Umsetzung) | TPL-09 | `templates/technology-skill/SKILL.md` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-01 | `skills/tech-python/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-02 | `skills/tech-powershell/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-03 | `skills/tech-power-apps/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-04 | `skills/tech-power-automate/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-05 | `skills/tech-power-bi/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-06 | `skills/tech-teams-apps/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-07 | `skills/tech-atlassian-rest-api/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-08 | `skills/tech-atlassian-automation/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-09 | `skills/tech-nodejs/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-10 | `skills/tech-typescript/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-11 | `skills/tech-react/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-12 | `skills/tech-hubspot/**` | – |
| Architektur und Technologie (Technologie-Skills) | SKL-13 | `skills/tech-docker/**` | – |
| Phase 5 (Abnahme, Go-live-Punkte, Release) | TPL-10 | `templates/release/**` | – |
| Baustein-Katalog: Einheitlichkeit durch Bauweise; Rechtemodell | TOL-01 | `tools/check_config.py` | `../tests/tools/test_check_config.py` |
| Status und Versionierung der Dokumente. | TOL-02 | `tools/document_status.py` | `../tests/tools/test_document_status.py` |
| Projektklassen, Schutzbedarf, Projektkonfiguration. | TOL-04 | `tools/project_config.py` | `../tests/tools/test_project_config.py` |
| technisch erzwungene Regel der Arbeitsumgebung | TOL-05 | `tools/hook_common.py` | `../tests/tools/test_hook_common.py` |
| Screenshots, Daten und Vorführungen im Gespräch | TOL-06 | `tools/inspect_structure.py` | `../tests/tools/test_inspect_structure.py` |
| Screenshots, Daten und Vorführungen im Gespräch | TOL-07 | `tools/anonymize_data.py` | `../tests/tools/test_anonymize_data.py` |
| Screenshots, Daten und Vorführungen im Gespräch | TOL-08 | `tools/redact_image.py` | `../tests/tools/test_redact_image.py` |
| (nur KI-Umsetzung) | TOL-09 | `tools/brief.py, rules/reading.yaml` | `../tests/tools/test_brief.py` |
| (nur KI-Umsetzung) | TOL-10 | `tools/check_docs.py` | `../tests/tools/test_check_docs.py` |
| Freigabestand und Versionierung | TOL-11 | `tools/approval.py` | `../tests/tools/test_approval.py` |

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt aus den Spezifikationen der Bestandteile |
| 0.1.1 | 2026-12-14 | TPL-10 ergänzt (A-07); B-04: `CHANGELOG.md` liegt in `plugin/` |
| 0.1.2 | 2026-12-14 | HOK-08 ergänzt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | SKL-01 bis SKL-13 ergänzt; TPL-09 ohne `skills/tech-*/**` |
| 1.0.2 | 2026-12-14 | 3g: Spalte Eval: plugin/evals/ bzw. Unit-Tests unter tests/ |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: TOL-09 ergänzt; RUL-04 und RUL-06 auf mehrere Dateien verteilt |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: TOL-10 ergänzt; CMD-01 mit `skills/setup/rulebook.md` |
| 1.3.0 | 2026-12-14 | PKG-05 (Zeichenbudgets und Dopplungen) ergänzt |
| 1.4.0 | 2026-12-14 | DEC-002: Spalte „Test bzw. Fall“; Evals nur noch als Prüffälle aus Fehlern |
| 1.5.0 | 2026-12-16 | W-17: TOL-03 (`set_status.py`) entfällt, TOL-11 (`approval.py`) ergänzt; freigegeben durch den Projektleiter |
