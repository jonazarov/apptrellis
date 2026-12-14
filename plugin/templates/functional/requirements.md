---
status: draft
version: 0.1.0
date: {{DATE}}
---

# Fachliche Spezifikation {{PROJECT_NAME}}

{{OVERVIEW}}

<!-- Füllt: Koordinator mit requirements-organizer (Entwurf), requirements-engineer, rules-expert (implizite Anforderungen), lifecycle-modeler (Lebenszyklen). Freigabe durch den Projektleiter über /apptrellis:approve. Beschreibt das WAS; Festlegungen zum WIE stehen in design-notes.md. Bezüge auf ein Altsystem nur, wo inhaltlich nötig (z.B. Bestandsdaten), sonst legacy-analysis.md. Technische Detailfragen an einer Anforderung tragen den Vermerk „Entscheidung im Entwurf“; Annahmen sind als „Annahme“ gekennzeichnet. Abnahmekriterien werden beim Erfassen erfragt. Hängt eine Muss- von einer Soll-Anforderung ab, wird das vermerkt. Umfang je Variante des Elements requirements: H knapp, Abnahmekriterien freiwillig, Abschnitt 8 entfällt; T zusätzlich Abnahmekriterien für Muss-Anforderungen; E vollständig, mit nicht-funktionalen und impliziten Anforderungen. -->

## Inhalt

1. [Ausgangslage und Ziel](#1-ausgangslage-und-ziel)
2. [Kern-Features und unterstützende Features](#2-kern-features-und-unterstützende-features)
3. [Begriffe](#3-begriffe)
4. [Fachliche Rollen](#4-fachliche-rollen)
5. [Fachliche Lebenszyklen](#5-fachliche-lebenszyklen)
6. [Anforderungen](#6-anforderungen)
7. [Berechtigungen](#7-berechtigungen)
8. [Nicht-funktionale Anforderungen](#8-nicht-funktionale-anforderungen)
9. [Daten](#9-daten)
10. [Änderungsprotokoll](#10-änderungsprotokoll)

## 1. Ausgangslage und Ziel

<!-- Pflicht. Zweck, Zielgruppe, Idee; kurz, aus project-profile.md. -->

{{BACKGROUND_AND_GOAL}}

## 2. Kern-Features und unterstützende Features

<!-- Pflicht. Überblick aus features-roles-lifecycles.md: nur Titel, Nutzen und Verweis. -->

| ID | Feature | Nutzen | Verweis |
|---|---|---|---|
| K-1 | {{CORE_FEATURE}} | {{BENEFIT}} | `features-roles-lifecycles.md` |
| U-1 | {{SUPPORTING_FEATURE}} | {{BENEFIT}} | `features-roles-lifecycles.md` |

## 3. Begriffe

<!-- Pflicht. -->

| Begriff | Bedeutung |
|---|---|
| {{TERM}} | {{DEFINITION}} |

## 4. Fachliche Rollen

<!-- Pflicht. Aus features-roles-lifecycles.md übernommen oder verwiesen. -->

| Rolle | Beschreibung |
|---|---|
| {{ROLE}} | {{ROLE_DESCRIPTION}} |

## 5. Fachliche Lebenszyklen

<!-- Pflicht. Je Lebenszyklus ein Blockdiagramm (aus features-roles-lifecycles.md übernommen oder verwiesen). -->

{{LIFECYCLES}}

## 6. Anforderungen

<!-- Pflicht. Gegliedert nach Features. Je Anforderung ein Eintrag wie unten. Status: aktiv | entfallen. Vermerke: „Entscheidung im Entwurf“, „Annahme“. User Story, wo sinnvoll: „Als [fachliche Rolle] muss / möchte / brauche ich [Funktion oder Operation], um [Zweck, Nutzen oder Mehrwert].“ -->

### {{FEATURE_ID}} {{FEATURE_TITLE}}

#### REQ-001 {{REQ_TITLE}}

* Feature: {{FEATURE_ID}}
* Priorität: Muss | Soll | Kann
* Text: {{REQ_TEXT}}
* Abnahmekriterien: {{ACCEPTANCE_CRITERIA}}
* Vermerke: {{NOTES}}
* Status: aktiv

## 7. Berechtigungen

<!-- Pflicht, wenn mehr als eine fachliche Rolle; sonst Abschnitt entfällt. Welche technische Rolle welche Operation auf welchem Objekt ausführen darf und welche Datensätze sie sieht. -->

| Rolle | Objekt | Operation | Sichtbare Datensätze |
|---|---|---|---|
| {{ROLE}} | {{OBJECT}} | {{OPERATION}} | {{VISIBILITY}} |

## 8. Nicht-funktionale Anforderungen

<!-- Pflicht in E, in H und T Kann (in H entfällt der Abschnitt). Performance, Datenschutz, Barrierefreiheit. -->

{{NON_FUNCTIONAL}}

## 9. Daten

<!-- Pflicht, wenn Vorgänger oder Bestandsdaten; sonst Testdaten knapp. Benötigte Testdaten; Bestandsdaten zur Übernahme. -->

{{DATA}}

## 10. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
