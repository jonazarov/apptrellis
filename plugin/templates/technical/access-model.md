---
status: draft
version: 0.1.0
date: {{DATE}}
---

# Rechtemodell {{PROJECT_NAME}}

{{OVERVIEW}}

<!-- Nur bei mehr als einer fachlichen Rolle, unabhängig von der Klasse; bei nur einer Rolle entfällt das Dokument (Vermerk in security.md). Füllt: access-designer aus den Berechtigungen der fachlichen Spezifikation. Was nicht ausdrücklich erlaubt ist, ist verboten; Ausblenden ersetzt nie die Prüfung auf dem Server; jede Aussage ist eindeutig genug, dass config/permissions.yaml ohne Rückfrage entsteht (Schema: templates/technical/permissions.schema.md). Sonderregeln nur als EXC/DEC. -->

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

| Technische Rolle | Beschreibung | Fachliche Rolle |
|---|---|---|
| {{TECHNICAL_ROLE}} | {{DESCRIPTION}} | {{FUNCTIONAL_ROLE}} |

## 2. Operationen

<!-- ansehen, anlegen, ändern, löschen, exportieren … nach Bedarf. -->

| Operation | Beschreibung |
|---|---|
| {{OPERATION}} | {{DESCRIPTION}} |

## 3. Berechtigungsmatrix

<!-- Technische Rolle × Objekt × Operation → Sichtbarkeitsbereich oder „verboten“; keine leere Zelle. Je technischer Rolle eine Matrix. -->

### 3.1 {{TECHNICAL_ROLE}}

| Objekt | {{OPERATION}} |
|---|---|
| {{OBJECT}} | {{SCOPE_OR_DENY}} |

## 4. Sichtbarkeitsbereiche

<!-- Je Bereich einmal definiert. -->

| Bereich | Regel in Worten | Bezug zum Datenmodell |
|---|---|---|
| {{SCOPE}} | {{RULE_IN_WORDS}} | {{DATA_MODEL_REFERENCE}} |

## 5. Wege

<!-- Liste, Detail, Suche, Export, Statistik, Schnittstelle: alle aus derselben Quelle. -->

{{PATHS}}

## 6. Sonderregeln

<!-- Nur als EXC/DEC. -->

{{SPECIAL_RULES}}

## 7. Testfälle

<!-- Aus der Matrix abgeleitet: je Rolle, Objekt, Operation ein erlaubter oder verbotener Zugriff; je Bereich ein Fall diesseits und jenseits der Grenze. -->

{{TEST_CASES}}

## 8. Umsetzung der Zugriffsschicht

<!-- Verweis auf Technologie-Skill Punkt 6. -->

{{ACCESS_LAYER_IMPLEMENTATION}}

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
