<!-- spec: PKG-04 -->
# Changelog

Je Version: was sich ändert, was bestehende Projekte nachholen müssen.

## Unveröffentlicht

## 0.4.0 – 2026-12-16

### Änderungen

* Freigabestand je Phasenschritt statt Status je Datei: Freigegeben wird ein Schritt (fachliche Grundlagen, Mockups der allgemeinen Richtung, fachliche Spezifikation, Technologie-Empfehlung, Grundlagen, Baustein-Mockups, Module, Oberflächen-Mockups, Entwurf gesamt). Der Stand steht in `docs/00-project/approvals.yaml` mit den freigegebenen Dateien und ihrer Prüfsumme; die Datei schreibt nur das neue Werkzeug `tools/approval.py` (TOL-11). Weicht eine Datei seit der Freigabe ab, gilt der Schritt als geändert. `tools/set_status.py` entfällt.
* Dokumente tragen keinen `status` mehr im Kopf, nur Version und Datum; Mockups und Dateien unter `config/` tragen weder Status noch Version.
* `approve` gibt einen Phasenschritt frei. Bei einem geänderten Schritt zeigt die Vorlage nur die geänderten Dateien; setzen sie nur Entscheidungen des Projektleiters um, entfällt die erneute unabhängige Prüfung (außer in Variante E).
* Die Sperre vor dem Code prüft die Tore `functional-spec` und `design` am Inhalt der Dateien: Eine Änderung nach der Freigabe sperrt, bis der Schritt erneut freigegeben ist. Mockups zählen nicht zum Tor.
* Mindestregel 2 lautet: „Jeder Phasenschritt trägt einen Freigabestand; Fachexperten setzen nur auf freigegebenen Ständen auf.“
* `idea`: fachliches Rollenkonzept als letzter Teil von Schritt 2 (Matrix Rolle × Objekt × Operation mit Sichtbarkeit, Abgrenzung der Rollen, Vorschlag zur Vereinfachung); Schritt 3 prüft es mit (Prüfliste IN-10 bis IN-12). Entfällt bei nur einer fachlichen Rolle.
* Mockups des Entwurfs liegen getrennt: Bausteine in `docs/02-technical/mockups/components/`, Oberflächen in `docs/02-technical/mockups/surfaces/`. Damit steht der Umfang der beiden Mockup-Schritte fest; ein neues Mockup fällt als Änderung des Schritts auf.
* `design`: Übersicht `docs/02-technical/mockups/index.html` über alle Oberflächen. Der Projektleiter sieht sie zuerst und entscheidet, ob er selbst prüft oder ein Fachexperte; eine von der Projektkonfiguration vorgeschriebene Prüfung bleibt.
* `change`: Jeder Change entsteht auf einem eigenen Zweig `change/<CHG-ID>`; `main` zeigt den veröffentlichten Stand. `accept` führt den Zweig nach Bestätigung zusammen.
* `migrate` nennt in Phase 5 den Ort für Probelauf und Lauf mit echten Daten (freigegebene Umgebung der Organisation) oder erfragt ihn und trägt ihn in `project-profile.md` unter „Umgebungen“ ein.
* `status` zeigt den Freigabestand je Phasenschritt; `sync` meldet fehlende Schritte und übernimmt auf Wunsch den alten Status aus den Dokumentköpfen.

### Nachholen in bestehenden Projekten

* Freigabestand: vor der nächsten Änderung an freigegebenen Dokumenten `/apptrellis:sync` aufrufen und die Übernahme bestätigen (`tools/approval.py import-legacy`). Für Schritte, deren Dokumente alle `approved` tragen, entsteht ein Eintrag in `docs/00-project/approvals.yaml`; die Dokumente bleiben unverändert. Ohne Übernahme gilt der Status im Kopf weiter. Der `status` im Kopf entfällt jeweils, wenn ein Dokument ohnehin bearbeitet wird. In `docs/00-project/ways-of-working.md` einen Satz dazu festhalten.
* Mockups des Entwurfs: `/apptrellis:sync` schlägt die Zuordnung der Dateien aus `docs/02-technical/mockups/` vor und verschiebt sie nach Zustimmung nach `components/` und `surfaces/`, samt Verweisen. Das geschieht vor der Übernahme des Freigabestands. Für die Sperre vor dem Code ist es ohne Belang.
* Rollenkonzept: `docs/01-functional/features-roles-lifecycles.md` hat einen neuen Abschnitt 4 „Rollenkonzept“; die Übersicht der Lücken wird Abschnitt 5. Bei mehr als einer fachlichen Rolle über `/apptrellis:idea` nachholen oder bewusst auslassen (`DEC`).
* Projekte in Phase 6: Offene Changes auf einen Zweig `change/<CHG-ID>` legen; neue Changes legt `/apptrellis:change` selbst dort an.
* Übersicht der Oberflächen-Mockups (`index.html`): entsteht beim nächsten Auftrag an den `ui-designer`; kein eigenes Nachholen nötig.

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
