<!-- spec: PKG-04 -->
# Changelog

Je Version: was sich ändert, was bestehende Projekte nachholen müssen.

## Unveröffentlicht

## 0.3.0 – 2026-12-15

### Änderungen

* `sync` prüft zuerst, ob in der Quelle des Marketplaces eine neuere Fassung des Plugins vorliegt (`tools/brief.py update`, Release-Tags), und führt die Befehle zur Aktualisierung nach Rückfrage aus oder nennt sie zur Ausführung im Terminal (CMD-13, TOL-09).

### Nachholen in bestehenden Projekten

* Nichts.

## 0.2.0 – 2026-12-15

### Änderungen

* Einheitliche Benennung der Prüfberichte: `docs/03-review/<JJJJ-MM-TT>-<art>[-<gegenstand>].md` (`rules/review.md`).
* Neue Prüfliste `templates/review/checklist-technology-skill.md`; Technologie-Skills im Status `draft` werden bei ihrer ersten Nutzung in einem Projekt geprüft (`rules/coordination.md`).
* Technologie-Skill-Vorlage: Kann-Abschnitte stehen zusammen als Abschnitt 8, das Änderungsprotokoll ist immer der letzte Abschnitt.
* `setup` nennt für die Anonymisierung von Bildern das Programm Tesseract mit den Sprachdaten `deu` und `eng`; `redact_image.py` findet Tesseract auch in einer Installation nur für den Nutzer (Windows).
* Marketplace mit Beschreibung; README mit Installationszeile.
* Evals unter `plugin/evals/`: 136 Fälle für Befehle, Fachexperten, Regeln, Vorlagen und Technologie-Skills (Format `claude plugin eval`), mit Start- und Fortsetzungsfällen für dialogische Befehle. Hooks und Werkzeuge werden weiter über die Unit-Tests unter `tests/` abgenommen.
* Technologie-Skills Docker, HubSpot, React und TypeScript: Kann-Abschnitte als Abschnitt 8 nummeriert.
* `change-classifier` legt genau eine Einstufung fest (im Zweifel die höhere) und nennt eine zweite nur als Zweifel.
* `drift-checker` prüft alle Punkte der Prüfliste Abgleich (AB-1 bis AB-7).
* `accept`: Der Abgleich Dokumentation ↔ Code ist zusätzlich Punkt der Go-live-Liste.
* Weniger Pflichtlektüre je Befehl: Jeder Befehl beginnt mit `tools/brief.py start <befehl>`; die Ausgabe nennt den Stand des Projekts in Kurzform und die Leseliste nach `rules/reading.yaml`. Register unter `docs/00-project/` und `rules/process-elements.yaml` werden nicht mehr vorab gelesen.
* Regeln nach Leser getrennt: `rules/delegation.md` (Aufträge an Fachexperten), `rules/findings.md` (Prüfaufträge, Umgang mit Befunden), `rules/review-step3.md` (Phase 1, Schritt 3), `rules/agent-contract.md` (Regeln für alle Fachexperten, statt Abschnitten aus `rules/coordination.md`).
* Kürzere Befehle und Fachexperten: Die Pflichtlektüre aus dem Plugin steht nur in der Datei des Fachexperten, der Auftrag nennt die Dateien des Projekts; Regeln und Verbote, die Regeldateien oder Hooks festlegen, werden nicht wiederholt; kurze Beschreibungen der Fachexperten.
* Neues Werkzeug `tools/check_docs.py` prüft die Form der Dokumente unter `docs/`; `templates/document-conventions.md` dient nur noch zum Nachschlagen.
* `setup`: Schritt „Regelwerk zuschalten“ steht in `skills/setup/rulebook.md`; lokale Programme prüft `tools/brief.py doctor`.
* `learn-consolidate` liest die Spezifikation gezielt über `spec/traceability.md`.
* Abnahme ohne vollständige Evals (DEC-002): Die vorab erzeugten Prüffälle unter `evals/` sind entfernt; ein Prüffall entsteht nur noch aus einem Fehler in der Nutzung. `learn-promote` meldet auch Fehler im Plugin, `learn-consolidate` korrigiert sie mit Unit-Test oder Prüffall.
* Schlank bleiben: `scripts/check_budget.py` (Plugin-Repo) prüft Zeichenbudgets und Dopplungen; `tech-promote` und `learn-consolidate` führen es aus; Prüfliste für Technologie-Skills mit Grenzen für Umfang und Beschreibung.
* Technologie-Skills: Fachexperten lesen nur die im Auftrag genannten Punkte (`tools/brief.py tech`); kürzere Beschreibungen im Kopf; ein Skill im Status `draft` wird je Fassung und Projekt nur einmal geprüft.
* Technologie-Skills ohne Zusammenfassung der öffentlichen Dokumentation und ohne tagesaktuelle Angaben: Abschnitt 1 nennt Art des Lizenzmodells und Kostentreiber statt Preisen, Abschnitt 2 ist ein Quellenverzeichnis mit den Quellen für Preise, Versionen und Sicherheitshinweise (Vorlage, Prüfliste TK-2, `tech-add`). Preise, Lizenzbedingungen und Versionen ruft der `technology-expert` bzw. `solution-architect` bei der Technologie-Empfehlung tagesaktuell ab; `build` prüft vor dem ersten Code einer Technologie und vor neuen Abhängigkeiten Version und Sicherheitshinweise und hält sie in der technischen Spezifikation fest.
* Plugin-Repo: `scripts/check_spec.py` prüft die Versionserhöhung ohne `--base` gegen den neuesten Release-Tag `v<x.y.z>` (PKG-03); nach jeder Freigabe wird die Versionserhöhung geprüft (PKG-04, `CLAUDE.md`). Erste Release-Tags `v0.1.0` und `v0.2.0`.
* Die 13 mitgelieferten Technologie-Skills sind angeglichen (Version 0.2.0): Preise, Kontingente, Versionsstände und datierte Sicherheitshinweise entfernt, Abschnitt 2 als Quellenverzeichnis mit Pflichtquellen.

### Nachholen in bestehenden Projekten

* Vorhandene Prüfberichte behalten ihren Namen.
* Im Projekt angelegte Technologie-Skills (`.claude/skills/tech-*`): Preise, Versionsstände und Sicherheitshinweise aus Abschnitt 1 und 2 entfernen und Abschnitt 2 um die Quellen für Preise, Versionen und Sicherheitshinweise ergänzen, spätestens vor `/apptrellis:tech-promote`.

## 0.1.0 – 2026-12-14

### Änderungen

* Erste Version für Claude Code: 18 Befehle, 21 Fachexperten, 6 Regeldateien, Vorlagen, 8 Hooks, 11 Werkzeuge und 13 Technologie-Skills (Status `draft`); Manifest (PKG-01), Marketplace-Katalog (PKG-02), Abgleich Spezifikation ↔ Plugin (PKG-03), Änderungsprotokoll (PKG-04).
* Repo angelegt; Spezifikation übernommen (`spec/concept.md`, `spec/implementation.md`, `spec/evolution.md`, `spec/decisions.md`).
* Phasen-Schaubild übernommen (`docs/de/phase-diagram.html`).

### Nachholen in bestehenden Projekten

* Nichts.
