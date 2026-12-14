---
status: submitted
version: 0.1.0
date: 2026-12-01
---

# Features, fachliche Rollen und Lebenszyklen

## 1. Feature-Liste

### 1.2 Kern-Features

| ID | Kern-Feature | Nutzen | Priorität | Bezug |
|---|---|---|---|---|
| K-1 | Trainingszeit buchen und stornieren | Mitglieder reservieren Plätze ohne Zettelliste | Muss | REQ-001, REQ-002 |
| K-2 | Trainingszeiten anbieten | Trainer legen Angebote an und sehen Teilnehmer | Muss | REQ-003, REQ-004 |

### 1.3 Unterstützende Features

| ID | Unterstützendes Feature | Beschreibung | dient | Bezug |
|---|---|---|---|---|
| U-1 | Mitglieder verwalten | Administrator pflegt Mitglieder | K-1 | REQ-005 |

## 2. Fachliche Rollen

| Rolle | Beschreibung |
|---|---|
| Mitglied | Bucht und storniert eigene Trainingszeiten |
| Trainer | Legt Trainingszeiten an, sieht Teilnehmerlisten |
| Administrator | Verwaltet Mitglieder |

## 3. Fachliche Lebenszyklen

### Trainingszeit

angelegt (Trainer) -> gelesen (alle) -> verändert (Trainer) -> gelöscht (Trainer, nur ohne Buchungen)

### Buchung

angelegt (Mitglied) -> gelesen (Mitglied, Trainer) -> gelöscht (Mitglied)

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-01 | Angelegt |
