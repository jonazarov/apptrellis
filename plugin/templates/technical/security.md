---
status: draft
version: 0.1.0
date: {{DATE}}
---

# Sicherheit {{PROJECT_NAME}}

{{OVERVIEW}}

<!-- Füllt: spec-author. In allen Varianten vorhanden: in H knapp (nur zutreffende Grundanforderungen), in T und E vollständig; ab Schutzbedarf normal Maßstab der Härtungsprüfung. Die Sicherheits-Grundanforderungen stehen im Wortlaut des Konzepts (Abschnitt 1), je Anforderung mit „trifft zu / trifft nicht zu / Umsetzung“, soweit die Anwendung betroffen ist. Gibt es nur eine fachliche Rolle, vermerkt Abschnitt 5, dass access-model.md entfällt. Keine Secrets in diesem Dokument. -->

## Inhalt

1. [Sicherheits-Grundanforderungen](#1-sicherheits-grundanforderungen)
2. [Umsetzung je Plattform](#2-umsetzung-je-plattform)
3. [Bedrohungen und Annahmen](#3-bedrohungen-und-annahmen)
4. [Protokollierung](#4-protokollierung)
5. [Rechtemodell](#5-rechtemodell)
6. [Testkonten](#6-testkonten)
7. [Secrets](#7-secrets)
8. [Lücken und Ausnahmen](#8-lücken-und-ausnahmen)
9. [Änderungsprotokoll](#9-änderungsprotokoll)

## 1. Sicherheits-Grundanforderungen

| Anforderung (Wortlaut) | Trifft zu / trifft nicht zu | Umsetzung |
|---|---|---|
| {{BASELINE_REQUIREMENT}} | {{APPLIES}} | {{IMPLEMENTATION}} |

## 2. Umsetzung je Plattform

{{PLATFORM_IMPLEMENTATION}}

## 3. Bedrohungen und Annahmen

{{THREATS_AND_ASSUMPTIONS}}

## 4. Protokollierung

<!-- Sicherheitsereignisse: Anmeldung, Rechteänderungen, Admin-Aktionen, Exporte; Löschfrist. -->

{{LOGGING}}

## 5. Rechtemodell

<!-- Verweis auf access-model.md, oder Vermerk, dass es bei nur einer fachlichen Rolle entfällt. -->

{{ACCESS_MODEL_REFERENCE}}

## 6. Testkonten

<!-- Nie in Produktion. -->

{{TEST_ACCOUNTS}}

## 7. Secrets

<!-- Verwaltung (wo und wie), nie Werte. -->

{{SECRETS_MANAGEMENT}}

## 8. Lücken und Ausnahmen

Siehe `docs/00-project/gaps-and-exceptions.md`: {{EXC_REFERENCES}}

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
