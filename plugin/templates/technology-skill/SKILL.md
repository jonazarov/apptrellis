---
name: {{SKILL_NAME}}
description: {{DESCRIPTION}}
status: draft
version: 0.1.1
date: 2026-12-14
---

# {{TECHNOLOGY}}

{{OVERVIEW}}

<!-- Vorlage eines Technologie-Skills (Fachwissen je Technologie). Name: tech-<technologie> (Kleinbuchstaben, Bindestriche). `description` im Kopf steuert das Laden: sie nennt die Technologie und wann der Skill zu laden ist (z.B. bei Plattformvergleich, Prototyp, Entwicklung, Test, Entwurf von Bausteinen oder Rechtemodell auf dieser Technologie). Ein im Projekt angelegter Skill liegt unter .claude/skills/<name>/SKILL.md (/apptrellis:tech-add); er wird nach der Übernahme ins Plugin-Repo (/apptrellis:tech-promote) aus dem Projekt entfernt. Nicht hineingehören: Zugangsdaten, Secrets, Projektinhalte, Angaben einer Organisation (Umgebungen, Konventionen, vorhandene Lizenzen; sie stehen im Regelwerk-Profil). Fakten (Preise, Lizenzen, Grenzen) tragen eine Quelle mit Abrufdatum; Unsicheres ist gekennzeichnet. Bei Technologien ohne Datenhaltung oder ohne Oberfläche nennen die Abschnitte 5 bis 7 „entfällt“ mit Begründung oder verweisen auf die Technologie, die die Aufgabe übernimmt. Kann-Abschnitte (zusammen als Abschnitt 8 nach Abschnitt 7; das Änderungsprotokoll ist immer der letzte Abschnitt, also 8 ohne und 9 mit Kann-Abschnitten): Fallstricke, Beispiele (neutral, erfunden), Prüffragen für den technology-expert. -->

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

<!-- Einsatzgebiet, Stärken, Grenzen, Lizenzmodell und Betriebskosten; Eignung nach Projektklasse (H: Betriebskosten nahe null). -->

{{USE_CASES}}

## 2. Dokumentation

<!-- Verweise auf die offizielle Dokumentation und Entwicklerdokumentation (Links mit Abrufdatum); Version(en) der Technologie, auf die sich der Skill bezieht. -->

| Quelle | Link | Abrufdatum |
|---|---|---|
| {{DOC_TITLE}} | {{DOC_URL}} | {{DATE}} |

Bezogene Version(en): {{TECHNOLOGY_VERSIONS}}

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
