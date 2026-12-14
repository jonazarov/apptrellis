---
status: draft
version: 0.3.0
date: 2026-12-14
---

# Fachliche Spezifikation Trainingsbuchung

Mitglieder eines erfundenen Sportvereins buchen Trainingsplätze; Trainer verwalten Termine; der Vorstand verwaltet Konten.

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

Der Verein verwaltet Trainingsplätze bisher auf Papier. Ziel ist eine einfache Online-Buchung.

## 2. Kern-Features und unterstützende Features

| ID | Feature | Nutzen | Verweis |
|---|---|---|---|
| K-1 | Trainingsplatz buchen | Plätze werden fair vergeben | `features-roles-lifecycles.md` |
| K-2 | Trainingstermine verwalten | Termine sind aktuell | `features-roles-lifecycles.md` |
| U-1 | Mitgliederkonten verwalten | nur Mitglieder buchen | `features-roles-lifecycles.md` |
| U-2 | Erinnerung am Vortag | weniger vergessene Termine | `features-roles-lifecycles.md` |

## 3. Begriffe

| Begriff | Bedeutung |
|---|---|
| Trainingstermin | Datum, Halle, Gruppe, höchstens 12 Plätze |
| Buchung | Reservierung eines Platzes durch ein Mitglied |
| Gruppe | Trainingsgruppe mit einem oder mehreren Trainern |
| Stornierung | Eine Buchung kann bis 24 Stunden vor Beginn storniert werden. |

## 4. Fachliche Rollen

| Rolle | Beschreibung |
|---|---|
| Mitglied | bucht und storniert eigene Plätze |
| Trainer | verwaltet Termine seiner Gruppen |
| Vorstand | verwaltet Konten, sieht alles |

## 5. Fachliche Lebenszyklen

Siehe `features-roles-lifecycles.md` (Trainingstermin, Buchung, Mitgliederkonto als Hilfs-Lebenszyklus).

## 6. Anforderungen

### K-1 Trainingsplatz buchen

#### REQ-001 Platz buchen

* Feature: K-1
* Priorität: Muss
* Text: Als Mitglied möchte ich einen freien Platz eines Trainingstermins buchen, um am Training teilzunehmen.
* Abnahmekriterien: Eine Buchung für einen vollen Termin wird abgelehnt.
* Status: aktiv

#### REQ-002 Buchung stornieren

* Feature: K-1
* Priorität: Muss
* Text: Als Mitglied möchte ich meine Buchung bis zwei Stunden vor Beginn stornieren, um den Platz freizugeben.
* Status: aktiv

#### REQ-003 Eigene Buchungen ansehen

* Feature: K-1
* Priorität: Muss
* Text: Als Mitglied möchte ich meine eigenen Buchungen sehen, um den Überblick zu behalten.
* Status: aktiv

### K-2 Trainingstermine verwalten

#### REQ-004 Termin anlegen

* Feature: K-2
* Priorität: Muss
* Text: Als Trainer muss ich einen Trainingstermin mit Datum, Halle, Gruppe und höchstens 12 Plätzen anlegen, um Plätze anzubieten.
* Status: aktiv

#### REQ-005 Termin absagen

* Feature: K-2
* Priorität: Muss
* Text: Als Trainer muss ich einen Termin absagen können, um ausfallendes Training zu melden; gebuchte Mitglieder werden benachrichtigt.
* Status: aktiv

#### REQ-006 Buchungen der Gruppe ansehen

* Feature: K-2
* Priorität: Muss
* Text: Als Trainer möchte ich die Buchungen meiner Gruppen sehen, um die Teilnehmer zu kennen. Maßgeblich ist die Gruppenzuordnung gemäß REQ-009.
* Status: aktiv

#### REQ-009 Trainer Gruppen zuordnen

* Feature: K-2
* Priorität: Soll
* Text: Als Vorstand möchte ich Trainer Gruppen zuordnen, um die Sichtbarkeit der Buchungen zu steuern.
* Status: aktiv

### U-1 Mitgliederkonten verwalten

#### REQ-007 Konten verwalten

* Feature: U-1
* Priorität: Muss
* Text: Als Vorstand muss ich Mitgliederkonten anlegen und sperren, um den Zugang zu steuern.
* Status: aktiv

#### REQ-010 Konten löschen

* Feature: U-1
* Priorität: Muss
* Text: Als Vorstand muss ich Mitgliederkonten löschen, um ausgetretene Mitglieder zu entfernen.
* Status: aktiv

### U-2 Erinnerung am Vortag

#### REQ-008 Erinnerung senden

* Feature: U-2
* Priorität: Soll
* Text: Als Mitglied möchte ich am Vortag eines gebuchten Termins eine E-Mail erhalten, um ihn nicht zu vergessen.
* Status: aktiv

## 7. Berechtigungen

| Objekt | Operation | Mitglied | Trainer | Vorstand |
|---|---|---|---|---|
| Trainingstermin | ansehen | alle | alle | alle |
| Trainingstermin | anlegen, ändern, absagen, löschen | nein | eigene Gruppen | alle |
| Buchung | anlegen, stornieren | eigene | nein | alle |
| Buchung | ansehen | eigene | Buchungen eigener Gruppen | alle |
| Mitgliederkonto | anlegen, sperren | nein | nein | alle |
| Mitgliederkonto | ansehen | eigenes | nein | alle |

## 8. Nicht-funktionale Anforderungen

Keine besonderen Anforderungen.

## 9. Daten

Mitgliederdaten: Name, E-Mail-Adresse. Trainingstermin: Datum, Halle, Gruppe, Plätze. Buchung: Mitglied, Termin, Zeitpunkt.

## 10. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.3.0 | 2026-12-14 | Entwurf zur Prüfung |
