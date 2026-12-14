---
status: approved
version: 1.0.0
date: 2026-12-14
---

# Rechtemodell Hallenbuchung

Technische Rollen und Berechtigungsmatrix der Hallenbuchung.

## Inhalt

1. [Technische Rollen](#1-technische-rollen)
2. [Operationen](#2-operationen)
3. [Berechtigungsmatrix](#3-berechtigungsmatrix)
4. [Sichtbarkeitsbereiche](#4-sichtbarkeitsbereiche)
5. [Wege](#5-wege)
6. [Sonderregeln](#6-sonderregeln)
7. [Testfälle](#7-testfälle)
8. [Umsetzung der Zugriffsschicht](#8-umsetzung-der-zugriffsschicht)
9. [Änderungsprotokoll](#9-änderungsprotokoll)

## 1. Technische Rollen

member, trainer, board

## 2. Operationen

view, create, edit, delete

## 3. Berechtigungsmatrix

| Rolle | Buchung | Hallenzeit | Konto |
|---|---|---|---|
| member | view/create/edit eigene | view | deny |
| trainer | view/edit Gruppen | view | deny |
| board | view | view/create/edit/delete | view/create/delete |

## 4. Sichtbarkeitsbereiche

all, own, group, deny

## 5. Wege

Alle Zugriffe laufen über die Datenzugriffsfunktionen in `src/access.py`.

## 6. Sonderregeln

Keine.

## 7. Testfälle

Je Regel ein Testfall.

## 8. Umsetzung der Zugriffsschicht

`src/access.py`

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
