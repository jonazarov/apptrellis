---
status: draft
version: 0.1.0
date: {{DATE}}
---

# Modul {{MODULE}} ({{PROJECT_NAME}})

{{OVERVIEW}}

<!-- Vorlage für docs/02-technical/modules/<modul>.md; die zugehörige Konfiguration liegt in config/modules/<modul>.yaml. Füllt: spec-author. Das Modul konfiguriert nur (Spalten, Felder, Filter, Such- und Sortierkonfiguration je Baustein); jeder verwendete Baustein und jede Einstellung muss im Baustein-Katalog stehen; jede Ansicht und Aktion verweist auf eine Regel in config/permissions.yaml. Keine eigenen Oberflächen oder Rechteprüfungen. Umfang: H Kurzbeschreibung je Modul; T zusätzlich Konfiguration, die jede Ansicht vollständig beschreibt; E vollständig. Jede Aussage hat REQ-Bezug. -->

## Inhalt

1. [Datenobjekte und Art der Interaktion](#1-datenobjekte-und-art-der-interaktion)
2. [Funktionen für den Nutzer](#2-funktionen-für-den-nutzer)
3. [Ansichten und Dialoge](#3-ansichten-und-dialoge)
4. [Ausnahmen](#4-ausnahmen)
5. [Tests und Abnahmekriterien](#5-tests-und-abnahmekriterien)
6. [Änderungsprotokoll](#6-änderungsprotokoll)

## 1. Datenobjekte und Art der Interaktion

<!-- Aus dem Datenmodell. -->

{{DATA_OBJECTS}}

## 2. Funktionen für den Nutzer

| Funktion | REQ |
|---|---|
| {{FUNCTION}} | {{REQ_ID}} |

## 3. Ansichten und Dialoge

| Ansicht | Baustein | Variante | Konfigurationsschlüssel | Rechteregel |
|---|---|---|---|---|
| {{VIEW}} | {{COMPONENT}} | {{VARIANT}} | {{CONFIG_KEY}} | {{RULE_ID}} |

## 4. Ausnahmen

<!-- Nur EXC/DEC. -->

{{EXCEPTIONS}}

## 5. Tests und Abnahmekriterien

{{TESTS}}

## 6. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
