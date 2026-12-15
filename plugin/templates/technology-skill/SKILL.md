---
name: {{SKILL_NAME}}
description: {{DESCRIPTION}}
status: draft
version: 0.2.0
date: 2026-12-15
---

# {{TECHNOLOGY}}

{{OVERVIEW}}

<!-- Vorlage eines Technologie-Skills (Fachwissen je Technologie). Name: tech-<technologie> (Kleinbuchstaben, Bindestriche). `description` im Kopf steuert das Laden und steht in jeder Sitzung im Kontext; sie ist kurz (höchstens etwa 200 Zeichen): Technologie, Stichworte, Abgrenzung zu Nachbar-Skills. Ein im Projekt angelegter Skill liegt unter .claude/skills/<name>/SKILL.md (/apptrellis:tech-add); er wird nach der Übernahme ins Plugin-Repo (/apptrellis:tech-promote) aus dem Projekt entfernt. Nicht hineingehören: Zugangsdaten, Secrets, Projektinhalte, Angaben einer Organisation (Umgebungen, Konventionen, vorhandene Lizenzen; sie stehen im Regelwerk-Profil). Der Skill fasst die öffentliche Dokumentation nicht zusammen: Kern sind die Abschnitte 3 bis 7 (wie die Methode auf der Plattform umgesetzt wird); was die Dokumentation erklärt, wird in Abschnitt 2 verlinkt und nur als Grenze oder Fallstrick für 3 bis 7 aufgenommen. Keine tagesaktuellen Angaben (Preise, Lizenzbedingungen, Versionsstände, Sicherheitshinweise): Sie werden bei Bedarf über die Quellen aus Abschnitt 2 abgerufen und in der Projektdokumentation festgehalten. Aussagen aus der Dokumentation nennen die Quelle aus Abschnitt 2; Unsicheres ist gekennzeichnet. Bei Technologien ohne Datenhaltung oder ohne Oberfläche nennen die Abschnitte 5 bis 7 „entfällt“ mit Begründung oder verweisen auf die Technologie, die die Aufgabe übernimmt. Kann-Abschnitte (zusammen als Abschnitt 8 nach Abschnitt 7; das Änderungsprotokoll ist immer der letzte Abschnitt, also 8 ohne und 9 mit Kann-Abschnitten): Fallstricke, Beispiele (neutral, erfunden), Prüffragen für den technology-expert. -->

## Inhalt

1. [Einsatzgebiet](#1-einsatzgebiet)
2. [Dokumentation](#2-dokumentation)
3. [Zugangsprüfung](#3-zugangsprüfung)
4. [Prototyp, Entwicklung, Test](#4-prototyp-entwicklung-test)
5. [Bausteine](#5-bausteine)
6. [Rechtemodell](#6-rechtemodell)
7. [Schemaänderungen und Rollback](#7-schemaänderungen-und-rollback)
8. [Änderungsprotokoll](#8-änderungsprotokoll)

## 1. Einsatzgebiet

<!-- Einsatzgebiet, grundsätzliche Stärken und Grenzen, Art des Lizenzmodells (z.B. quelloffen, Abonnement je Nutzer, nach Verbrauch) und Kostentreiber; Eignung nach Projektklasse (H: Betriebskosten nahe null). Keine Preise, Versionsstände oder Sicherheitshinweise. -->

{{USE_CASES}}

## 2. Dokumentation

<!-- Quellenverzeichnis: offizielle Dokumentation und Entwicklerdokumentation, je Verweis die Frage, die er beantwortet. Pflicht sind die Zeilen für Preise und Lizenzbedingungen, Versionen und Unterstützungszeiträume sowie Sicherheitshinweise; dort rufen Fachexperten tagesaktuelle Angaben ab. -->

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| {{DOC_TITLE}} | {{DOC_QUESTION}} | {{DOC_URL}} | {{DATE}} |
| Preise und Lizenzbedingungen | aktuelle Preise, Lizenzbedingungen | {{PRICING_URL}} | {{DATE}} |
| Versionen und Unterstützung | aktuelle Version, Unterstützungszeiträume, Änderungen | {{RELEASES_URL}} | {{DATE}} |
| Sicherheitshinweise | offene Sicherheitshinweise | {{SECURITY_URL}} | {{DATE}} |

## 3. Zugangsprüfung

<!-- Welche Werkzeuge und Zugangsdaten zu Beginn abzufragen sind (nie die Werte selbst); was bei fehlendem Zugang geschieht; wem der Zugang gehört (privat/Organisation), ist im Projekt festzuhalten (project-profile.md). Ausdrücklich nennen, wenn die Prüfung der Werkzeuge noch aussteht (Power Platform, HubSpot, Produktionsserver). -->

{{ACCESS_CHECK}}

## 4. Prototyp, Entwicklung, Test

<!-- Vorgaben für Prototyp, Entwicklung und Test auf dieser Plattform: Umgebung, Werkzeuge, Teststrategie, Oberflächentests. -->

{{DEVELOPMENT_GUIDELINES}}

## 5. Bausteine

<!-- Wie der Baustein-Katalog umgesetzt wird (wiederverwendbare Komponenten, Konfiguration je Modul) und woran der drift-checker Einzelstücke erkennt (mindestens ein Erkennungsmerkmal). -->

{{COMPONENTS}}

## 6. Rechtemodell

<!-- Wie die zentrale Zugriffsschicht umgesetzt wird (Durchsetzung auf dem Server, je Objekt) und woran der drift-checker Zugriffe an ihr vorbei erkennt (mindestens ein Erkennungsmerkmal). -->

{{ACCESS_LAYER}}

## 7. Schemaänderungen und Rollback

<!-- Wie Schemaänderungen rückwärtsverträglich erfolgen (erst erweitern, später aufräumen) und wie zurückgerollt wird. -->

{{SCHEMA_CHANGES}}

## 8. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
| 0.1.1 | 2026-12-14 | 3g: Nummerierung |
| 0.2.0 | 2026-12-15 | Keine Zusammenfassung der Dokumentation; Abschnitt 1 ohne tagesaktuelle Angaben; Abschnitt 2 als Quellenverzeichnis mit Pflichtzeilen für Preise, Versionen, Sicherheitshinweise |
