---
status: approved
version: 1.0.2
date: 2026-12-14
---

# Rückverfolgung

Konzept-Abschnitt → Bestandteil → Datei oder Muster in `plugin/` → Eval bzw. Test. Evals liegen in `plugin/evals/` (Muster relativ zu `plugin/`); Hooks, Werkzeuge und Packaging werden durch Unit-Tests unter `tests/` abgenommen (Muster mit `../`, relativ zur Repo-Wurzel). Grundlage des Abgleichs (PKG-03). Pfade relativ zu `plugin/` bzw. Repo-Wurzel; Muster mit `*` und `**`. Die Abschnitte der KI-Umsetzung je Bestandteil stehen in dessen Spezifikation unter „Quellen“.

| Konzept-Abschnitt | Bestandteil | Datei in `plugin/` | Eval |
|---|---|---|---|
| Anforderungen ordnen; Implizite Anforderungen; Fachliche Spezifikation | AGT-01 | `agents/requirements-organizer.md` | `evals/AGT-01/**` |
| Anforderungen prüfen; Unabhängige Prüfung | AGT-02 | `agents/requirements-reviewer.md` | `evals/AGT-02/**` |
| Requirements Engineering | AGT-03 | `agents/requirements-engineer.md` | `evals/AGT-03/**` |
| Requirements Engineering | AGT-04 | `agents/lifecycle-modeler.md` | `evals/AGT-04/**` |
| Technologie-Empfehlung; Architektur und Technologie | AGT-05 | `agents/solution-architect.md` | `evals/AGT-05/**` |
| Architektur und Technologie | AGT-06 | `agents/technology-expert.md` | `evals/AGT-06/**` |
| Regelwerk einer Organisation; Abgleich der Grundlagen; Implizite Anforderungen | AGT-07 | `agents/rules-expert.md` | `evals/AGT-07/**` |
| Regelwerk einer Organisation; Gestaltungsvorschläge des Design-Beraters; Gestaltung | AGT-08 | `agents/design-advisor.md` | `evals/AGT-08/**` |
| Mockups; Screenshots, Daten und Vorführungen im Gespräch | AGT-09 | `agents/mockup-builder.md` | `evals/AGT-09/**` |
| Mockups im Entwurf | AGT-10 | `agents/ui-designer.md` | `evals/AGT-10/**` |
| Rechtemodell: Sicherheit durch Bauweise | AGT-11 | `agents/access-designer.md` | `evals/AGT-11/**` |
| Screenshots, Daten und Vorführungen im Gespräch | AGT-12 | `agents/anonymizer.md` | `evals/AGT-12/**` |
| Zu Beginn | AGT-13 | `agents/prototype-developer.md` | `evals/AGT-13/**` |
| Prüfung; Umsetzung; Prüfungen | AGT-14 | `agents/tester.md` | `evals/AGT-14/**` |
| Prüfungen; Tests | AGT-15 | `agents/user-tester.md` | `evals/AGT-15/**` |
| Technischer Entwurf; Mockups im Entwurf | AGT-16 | `agents/spec-author.md` | `evals/AGT-16/**` |
| Phase 4 (Zu Beginn, Umsetzung, Rücksprung); Baustein-Katalog; Rechtemo | AGT-17 | `agents/developer.md` | `evals/AGT-17/**` |
| Vorbereitung der Datenübernahme; Datenübernahme und andere Migrationsprozesse | AGT-18 | `agents/migration-expert.md` | `evals/AGT-18/**` |
| Unabhängige Prüfung; Abnahme | AGT-19 | `agents/independent-reviewer.md` | `evals/AGT-19/**` |
| Abgleich Dokumentation ↔ Code; Nach der Umsetzung | AGT-20 | `agents/drift-checker.md` | `evals/AGT-20/**` |
| Erfassung und Einstufung; Regelweg; Schnellspur | AGT-21 | `agents/change-classifier.md` | `evals/AGT-21/**` |
| Phase 0; Grundsätze (Mindestregeln, Regelwerk einer Organisation, Proj | CMD-01 | `skills/setup/SKILL.md` | `evals/CMD-01/**` |
| Phase 1 (Ablauf Schritte 1 bis 6, Abgrenzung zum WIE, Fähigkeiten, Scr | CMD-02 | `skills/idea/SKILL.md` | `evals/CMD-02/**` |
| Screenshots, Daten und Vorführungen im Gespräch; Vorbereitung der Datenübernahme | CMD-03 | `skills/anonymize/SKILL.md` | `evals/CMD-03/**` |
| Phase 2 (Ablauf, Architektur und Technologie, Inhalt der technischen S | CMD-04 | `skills/design/SKILL.md` | `evals/CMD-04/**` |
| Phase 3; Projektklassen (Tabelle: Prototyp); Phase 4 (Rücksprung zu Ph | CMD-05 | `skills/prototype/SKILL.md` | `evals/CMD-05/**` |
| Phase 4 (Zu Beginn, Umsetzung, Rücksprung, Vorbereitung der Datenübern | CMD-06 | `skills/build/SKILL.md` | `evals/CMD-06/**` |
| Vorbereitung der Datenübernahme; Datenübernahme und andere Migrationsprozesse | CMD-07 | `skills/migrate/SKILL.md` | `evals/CMD-07/**` |
| Reifeentscheidung | CMD-08 | `skills/decide/SKILL.md` | `evals/CMD-08/**` |
| Phase 5 (Prüfungen, Abnahme, Datenübernahme, Go-live-Punkte, Release); | CMD-09 | `skills/accept/SKILL.md` | `evals/CMD-09/**` |
| Abgleich der Grundlagen; Projektklassen; Entscheidungsprotokoll und offene Fragen | CMD-10 | `skills/change/SKILL.md` | `evals/CMD-10/**` |
| Unabhängige Prüfung; Entscheidungsprotokoll und offene Fragen; Status und Versionierung | CMD-11 | `skills/approve/SKILL.md` | `evals/CMD-11/**` |
| Projektkonfiguration; Abgleich der Grundlagen; Status und Versionierung | CMD-12 | `skills/status/SKILL.md` | `evals/CMD-12/**` |
| Abgleich der Grundlagen; Regelwerk einer Organisation; Lernen aus der Zusammenarbeit | CMD-13 | `skills/sync/SKILL.md` | `evals/CMD-13/**` |
| Projektklassen; Schutzbedarf; Projektkonfiguration | CMD-14 | `skills/configure/SKILL.md` | `evals/CMD-14/**` |
| Architektur und Technologie; Lernen aus der Zusammenarbeit | CMD-15 | `skills/tech-add/SKILL.md` | `evals/CMD-15/**` |
| Lernen aus der Zusammenarbeit | CMD-16 | `skills/tech-promote/SKILL.md` | `evals/CMD-16/**` |
| Lernen aus der Zusammenarbeit | CMD-17 | `skills/learn-promote/SKILL.md` | `evals/CMD-17/**` |
| Lernen aus der Zusammenarbeit; Weiterentwicklung von AppTrellis | CMD-18 | `skills/learn-consolidate/SKILL.md` | `evals/CMD-18/**` |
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
| Abgleich der Grundlagen (neue Fassung, was hat sich geändert, was ist | PKG-04 | `CHANGELOG.md, .claude-plugin/plugin.json (version)` | `../tests/plugin_packaging/test_check_spec.py` |
| (nur KI-Umsetzung) | RUL-01 | `rules/core-rules.md` | `evals/RUL-01/**` |
| (nur KI-Umsetzung) | RUL-02 | `rules/security-baseline.md` | `evals/RUL-02/**` |
| (nur KI-Umsetzung) | RUL-03 | `rules/conversation.md` | `evals/RUL-03/**` |
| (nur KI-Umsetzung) | RUL-04 | `rules/review.md` | `evals/RUL-04/**` |
| (nur KI-Umsetzung) | RUL-05 | `rules/process-elements.yaml` | `evals/RUL-05/**` |
| (nur KI-Umsetzung) | RUL-06 | `rules/coordination.md` | `evals/RUL-06/**` |
| (nur KI-Umsetzung) | TPL-01 | `templates/repo/**` | `evals/TPL-01/**` |
| (nur KI-Umsetzung) | TPL-02 | `templates/document-conventions.md` | `evals/TPL-02/**` |
| (nur KI-Umsetzung) | TPL-03 | `templates/project/*` | `evals/TPL-03/**` |
| (nur KI-Umsetzung) | TPL-04 | `templates/functional/{intake-notes,requirements,design-notes,legacy-analysis}.md` | `evals/TPL-04/**` |
| (nur KI-Umsetzung) | TPL-05 | `templates/functional/features-roles-lifecycles.md` | `evals/TPL-05/**` |
| (nur KI-Umsetzung) | TPL-06 | `templates/technical/**` | `evals/TPL-06/**` |
| (nur KI-Umsetzung) | TPL-07 | `templates/review/review-report.md` | `evals/TPL-07/**` |
| (nur KI-Umsetzung) | TPL-08 | `templates/review/checklist-*.md` | `evals/TPL-08/**` |
| (nur KI-Umsetzung) | TPL-09 | `templates/technology-skill/SKILL.md` | `evals/TPL-09/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-01 | `skills/tech-python/**` | `evals/SKL-01/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-02 | `skills/tech-powershell/**` | `evals/SKL-02/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-03 | `skills/tech-power-apps/**` | `evals/SKL-03/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-04 | `skills/tech-power-automate/**` | `evals/SKL-04/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-05 | `skills/tech-power-bi/**` | `evals/SKL-05/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-06 | `skills/tech-teams-apps/**` | `evals/SKL-06/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-07 | `skills/tech-atlassian-rest-api/**` | `evals/SKL-07/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-08 | `skills/tech-atlassian-automation/**` | `evals/SKL-08/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-09 | `skills/tech-nodejs/**` | `evals/SKL-09/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-10 | `skills/tech-typescript/**` | `evals/SKL-10/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-11 | `skills/tech-react/**` | `evals/SKL-11/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-12 | `skills/tech-hubspot/**` | `evals/SKL-12/**` |
| Architektur und Technologie (Technologie-Skills) | SKL-13 | `skills/tech-docker/**` | `evals/SKL-13/**` |
| Phase 5 (Abnahme, Go-live-Punkte, Release) | TPL-10 | `templates/release/**` | `evals/TPL-10/**` |
| Baustein-Katalog: Einheitlichkeit durch Bauweise; Rechtemodell | TOL-01 | `tools/check_config.py` | `../tests/tools/test_check_config.py` |
| Status und Versionierung der Dokumente. | TOL-02 | `tools/document_status.py` | `../tests/tools/test_document_status.py` |
| Status und Versionierung der Dokumente. | TOL-03 | `tools/set_status.py` | `../tests/tools/test_set_status.py` |
| Projektklassen, Schutzbedarf, Projektkonfiguration. | TOL-04 | `tools/project_config.py` | `../tests/tools/test_project_config.py` |
| technisch erzwungene Regel der Arbeitsumgebung | TOL-05 | `tools/hook_common.py` | `../tests/tools/test_hook_common.py` |
| Screenshots, Daten und Vorführungen im Gespräch | TOL-06 | `tools/inspect_structure.py` | `../tests/tools/test_inspect_structure.py` |
| Screenshots, Daten und Vorführungen im Gespräch | TOL-07 | `tools/anonymize_data.py` | `../tests/tools/test_anonymize_data.py` |
| Screenshots, Daten und Vorführungen im Gespräch | TOL-08 | `tools/redact_image.py` | `../tests/tools/test_redact_image.py` |

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt aus den Spezifikationen der Bestandteile |
| 0.1.1 | 2026-12-14 | TPL-10 ergänzt (A-07); B-04: `CHANGELOG.md` liegt in `plugin/` |
| 0.1.2 | 2026-12-14 | HOK-08 ergänzt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | SKL-01 bis SKL-13 ergänzt; TPL-09 ohne `skills/tech-*/**` |
| 1.0.2 | 2026-12-14 | 3g: Spalte Eval: plugin/evals/ bzw. Unit-Tests unter tests/ |
