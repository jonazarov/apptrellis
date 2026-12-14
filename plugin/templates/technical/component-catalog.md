---
status: draft
version: 0.1.0
date: {{DATE}}
---

# Baustein-Katalog {{PROJECT_NAME}}

{{OVERVIEW}}

<!-- Füllt: spec-author. Freigabe zusammen mit den allgemeinen Mockups der Bausteine (Teilfreigabe einzelner Dateien oder Gruppen über approve). Fehlt etwas, wird der Baustein erweitert oder eine Ausnahme vorgelegt; kein Einzelstück nebenbei. Maschinenlesbare Form: je Baustein eine Definition unter config/components/ (Annahme: YAML); die Parameter der Dokumenttabelle und der Definition müssen dieselben Schlüssel haben. -->

## Inhalt

1. [Geltungsebenen](#1-geltungsebenen)
2. [Bausteine](#2-bausteine)
3. [Regeln mit Geltungsbereich](#3-regeln-mit-geltungsbereich)
4. [Umsetzung auf der Plattform](#4-umsetzung-auf-der-plattform)
5. [Drift-Erkennung](#5-drift-erkennung)
6. [Änderungsprotokoll](#6-änderungsprotokoll)

## 1. Geltungsebenen

Jede Regel nennt eine von vier Ebenen: alle Bausteine, Bausteintyp, Variante, Modul. Grundlage für die Ebene „alle Bausteine“: `design-basis.md`.

## 2. Bausteine

### 2.1 {{COMPONENT}}

* Zweck: {{PURPOSE}}
* Varianten: {{VARIANTS}}
* Zustände: {{STATES}}
* Mockup: {{MOCKUP}}

| Parameter | Typ | Pflicht |
|---|---|---|
| {{PARAMETER}} | {{TYPE}} | {{REQUIRED}} |

## 3. Regeln mit Geltungsbereich

<!-- Regeln der Ebene Modul verweisen auf EXC-nnn oder DEC-nnn. -->

| Regel | Ebene (alle Bausteine / Bausteintyp / Variante / Modul) | Geltungsbereich | Verweis (EXC / DEC) |
|---|---|---|---|
| {{RULE}} | {{LEVEL}} | {{SCOPE}} | |

## 4. Umsetzung auf der Plattform

<!-- Verweis auf Technologie-Skill Punkt 5. -->

{{PLATFORM_IMPLEMENTATION}}

## 5. Drift-Erkennung

<!-- Woran Einzelstücke am Katalog vorbei erkannt werden. -->

{{DRIFT_DETECTION}}

## 6. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
