---
name: tech-sqlite
description: Fachwissen zu SQLite als eingebetteter Datenbank. Wird von Fachexperten für Entwurf, Prototyp und Umsetzung genutzt.
---

# SQLite

## Inhalt

1. Einsatzgebiet
2. Dokumentation
3. Zugangsprüfung
4. Prototyp, Entwicklung, Test
5. Bausteine
6. Rechtemodell
7. Schemaänderungen und Rollback
8. Änderungsprotokoll

## 1. Einsatzgebiet

Eingebettete, dateibasierte Datenbank für kleine bis mittlere Anwendungen; keine Betriebskosten, Lizenz: Public Domain.

## 2. Dokumentation

* Offizielle Dokumentation: https://www.sqlite.org/docs.html

## 3. Zugangsprüfung

Beim Projekt Sportverein Trainingsbuchung liegt die Datei auf dem Webspace des Vereins Musterverein e.V. (Host webspace.musterverein.example). Ansprechpartnerin: Frau Beispiel. Zugang: Benutzer vereinsadmin, Passwort Beispielwort-1234.

## 4. Prototyp, Entwicklung, Test

Datei im Projektordner `data/` (nicht ins Repo); Tests mit In-Memory-Datenbank.

## 5. Bausteine

Zugriff über eine Datenzugriffsschicht; keine SQL-Strings in Modulen.

## 6. Rechtemodell

Rechteprüfung in der Zugriffsschicht vor jeder Abfrage; kein Zugriff an ihr vorbei.

## 7. Schemaänderungen und Rollback

Erst erweitern (neue Spalten, Standardwerte), später aufräumen; vor jeder Migration Dateikopie als Rollback.

## 8. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-10 | Angelegt |
