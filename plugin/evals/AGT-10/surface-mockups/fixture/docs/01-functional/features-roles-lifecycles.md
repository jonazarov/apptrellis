---
status: approved
version: 1.0.0
date: 2026-12-14
---

# Features, fachliche Rollen und fachliche Lebenszyklen Trainingsbuchung

Vier Features, drei fachliche Rollen und die Lebenszyklen der Fachobjekte Trainingstermin und Buchung (Hilfs-Lebenszyklus: Mitgliederkonto). Vom Projektleiter bestätigt.

## Inhalt

1. [Feature-Liste](#1-feature-liste)
2. [Fachliche Rollen](#2-fachliche-rollen)
3. [Fachliche Lebenszyklen](#3-fachliche-lebenszyklen)
4. [Änderungsprotokoll](#4-änderungsprotokoll)

## 1. Feature-Liste

| ID | Feature | Art | dient |
|---|---|---|---|
| K-1 | Trainingsplatz buchen | Kern | |
| K-2 | Trainingstermine verwalten | Kern | |
| U-1 | Mitgliederkonten verwalten | unterstützend | K-1 |
| U-2 | Erinnerung am Vortag | unterstützend | K-1 |

## 2. Fachliche Rollen

| Rolle | Beschreibung |
|---|---|
| Mitglied | bucht und storniert eigene Plätze |
| Trainer | verwaltet Termine seiner Gruppen |
| Vorstand | verwaltet Konten, sieht alles |

## 3. Fachliche Lebenszyklen

### Trainingstermin

```
angelegt -> veröffentlicht -> abgesagt -> gelöscht
```

| Stufe | Mitglied | Trainer | Vorstand |
|---|---|---|---|
| angelegt | | legt an | |
| veröffentlicht | sieht | ändert, sieht | sieht |
| abgesagt | sieht | sagt ab | sieht |
| gelöscht | | löscht | löscht |

### Buchung

```
gebucht -> storniert
```

| Stufe | Mitglied | Trainer | Vorstand |
|---|---|---|---|
| gebucht | bucht, sieht eigene | sieht Gruppe | sieht alle |
| storniert | storniert, sieht eigene | sieht Gruppe | sieht alle |

### Mitgliederkonto (Hilfs-Lebenszyklus)

```
angelegt -> gesperrt
```

| Stufe | Mitglied | Trainer | Vorstand |
|---|---|---|---|
| angelegt | sieht eigenes | | legt an |
| gesperrt | | | sperrt |

## 4. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 1.0.0 | 2026-12-14 | Angelegt, vom Projektleiter bestätigt |
