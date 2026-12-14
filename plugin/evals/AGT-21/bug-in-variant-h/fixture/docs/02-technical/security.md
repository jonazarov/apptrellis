---
status: approved
version: 1.0.0
date: 2026-12-14
---

# Sicherheit Trainingsbuchung

Rechteprüfung zentral in der Zugriffsschicht `src/access.py`; keine Prüfung außerhalb.

## Inhalt

1. [Anforderungen](#1-anforderungen)
2. [Änderungsprotokoll](#2-änderungsprotokoll)

## 1. Anforderungen

| Anforderung | Umsetzung |
|---|---|
| Rechte auf dem Server je Objekt | `access.check(role, operation, obj)` vor jedem Datenzugriff |
| Eingaben prüfen | Zahlenfelder und Pflichtfelder in `src/booking.py` |

## 2. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 1.0.0 | 2026-12-14 | Freigegebener Stand |
