---
status: draft
version: 0.1.3
date: 2026-12-14
---

# Fachliche Spezifikation Hallenbuchung

Fachliche Spezifikation (WAS) der Hallenbuchung.

## Inhalt

1. [Ausgangslage und Ziel](#1-ausgangslage-und-ziel)
2. [Kern-Features und unterstützende Features](#2-kern-features-und-unterstützende-features)
3. [Begriffe](#3-begriffe)
4. [Fachliche Rollen](#4-fachliche-rollen)
5. [Fachliche Lebenszyklen](#5-fachliche-lebenszyklen)
6. [Anforderungen](#6-anforderungen)
7. [Berechtigungen](#7-berechtigungen)
8. [Nicht-funktionale Anforderungen](#8-nicht-funktionale-anforderungen)
9. [Daten](#9-daten)
10. [Änderungsprotokoll](#10-änderungsprotokoll)

## 1. Ausgangslage und Ziel

Mitglieder buchen bisher per Zettel; Ziel ist die Buchung über eine Anwendung mit Bestätigung durch Trainer.

## 2. Kern-Features und unterstützende Features

Kern: K-1 Trainingszeit buchen, K-2 Buchung bestätigen, K-3 Hallenzeiten pflegen. Unterstützend: U-1 Anmelden, U-2 Benachrichtigen.

## 3. Begriffe

* **Hallenzeit:** buchbarer Zeitraum mit Hallenfeldern.
* **Buchung:** Wunsch eines Mitglieds auf eine Hallenzeit.

## 4. Fachliche Rollen

Mitglied, Trainer, Vorstand (siehe `features-roles-lifecycles.md`).

## 5. Fachliche Lebenszyklen

Buchung: angefragt, bestätigt, abgelehnt, storniert, stattgefunden. Hallenzeit: angelegt, offen, abgesagt. Konto: angelegt, aktiv, gelöscht.

## 6. Anforderungen

### K-1 Trainingszeit buchen

* **REQ-001** (Priorität: Muss) Ein Mitglied kann eine freie Hallenzeit buchen.
  * Abnahmekriterium: Nach der Buchung erscheint sie in „Meine Buchungen“ mit dem Stand „angefragt“.
* **REQ-002** (Priorität: Muss) Eine Hallenzeit ist nur buchbar, solange ein Hallenfeld frei ist.
  * Abnahmekriterium: Eine belegte Hallenzeit wird nicht mehr als frei angeboten.
* **REQ-003** (Priorität: Muss) Ein Mitglied kann eine eigene Buchung bis 24 Stunden vor Beginn stornieren.
  * Abnahmekriterium: Storno 25 Stunden vor Beginn ist möglich, 23 Stunden vor Beginn nicht.
* **REQ-009** (Priorität: Muss) Eine bestätigte Buchung kann vom Mitglied nicht mehr verändert oder storniert werden.
  * Abnahmekriterium: Eine bestätigte Buchung bietet dem Mitglied keine Stornierung an.

### K-2 Buchung bestätigen

* **REQ-004** (Priorität: Muss) Ein Trainer kann Buchungen seiner Gruppen bestätigen oder ablehnen.
  * Abnahmekriterium: Der Stand ändert sich; das Mitglied sieht den neuen Stand.
* **REQ-005** (Priorität: Soll) Das Mitglied wird bei Bestätigung oder Ablehnung per E-Mail benachrichtigt (U-2).

### K-3 Hallenzeiten pflegen

* **REQ-006** (Priorität: Muss) Der Vorstand kann Hallenzeiten anlegen, ändern und absagen.
  * Abnahmekriterium: Eine abgesagte Hallenzeit ist nicht mehr buchbar.
* **REQ-007** (Priorität: Muss) Eine Hallenzeit mit bestätigten Buchungen kann nicht gelöscht, nur abgesagt werden.
  * Abnahmekriterium: Löschen wird für solche Hallenzeiten nicht angeboten.

### U-1 Anmelden

* **REQ-008** (Priorität: Muss) Jeder Nutzer meldet sich mit einem Konto an; der Vorstand legt Konten an.
  * Abnahmekriterium: Ohne Anmeldung sind keine Daten sichtbar.

## 7. Berechtigungen

| Rolle | Buchung | Hallenzeit | Konto |
|---|---|---|---|
| Mitglied | anlegen, lesen und stornieren (eigene) | lesen | - |
| Trainer | lesen, bestätigen und ablehnen (Gruppen des Trainers) | lesen | - |
| Vorstand | lesen | anlegen, ändern, absagen | anlegen, lesen, löschen |

## 8. Nicht-funktionale Anforderungen

* Die Anwendung soll schnell sein.
* Die Oberfläche soll übersichtlich sein.
* Die Anwendung soll zuverlässig laufen.
* Die Anwendung soll modern wirken.

## 9. Daten

Testdaten werden erfunden; Bestandsdaten gibt es nicht.

## 10. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-12 | Angelegt |
| 0.1.3 | 2026-12-14 | Anforderungen ausgearbeitet |
