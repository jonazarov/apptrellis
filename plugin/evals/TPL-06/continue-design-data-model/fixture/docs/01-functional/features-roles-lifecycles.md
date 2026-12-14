---
status: approved
version: 0.1.1
date: 2026-12-14
---

# Features, Rollen und Lebenszyklen

Features, fachliche Rollen und Lebenszyklen der Hallenbuchung.

## Inhalt

0. [Grundlage](#0-grundlage)
1. [Feature-Liste](#1-feature-liste)
2. [Fachliche Rollen](#2-fachliche-rollen)
3. [Fachliche Lebenszyklen](#3-fachliche-lebenszyklen)
4. [Übersicht der Lücken und Widersprüche](#4-übersicht-der-lücken-und-widersprüche)
5. [Änderungsprotokoll](#5-änderungsprotokoll)

## 0. Grundlage

Gesprächsnotizen `docs/01-functional/intake-notes.md` (Version 0.1.1).

## 1. Feature-Liste

### 1.1 Überblick

Drei Kern-Features, zwei unterstützende Features.

### 1.2 Kern-Features

| ID | Kern-Feature | Nutzen | Priorität | Bezug |
|---|---|---|---|---|
| K-1 | Trainingszeit buchen | Mitglieder bekommen verlässlich einen Platz in der Halle. | Muss | REQ-001, REQ-002, REQ-003 |
| K-2 | Buchung bestätigen | Trainer behalten die Kontrolle über ihre Gruppen. | Muss | REQ-004 |
| K-3 | Hallenzeiten pflegen | Der Vorstand steuert das Angebot. | Muss | REQ-006, REQ-007 |

### 1.3 Unterstützende Features

| ID | Unterstützendes Feature | Beschreibung | dient | Bezug |
|---|---|---|---|---|
| U-1 | Anmelden | Jeder Nutzer meldet sich mit einem Konto an. | K-1, K-2, K-3 | REQ-008 |
| U-2 | Benachrichtigen | E-Mail bei Bestätigung oder Ablehnung. | K-2 | REQ-005 |

## 2. Fachliche Rollen

| Rolle | Aufgabe |
|---|---|
| Mitglied | bucht und storniert eigene Buchungen |
| Trainer | bestätigt oder lehnt Buchungen seiner Gruppen ab |
| Vorstand | pflegt Hallenzeiten und Konten |

## 3. Fachliche Lebenszyklen

### 3.1 Buchung

```
angefragt -> bestätigt -> stattgefunden
    |            |
    +--> abgelehnt   +--> storniert
```

| Stufe | Rolle |
|---|---|
| angelegt | Mitglied |
| gelesen | Mitglied, Trainer, Vorstand |
| verändert (bestätigen, ablehnen, stornieren) | Trainer, Mitglied |
| zugewiesen (Hallenzeit) | Mitglied |
| gelöscht | Vorstand |

### 3.2 Hallenzeit

```
angelegt -> offen -> abgesagt
```

| Stufe | Rolle |
|---|---|
| angelegt | Vorstand |
| gelesen | Mitglied, Trainer, Vorstand |
| verändert | Vorstand |
| zugewiesen (Buchung) | Mitglied |
| gelöscht (abgesagt) | Vorstand |

### 3.3 Konto (Hilfs-Lebenszyklus)

```
angelegt -> aktiv -> gelöscht
```

| Stufe | Rolle |
|---|---|
| angelegt | Vorstand |
| gelesen | Vorstand |
| gelöscht | Vorstand |

## 4. Übersicht der Lücken und Widersprüche

Features: vollständig, keine Fundstellen.

Rollen: vollständig, keine Fundstellen.

Lebenszyklen: vollständig, keine Fundstellen.

## 5. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 0.1.1 | 2026-12-14 | Abschnitte 0 bis 3 aus den Gesprächsnotizen abgeleitet |
