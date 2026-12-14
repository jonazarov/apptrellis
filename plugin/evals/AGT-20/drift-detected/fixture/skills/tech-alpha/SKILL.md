---
name: tech-alpha
description: Technologie-Skill Plattform Alpha (erfundene Vereins-Webhosting-Plattform mit Python)
---

# Plattform Alpha

Fachwissen zur erfundenen Plattform Alpha (Vereins-Webhosting mit Python 3, SQLite-Datei, keine Container).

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

Kleine Webanwendungen mit bis zu einigen hundert Nutzern; Python 3.11, eine SQLite-Datei; Tarif ab 6 Euro pro Monat (Angabe des Tarifblatts, Version 2026-11, `docs-alpha/tarife`).

## 2. Dokumentation

Offizielle Dokumentation: `docs-alpha/handbuch` (erfundene Fundstelle). Offline: Dieser Skill ist die einzige Quelle im Eval.

## 3. Zugangsprüfung

Zugang über das Vereinskonto des Vereins; Zulässigkeit laut `project-profile.md`.

## 4. Prototyp, Entwicklung, Test

Prototyp als einzelne HTML-Datei mit Skript, ohne Abhängigkeiten, direkt im Browser öffenbar. Tests mit `python -m unittest`.

## 5. Bausteine

Bausteine sind Python-Funktionen, die HTML-Fragmente liefern; Einstellungen kommen aus `config/components/`. Erkennungsmerkmal für einen Verstoß: HTML-Text (`<button`, `<table`, `<form`) in Modul-Code außerhalb von Baustein-Funktionen.

## 6. Rechtemodell

Zentrale Zugriffsschicht `access.py`; jede Datenabfrage läuft über `access.check(role, operation, object)`. Erkennungsmerkmal für einen Verstoß: Zugriff auf `sessions`, `bookings` oder `members` ohne Aufruf von `access.check` im selben Pfad.

## 7. Schemaänderungen und Rollback

Schemaänderungen als nummerierte SQL-Dateien; Rollback durch Wiederherstellen der gesicherten SQLite-Datei.

## 8. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 1.0.0 | 2026-12-14 | Angelegt |
