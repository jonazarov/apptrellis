---
status: approved
version: 1.2.0
date: 2026-12-15
---

# TPL-09 Technologie-Skill: Vorlage und initiale Skills

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Auslöser und Voraussetzungen](#3-auslöser-und-voraussetzungen)
4. [Gliederung der Vorlage](#4-gliederung-der-vorlage)
5. [Initiale Technologie-Skills](#5-initiale-technologie-skills)
6. [Regeln und Grenzen](#6-regeln-und-grenzen)
7. [Abnahme](#7-abnahme)
8. [Annahmen und offene Punkte](#8-annahmen-und-offene-punkte)
9. [Änderungsprotokoll](#9-änderungsprotokoll)

## 1. Zweck

Vorlage für einen Technologie-Skill (Fachwissen je Technologie) mit den sieben Punkten der KI-Umsetzung, und Liste der Technologie-Skills, die die erste Version des Plugins enthält. Ziel in `plugin/`: `templates/technology-skill/SKILL.md` (Vorlage); die Skills selbst unter `skills/tech-<name>/SKILL.md` (jeder mit eigener Spezifikation `SKL-nn` in `spec/components/skills/`; noch nicht geschrieben, KI-Umsetzung 9 Nr. 16, B-05).

## 2. Quellen

KI-Umsetzung 3.5 (Inhalt, Nutzung, Lebenszyklus), 3.5.1 (Initiale Ausstattung), 3.1, 3.4 (`technology-expert`), 3.3 (`tech-add`, `tech-promote`), 9 Nr. 5. Konzept: Phase 2 (Architektur und Technologie).

## 3. Auslöser und Voraussetzungen

* **Anlegen:** `/apptrellis:tech-add` fragt die sieben Punkte ab, recherchiert die Dokumentation, legt den Skill im Projekt unter `.claude/skills/` nach dieser Vorlage an und lässt ihn prüfen; sofort nutzbar, wird am Projekt erprobt.
* **Übernehmen:** `/apptrellis:tech-promote` erstellt einen Pull Request ins Plugin-Repo mit erhöhter Versionsnummer; Merge durch einen Menschen; danach Projektkopie entfernen.
* **Nutzung:** Der Koordinator übergibt dem Fachexperten die passenden Skills; für Plattformvergleiche startet er den `technology-expert` je Technologie parallel. Fehlt ein Skill, schlägt er `tech-add` vor.
* Voraussetzung: Zugangsdaten und Zugriff auf weitere Dokumentation hinter Zugangsdaten werden zu Beginn geklärt (Konzept, Phase 2); sie werden nie im Skill gespeichert.

## 4. Gliederung der Vorlage

Ein Skill fasst die öffentliche Dokumentation nicht zusammen (KI-Umsetzung 3.5): Kern sind die Abschnitte 3 bis 7, die festhalten, wie die Methode auf der Plattform umgesetzt wird. Was die offizielle Dokumentation erklärt, wird in Abschnitt 2 verlinkt statt nacherzählt; aufgenommen wird es nur als Grenze oder Fallstrick für die Abschnitte 3 bis 7.

Der Skill ist eine `SKILL.md` im Format der Plattform (Frontmatter mit Name und Beschreibung; die Beschreibung steuert das Laden, steht in jeder Sitzung im Kontext und ist deshalb kurz: höchstens etwa 200 Zeichen mit Technologie, Stichworten und Abgrenzung) mit Kopf nach TPL-02 (Status, Version, Datum, Änderungsprotokoll). Sieben Pflichtabschnitte in dieser Reihenfolge:

| Nr. | Abschnitt | Inhalt |
|---|---|---|
| 1 | Einsatzgebiet | Einsatzgebiet, grundsätzliche Stärken und Grenzen, Art des Lizenzmodells (z.B. quelloffen, Abonnement je Nutzer, nach Verbrauch) und Kostentreiber; Eignung nach Projektklasse (H: Betriebskosten nahe null). Keine Preise, Versionsstände oder Sicherheitshinweise |
| 2 | Dokumentation | Quellenverzeichnis: Verweise auf die offizielle Dokumentation und Entwicklerdokumentation mit Abrufdatum, je Verweis die Frage, die er beantwortet; ausdrücklich die Quellen für Preise und Lizenzbedingungen, Versionen und Unterstützungszeiträume sowie Sicherheitshinweise (dort werden tagesaktuelle Angaben bei Bedarf abgerufen, KI-Umsetzung 3.5) |
| 3 | Zugangsprüfung | welche Werkzeuge und Zugangsdaten zu Beginn abzufragen sind; was bei fehlendem Zugang geschieht; Hinweis, wem der Zugang gehört (privat/Organisation) ist im Projekt festzuhalten |
| 4 | Prototyp, Entwicklung, Test | Vorgaben für Prototyp, Entwicklung und Test auf dieser Plattform (Umgebung, Werkzeuge, Teststrategie, Oberflächentests) |
| 5 | Bausteine | wie der Baustein-Katalog umgesetzt wird (wiederverwendbare Komponenten, Konfiguration je Modul) und woran der `drift-checker` Einzelstücke erkennt |
| 6 | Rechtemodell | wie die zentrale Zugriffsschicht umgesetzt wird (Durchsetzung auf dem Server, je Objekt) und woran der `drift-checker` Zugriffe an ihr vorbei erkennt |
| 7 | Schemaänderungen und Rollback | wie Schemaänderungen rückwärtsverträglich erfolgen (erst erweitern, später aufräumen) und wie zurückgerollt wird |

Kann-Abschnitte: Fallstricke, Beispiele (neutral, erfunden), Prüffragen für den `technology-expert`. Sie stehen zusammen als Abschnitt 8 nach Abschnitt 7; das Änderungsprotokoll ist immer der letzte Abschnitt (8 ohne, 9 mit Kann-Abschnitten).

Ein Skill im Status `draft` wird bei seiner ersten Nutzung in einem Projekt vom `independent-reviewer` mit der Prüfliste TK (TPL-08) geprüft, bevor Ergebnisse auf ihm aufbauen (RUL-06). Korrekturen und die Freigabe (`approved`) erfolgen im Plugin-Repo.

Nicht in den Skill gehören: Angaben einer Organisation (Umgebungen, Konventionen, vorhandene Lizenzen; sie stehen im Regelwerk-Profil) und projektbezogene Angaben (Projektdokumentation).

Bei Technologien ohne Datenhaltung oder ohne Oberfläche (z.B. Skriptsprachen) gilt: Abschnitte 5 bis 7 nennen „entfällt“ mit Begründung oder verweisen auf die Technologie, die die Aufgabe übernimmt (Annahme).

## 5. Initiale Technologie-Skills

Die erste Version des Plugins enthält Technologie-Skills für (KI-Umsetzung 3.5.1, 13 Einträge):

| Nr. | Technologie | Ordner in `skills/` (Annahme) |
|---|---|---|
| 1 | Python | `tech-python` |
| 2 | PowerShell | `tech-powershell` |
| 3 | Microsoft Power Apps | `tech-power-apps` |
| 4 | Microsoft Power Automate | `tech-power-automate` |
| 5 | Microsoft Power BI | `tech-power-bi` |
| 6 | Microsoft Teams Apps | `tech-teams-apps` |
| 7 | Atlassian REST API | `tech-atlassian-rest-api` |
| 8 | Atlassian Automatisierungen | `tech-atlassian-automation` |
| 9 | Node.js | `tech-nodejs` |
| 10 | TypeScript | `tech-typescript` |
| 11 | React | `tech-react` |
| 12 | HubSpot | `tech-hubspot` |
| 13 | Docker | `tech-docker` |

Docker ist aufgenommen (A-11; wird in Phase 3/4 für die lokale Zielumgebung gebraucht); der leere Punkt der Quelle ist gestrichen. Die Schreibweise „Power Apps“ und der Titel „Ausstattung“ sind in KI-Umsetzung 3.5.1 korrigiert (B-17).

## 6. Regeln und Grenzen

* Ein Skill enthält keine Zugangsdaten, keine Secrets, keine Projektinhalte und keine Inhalte einer Organisation.
* Tagesaktuelle Angaben (Preise und Lizenzbedingungen, Versionen und Unterstützungszeiträume, Sicherheitshinweise) stehen nicht im Skill, sondern werden bei Bedarf über die Quellen aus Abschnitt 2 abgerufen und in der Projektdokumentation festgehalten (KI-Umsetzung 3.5).
* Aussagen, die sich auf die Dokumentation stützen (z.B. Grenzen, Art des Lizenzmodells), nennen die Quelle aus Abschnitt 2; Unsicheres ist gekennzeichnet.
* Für Werkzeuge zu Power Platform, HubSpot und Produktionsserver steht die Prüfung noch aus (KI-Umsetzung 9 Nr. 5); die Zugangsprüfung (Abschnitt 3) nennt das ausdrücklich.
* Ein im Projekt angelegter Skill wird nach der Übernahme ins Plugin-Repo aus dem Projekt entfernt; Änderungen am Plugin gehen nur über `spec/` → `plugin/` → `plugin/CHANGELOG.md` (KI-Umsetzung 3.8).

## 7. Abnahme

* Die Vorlage enthält genau die sieben Pflichtabschnitte in der genannten Reihenfolge.
* Jeder initiale Skill (Abschnitt 5) hat alle sieben Abschnitte (oder „entfällt“ mit Grund), ein Quellenverzeichnis zur offiziellen Dokumentation mit den Quellen für Preise, Versionen und Sicherheitshinweise, und eine Beschreibung im Frontmatter, die das Laden steuert.
* Kein Skill enthält Preise, Versionsstände oder Sicherheitshinweise und keine Zusammenfassung dessen, was die verlinkte Dokumentation erklärt.
* Abschnitt 5 und 6 eines jeden Skills sind so konkret, dass der `drift-checker` danach Einzelstücke und Zugriffe an der Zugriffsschicht vorbei erkennen kann (mindestens ein Erkennungsmerkmal je Punkt).
* Kein Skill enthält Secrets oder Organisationsdaten.
* Ein mit `tech-add` angelegter Skill besteht die Prüfung nach dieser Vorlage, bevor er als nutzbar gilt.

## 8. Annahmen und offene Punkte

* Annahme: Ordnernamen `tech-<technologie>`.
* Erledigt (A-11): Der leere Punkt der Liste ist gestrichen, Docker aufgenommen (`tech-docker`).
* Erledigt (B-17): Tippfehler „Auststattung“ und „Power App“ in KI-Umsetzung 3.5.1 korrigiert.
* Erledigt (2026-12-14): Die Skill-Spezifikationen SKL-01 bis SKL-13 liegen unter `spec/components/skills/`; die Nummern entsprechen der Liste in Abschnitt 5.
* Offen: Wie ein Skill auf Plattformen ohne Skill-Format (Codex) abgebildet wird, regelt `spec/platforms.md`.

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-11 (Docker, leerer Punkt), B-04 (`plugin/CHANGELOG.md`), B-05 (`SKL-nn`, `tech-<name>`), B-17 (Tippfehler) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | SKL-01 bis SKL-13 geschrieben; Muster `skills/tech-*/**` an die SKL-Spezifikationen abgegeben |
| 1.0.2 | 2026-12-14 | 3g: Nummerierung der Kann-Abschnitte; Prüfung bei erster Nutzung |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: kurze Beschreibung im Frontmatter (höchstens etwa 200 Zeichen); Fachexperten lesen nur die benötigten Punkte |
| 1.2.0 | 2026-12-15 | Keine Zusammenfassung der öffentlichen Dokumentation: Abschnitt 1 ohne tagesaktuelle Angaben, Abschnitt 2 als Quellenverzeichnis mit Quellen für Preise, Versionen und Sicherheitshinweise; Abnahme ergänzt (KI-Umsetzung 3.5); freigegeben durch den Projektleiter |
