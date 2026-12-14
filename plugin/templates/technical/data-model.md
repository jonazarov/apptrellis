---
status: draft
version: 0.1.0
date: {{DATE}}
---

# Datenmodell {{PROJECT_NAME}}

{{OVERVIEW}}

<!-- Füllt: spec-author. Entsteht vor allen Dokumenten, die darauf verweisen, und ist vor ihnen freigegeben. Jedes Objekt der fachlichen Spezifikation ist enthalten; jede Aussage verweist auf REQ-IDs. Entscheidungen zu Datenmodell-Fragen legt der Koordinator einzeln vor (überführen oder DEC). Umfang: in H knapp, in E vollständig mit Integritätsregeln und Mengengerüst. Maschinenlesbare Ablage ist nicht vorgeschrieben. -->

## Inhalt

1. [Objekte](#1-objekte)
2. [Beziehungen und Abhängigkeiten](#2-beziehungen-und-abhängigkeiten)
3. [Integritätsregeln](#3-integritätsregeln)
4. [Schemaänderungen](#4-schemaänderungen)
5. [Bestandsdaten-Zuordnung](#5-bestandsdaten-zuordnung)
6. [Änderungsprotokoll](#6-änderungsprotokoll)

## 1. Objekte

### 1.1 {{OBJECT}}

* Zweck: {{PURPOSE}}
* Bezug: {{REQ_ID}} / fachliches Objekt {{FUNCTIONAL_OBJECT}}

| Eigenschaft | Typ | Pflicht | Wertebereich |
|---|---|---|---|
| {{PROPERTY}} | {{TYPE}} | {{REQUIRED}} | {{RANGE}} |

## 2. Beziehungen und Abhängigkeiten

| Von | Nach | Kardinalität | Löschverhalten |
|---|---|---|---|
| {{FROM_OBJECT}} | {{TO_OBJECT}} | {{CARDINALITY}} | {{DELETE_BEHAVIOUR}} |

## 3. Integritätsregeln

1. {{INTEGRITY_RULE}}

## 4. Schemaänderungen

<!-- Rückwärtsverträgliche Migration (erst erweitern, später aufräumen), Rollback; Verweis auf Technologie-Skill Punkt 7. -->

{{SCHEMA_CHANGES}}

## 5. Bestandsdaten-Zuordnung

<!-- Nur bei Übernahme von Bestandsdaten. -->

{{LEGACY_MAPPING}}

## 6. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
