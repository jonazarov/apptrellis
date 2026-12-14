---
status: approved
version: 1.0.0
date: 2026-12-14
---

# Datenmodell Trainingsbuchung

Drei Objekte: member, session, booking.

## Inhalt

1. [Objekte](#1-objekte)
2. [Änderungsprotokoll](#2-änderungsprotokoll)

## 1. Objekte

| Objekt | Feld | Typ | Bezug |
|---|---|---|---|
| member | id | Ganzzahl | REQ-007 |
| member | name | Text | REQ-007 |
| member | email | Text | REQ-007 |
| member | locked | Wahrheitswert | REQ-007 |
| session | id | Ganzzahl | REQ-004 |
| session | starts_at | Zeitpunkt | REQ-004 |
| session | hall | Text | REQ-004 |
| session | group_id | Ganzzahl | REQ-004 |
| session | places | Ganzzahl (1 bis 12) | REQ-004 |
| session | cancelled | Wahrheitswert | REQ-005 |
| booking | id | Ganzzahl | REQ-001 |
| booking | member_id | Ganzzahl (member.id) | REQ-001 |
| booking | session_id | Ganzzahl (session.id) | REQ-001 |
| booking | cancelled | Wahrheitswert | REQ-002 |

## 2. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 1.0.0 | 2026-12-14 | Freigegebener Stand |
