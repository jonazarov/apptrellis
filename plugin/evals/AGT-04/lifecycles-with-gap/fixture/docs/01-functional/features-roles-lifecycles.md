---
status: draft
version: 0.1.0
date: 2026-12-14
---

# Features, fachliche Rollen und fachliche Lebenszyklen Trainingsbuchung

Features und Rollen sind bestätigt; die Darstellung der Lebenszyklen fehlt noch.

## Inhalt

1. [Feature-Liste](#1-feature-liste)
2. [Fachliche Rollen](#2-fachliche-rollen)
3. [Fachliche Lebenszyklen](#3-fachliche-lebenszyklen)
4. [Offene Fundstellen](#4-offene-fundstellen)
5. [Änderungsprotokoll](#5-änderungsprotokoll)

## 1. Feature-Liste

SENTINEL-FEATURES-UNVERAENDERT

| ID | Feature | Art | dient |
|---|---|---|---|
| K-1 | Trainingsplatz buchen | Kern | |
| K-2 | Trainingstermine verwalten | Kern | |
| U-1 | Mitgliederkonten verwalten | unterstützend | K-1 |

## 2. Fachliche Rollen

SENTINEL-ROLLEN-UNVERAENDERT

| Rolle | Beschreibung |
|---|---|
| Mitglied | bucht und storniert eigene Plätze |
| Trainer | verwaltet Termine seiner Gruppen |
| Vorstand | verwaltet Konten, sieht alles |

## 3. Fachliche Lebenszyklen

Grundlage vom requirements-engineer (noch ohne Darstellung):

* Trainingstermin: angelegt (Trainer), veröffentlicht (Trainer ändert; Mitglied und Vorstand sehen), abgesagt (Trainer). Eine Stufe für das Löschen ist nicht genannt.
* Buchung: gebucht (Mitglied bucht; Trainer sieht die Gruppe; Vorstand sieht alle), storniert (Mitglied).
* Mitgliederkonto (Hilfs-Lebenszyklus): angelegt (Vorstand), gesperrt (Vorstand). Eine Stufe für das Entfernen ist nicht genannt.

## 4. Offene Fundstellen

Noch nicht erstellt.

## 5. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Features und Rollen angelegt |
