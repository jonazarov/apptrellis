---
status: draft
version: 0.1.1
date: 2026-12-14
---

# Prüfbericht {{SUBJECT}}

> Der Prüf-Experte hat nicht den Auftrag, Fehler zu finden, sondern festzustellen, ob das Ergebnis freigabereif ist. „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis.

{{OVERVIEW}}

<!-- Ablage: docs/03-review/<JJJJ-MM-TT>-<art>[-<gegenstand>].md (Arten und Beispiel: rules/review.md). Füllt: der Prüfer (independent-reviewer, requirements-reviewer, drift-checker, user-tester oder rules-expert) mit leerem Kontext, anhand der Prüfliste aus templates/review/ und rules/review.md. Der Prüfer schreibt nur diesen Bericht, ändert nichts am Artefakt und setzt nie approved. Keine Personendaten und keine Secrets, auch nicht in Zitaten von Fundstellen. Der Bericht ist eine Datei; im Gespräch wird auf ihn verwiesen. Status draft bis zur Entscheidung des Projektleiters. -->

## Inhalt

1. [Gesamtergebnis](#1-gesamtergebnis)
2. [Gegenstand und Grundlage](#2-gegenstand-und-grundlage)
3. [Prüfumfang](#3-prüfumfang)
4. [Befunde](#4-befunde)
5. [Entscheidungsvorlagen](#5-entscheidungsvorlagen)
6. [Nachprüfung](#6-nachprüfung)
7. [Änderungsprotokoll](#7-änderungsprotokoll)

## 1. Gesamtergebnis

**{{OVERALL_RESULT}}** <!-- freigabereif | nicht freigabereif; „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis -->

Begründung (ein Satz): {{REASON}}

Befunde: {{COUNT_ESSENTIAL}} wesentlich, {{COUNT_NOTES}} Hinweis.

## 2. Gegenstand und Grundlage

* Geprüftes Artefakt (Pfad und Version): {{ARTEFACT}}
* Prüfliste (Art, Version): {{CHECKLIST}}
* Regeln (einschließlich Regelentscheidungen und Ausnahmen): {{RULES}}
* Projektkonfiguration: {{PROJECT_CONFIG}}
* Vollständig gelesene Dateien: {{FILES_READ}}
* Der Prüfer hat das Artefakt nicht erstellt.

## 3. Prüfumfang

<!-- Je Punkt der Prüfliste eine Zeile: „geprüft, ohne Befund“ oder Verweis auf den Befund; nicht zutreffende Punkte „entfällt“ mit Grund (sie zählen nicht als geprüft). Auch wo nichts gefunden wurde, wird genannt, was geprüft wurde. -->

| Punkt | Ergebnis |
|---|---|
| {{CHECKLIST_ITEM}} | geprüft, ohne Befund |

## 4. Befunde

<!-- Befund-ID: W-n wesentlich, H-n Hinweis (gilt nur im Bericht). Höchstens fünf Hinweise, außer bei der Härtungsprüfung. Ein Befund ohne Fundstelle, verletzte Anforderung oder Regel oder konkrete Folge ist kein Befund und steht nicht im Bericht. Geschmacksfragen, alternative Lösungswege und Stil sind keine Befunde. Wesentlich = falsches Verhalten, Sicherheitslücke, Datenverlust, Regelverstoß oder Widerspruch zwischen freigegebenen Dokumenten; alles andere Hinweis. Die Spalte Entscheidung bleibt leer bis zur Entscheidung des Projektleiters. -->

| Befund-ID | Schwere (wesentlich / Hinweis) | Fundstelle | Verletzte Anforderung oder Regel | Befund mit konkreter Folge | Wirkung für den Nutzer (ja / nein) | Optionen | Empfehlung des Koordinators | Entscheidung |
|---|---|---|---|---|---|---|---|---|
| W-1 | {{SEVERITY}} | {{LOCATION}} | {{VIOLATED_REQUIREMENT}} | {{FINDING}} | {{USER_IMPACT}} | {{OPTIONS}} | {{RECOMMENDATION}} | |

## 5. Entscheidungsvorlagen

<!-- Je Befund mit Wirkung für den Nutzer: Optionen und Empfehlung des Koordinators (kann in die Befundtabelle integriert sein; dann Verweis hierher). Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter. -->

{{DECISION_PROPOSALS}}

## 6. Nachprüfung

<!-- Nur falls erfolgt; höchstens eine. Stand je wesentlichem Befund (behoben / offen), geänderte Stellen geprüft; Ergebnis. Bleibt ein wesentlicher Befund offen, entscheidet der Projektleiter. -->

{{RE_REVIEW}}

## 7. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
| 0.1.1 | 2026-12-14 | 3g: Benennung der Prüfberichte |
