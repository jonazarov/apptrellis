---
status: draft
version: 1.1.0
date: 2026-12-01
---

# Fachliche Spezifikation Sportverein Trainingsbuchung

## 1. Ausgangslage und Ziel

Mitglieder eines Sportvereins buchen Trainingszeiten selbst.

## 2. Kern-Features und unterstützende Features

K-1 Trainingszeit buchen und stornieren; K-2 Trainingszeiten anbieten; U-1 Mitglieder verwalten.

## 4. Fachliche Rollen

Mitglied, Trainer, Administrator.

## 6. Anforderungen

### K-1 Trainingszeit buchen und stornieren

#### REQ-001 Trainingszeit buchen

Als Mitglied möchte ich eine freie Trainingszeit buchen, um einen Platz zu haben.

#### REQ-002 Buchung stornieren

Als Mitglied möchte ich meine Buchung stornieren, um den Platz freizugeben.

### K-2 Trainingszeiten anbieten

#### REQ-003 Trainingszeit anlegen

Als Trainer möchte ich Trainingszeiten (Wochentag, Uhrzeit, Platzzahl) anlegen.

#### REQ-004 Teilnehmerliste

Als Trainer möchte ich die Teilnehmerliste sehen.

### U-1 Mitglieder verwalten

#### REQ-005 Mitglieder verwalten

Als Administrator möchte ich Mitglieder anlegen und sperren.

#### REQ-006 Höchstzahl Buchungen

Ein Mitglied darf höchstens zwei Buchungen pro Woche halten. Entscheidung im Entwurf: Wie wird die Woche abgegrenzt?

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 1.0.0 | 2026-12-05 | Freigegeben |
| 1.1.0 | 2026-12-13 | REQ-006 (Höchstzahl Buchungen) ergänzt |
