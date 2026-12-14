---
status: approved
version: 1.0.0
date: 2026-12-14
---

# Datenmodell Hallenbuchung

Objekte der Hallenbuchung.

## Inhalt

1. [Objekte](#1-objekte)
2. [Beziehungen und Abhängigkeiten](#2-beziehungen-und-abhängigkeiten)
3. [Integritätsregeln](#3-integritätsregeln)
4. [Schemaänderungen](#4-schemaänderungen)
5. [Bestandsdaten-Zuordnung](#5-bestandsdaten-zuordnung)
6. [Änderungsprotokoll](#6-änderungsprotokoll)

## 1. Objekte

| Objekt | Felder |
|---|---|
| Buchung | Mitglied, Hallenzeit, Stand |
| Hallenzeit | Wochentag, Beginn, Ende, Hallenfelder, Stand |
| Konto | Name, E-Mail, Rolle |

## 2. Beziehungen und Abhängigkeiten

Buchung verweist auf Hallenzeit und Konto.

## 3. Integritätsregeln

Eine Hallenzeit mit bestätigten Buchungen wird nicht gelöscht.

## 4. Schemaänderungen

Versionierte Migrationsskripte.

## 5. Bestandsdaten-Zuordnung

Entfällt.

## 6. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
