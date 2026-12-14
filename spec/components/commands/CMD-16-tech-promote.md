---
status: approved
version: 1.0.0
date: 2026-12-14
---

# CMD-16 `/apptrellis:tech-promote`

Ziel in `plugin/`: `skills/tech-promote/SKILL.md`

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Ablauf](#ablauf)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Modellklasse und Werkzeuge](#modellklasse-und-werkzeuge)
9. [Abnahme](#abnahme)
10. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)
11. [Änderungsprotokoll](#änderungsprotokoll)

## Zweck

Stufe 2 des Lebenszyklus eines Technologie-Skills: einen am Projekt erprobten Skill per Pull Request ins Plugin-Repo übernehmen, mit erhöhter Versionsnummer. Den Merge bestätigt ein Mensch; danach wird die Projektkopie entfernt.

## Quellen

* Konzept: „Lernen aus der Zusammenarbeit“ (Zurückführen wie Technologie-Skills); Mindestregeln 5, 7; Weiterentwicklung von AppTrellis.
* KI-Umsetzung: 3.3 (`tech-promote`, letzter Absatz), 3.5 (Lebenszyklus Stufe 2, Hintergrund), 3.8 (Änderungsweg: erst `spec/`, dann `plugin/` und `docs/`, `plugin/CHANGELOG.md`), 8 (GitHub CLI für Pull Requests).
* Plattformbegriff „Pull Request anlegen“ (`spec/platforms.md`).

## Auslöser und Voraussetzungen

* Auslöser: Befehl des Projektleiters, wenn ein mit `tech-add` angelegter Skill erprobt ist.
* Voraussetzungen: Projektkopie des Skills im Projektordner für Skills; Zugriff auf das Plugin-Repo (`jonazarov/apptrellis`) und die GitHub CLI (von `setup` geprüft). Fehlt eines: melden, nichts annehmen.
* Wird kein Skill genannt, bietet der Befehl die Projekt-Skills zur Auswahl an.

## Eingaben

* Gemeinsame Startschritte (KI-Umsetzung 3.3, letzter Absatz): Einordnung, Status der Dokumente, offene Fragen, Entscheidungen, Regelentscheidungen, Lücken und Ausnahmen, `ways-of-working.md`, Projektkonfiguration lesen; fehlende Voraussetzungen melden, statt Annahmen zu treffen.
* Pflichtlektüre: der Skill (Projektkopie), Vorlage „Technologie-Skill“ und deren Prüfliste, `rules/core-rules.md`, `spec/components/README.md` des Plugin-Repos.
* Nachschlagen: `plugin/.claude-plugin/plugin.json` (Version), `plugin/CHANGELOG.md`, Konzept und KI-Umsetzung des Plugin-Repos.
* Angaben des Projektleiters: Bestätigung der Übernahme, Art der Versionserhöhung (Annahme A1), Ablage der Arbeitskopie des Plugin-Repos.

## Ablauf

1. **Startschritte.** Gemeinsame Startschritte ausführen (Annahme A2: keine Eröffnung und kein Sitzungsziel).
2. **Skill auswählen und Reife klären.** Rückfrage mit Optionen: Wurde der Skill am Projekt erprobt? Welche Korrekturen sind eingeflossen?
3. **Allgemeingültigkeit prüfen.** Der Skill darf nichts Projektbezogenes, Organisationsspezifisches, keine Personendaten und keine Zugangsdaten enthalten. Fundstellen werden entfernt oder in Regelwerk-Profil bzw. Projektdokumentation verschoben; Änderungen an der Projektkopie legt der Koordinator dem Projektleiter vor. Der `independent-reviewer` kann mit leerem Kontext prüfen lassen (Annahme A3).
4. **Arbeitskopie des Plugin-Repos beschaffen.** Fork bzw. Klon außerhalb des Projektordners (Ort: Rückfrage; Annahme A4). Das Projekt-Repo wird nicht verändert, bis die Übernahme bestätigt ist.
5. **Documentation first.** In der Arbeitskopie zuerst `spec/`: Spezifikation des Skills bzw. Ergänzung der Übersicht der Technologie-Skills (Format: offener Punkt O1), Verzeichnis in `spec/components/README.md`, Änderungsprotokoll und Version dort; danach `plugin/skills/<technologie>/SKILL.md`, `docs/` (deutsch und englisch, soweit zutreffend) und `plugin/CHANGELOG.md` (Eintrag: was sich ändert, was bestehende Projekte nachholen müssen).
6. **Version erhöhen.** In `plugin/.claude-plugin/plugin.json` die Version erhöhen (neuer Skill: Minor-Erhöhung; Annahme A1) und, wo nötig, in weiteren Manifesten, damit alle Fassungen übereinstimmen.
7. **Abgleich Spezifikation ↔ Plugin.** Das Abgleich-Skript (Spezifikationsbestandteil PKG) ausführen; fehlende oder verwaiste Teile beheben. Evals für den Skill ergänzen, soweit vorgesehen.
8. **Vorlage und Bestätigung.** Dem Projektleiter wird gezeigt: geänderte Dateien (Pfade im Plugin-Repo), Versionsnummer, Changelog-Eintrag, Zusammenfassung des Pull Requests. Ausdrückliche Zustimmung zum Anlegen erforderlich.
9. **Pull Request anlegen.** Zweig im Plugin-Repo, Commit, Pull Request mit erhöhter Versionsnummer; Beschreibung nach den Vorgaben des Plugin-Repos. Merge nicht durch den Befehl; ihn bestätigt ein Mensch (Mindestregel 5).
10. **Projektkopie entfernen.** Nach dem Merge und nachdem das Plugin im Projekt aktualisiert wurde (Bestätigung durch den Projektleiter, Annahme A5) wird die Projektkopie des Skills entfernt; der Plugin-Skill ersetzt sie. Vor dem Löschen ausdrückliche Rückfrage mit Nennung der Pfade. Bis dahin bleibt die Projektkopie bestehen.
11. **Abschluss.** Folge-Befehle je mit Zweck: `/apptrellis:sync` (neue Fassung abgleichen), `/apptrellis:status`.

Rückfragen und Freigaben: Reife (2), Änderungen am Skill (3), Ort der Arbeitskopie (4), Anlegen des Pull Requests (8), Entfernen der Projektkopie (10).

## Ergebnisse

* Pull Request im Plugin-Repo: Skill, Spezifikation, Dokumentation, `plugin/CHANGELOG.md`, erhöhte Version.
* Nach Merge und Bestätigung: Projektkopie entfernt.
* Rückbericht an den Koordinator: Adresse des Pull Requests, Version, Stand der Entfernung der Projektkopie.

## Regeln und Grenzen

* Geltende Regeln: `rules/core-rules.md`, `rules/review.md`, `rules/conversation.md`.
* Kein Merge, kein Release-Tag durch den Befehl. Keine Secrets, keine echten Personendaten, keine Projekt- oder Organisationsinhalte im Pull Request.
* Der Änderungsweg gilt: erst `spec/`, dann `plugin/`, `docs/`, `plugin/CHANGELOG.md`; eine Version und ein Änderungsprotokoll für alles.
* Es werden nur Dateien des betreffenden Skills und der zugehörigen Spezifikation angefasst.
* Ohne ausdrückliche Zustimmung wird nichts nach außen gesendet.

## Modellklasse und Werkzeuge

Beauftragter Fachexperte (optional): `independent-reviewer` (hoch, nur Bericht). Werkzeuge: Datei lesen und schreiben, Befehl ausführen (Git, GitHub CLI, Python-Abgleich), „Pull Request anlegen“, Rückfrage mit Optionen.

## Abnahme

* Der Pull Request enthält die Änderung an `spec/` vor bzw. gemeinsam mit `plugin/` und `docs/`, einen Eintrag in `plugin/CHANGELOG.md` und eine gegenüber dem Stand erhöhte Version.
* Der übernommene Skill enthält keine Projekt-, Organisations- oder Personendaten und keine Zugangsdaten.
* Es wird nichts gemergt und kein Tag gesetzt; vor dem Anlegen des Pull Requests liegt eine ausdrückliche Zustimmung vor.
* Die Projektkopie wird erst nach Merge und Bestätigung und nach ausdrücklicher Rückfrage entfernt.
* Der Abgleich Spezifikation ↔ Plugin meldet keine fehlenden oder verwaisten Teile.

## Annahmen und offene Punkte

* A1: Ein neuer Skill erhöht die Minor-Version; die Quelle sagt nur „erhöhte Versionsnummer“.
* A2: Kein Phasen-Befehl: keine Eröffnung und kein Sitzungsziel.
* A3: Prüfung durch den `independent-reviewer` ist optional.
* A4: Der Projektleiter hat Schreibrechte am Plugin-Repo oder arbeitet über einen Fork.
* A5: Der Befehl erkennt den Merge nicht selbständig, sondern fragt den Projektleiter.
* O1: Erledigt (B-05): Technologie-Skills werden unter `spec/components/skills/` mit ID `SKL-nn` spezifiziert (Ziel `plugin/skills/tech-<name>/SKILL.md`); Format der einzelnen SKL-Spezifikation bleibt mit CMD-15 abzustimmen (KI-Umsetzung 9 Nr. 16).
* O2: „Danach wird die Projektkopie entfernt“ (KI-Umsetzung 3.5) ist zeitlich nicht bestimmt; hier: nach Merge.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-04 (`plugin/CHANGELOG.md`), B-05 (Ordner `skills/`, O1 erledigt) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
