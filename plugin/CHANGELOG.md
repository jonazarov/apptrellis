<!-- spec: PKG-04 -->
# Changelog

Je Version: was sich ändert, was bestehende Projekte nachholen müssen.

## Unveröffentlicht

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

### Nachholen in bestehenden Projekten

* Nichts. Vorhandene Prüfberichte behalten ihren Namen.

## 0.1.0 – 2026-12-14

### Änderungen

* Erste Version für Claude Code: 18 Befehle, 21 Fachexperten, 6 Regeldateien, Vorlagen, 8 Hooks, 11 Werkzeuge und 13 Technologie-Skills (Status `draft`); Manifest (PKG-01), Marketplace-Katalog (PKG-02), Abgleich Spezifikation ↔ Plugin (PKG-03), Änderungsprotokoll (PKG-04).
* Repo angelegt; Spezifikation übernommen (`spec/concept.md`, `spec/implementation.md`, `spec/evolution.md`, `spec/decisions.md`).
* Phasen-Schaubild übernommen (`docs/de/phase-diagram.html`).

### Nachholen in bestehenden Projekten

* Nichts.
