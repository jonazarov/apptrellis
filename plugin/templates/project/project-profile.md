---
version: 0.1.0
date: {{DATE}}
---

# Einordnung von {{PROJECT_NAME}}

{{OVERVIEW}}

<!-- Füllt: /apptrellis:setup im Gespräch mit dem Projektleiter; Freigabe durch den Projektleiter. Umfang: eine bis zwei Seiten in allen Klassen. Keine Personendaten, keine Zugangsdaten. -->

## Inhalt

1. [Zweck](#1-zweck)
2. [Zielgruppe](#2-zielgruppe)
3. [Kostenrahmen](#3-kostenrahmen)
4. [Projektklasse](#4-projektklasse)
5. [Schutzbedarf](#5-schutzbedarf)
6. [Regelwerk](#6-regelwerk)
7. [Vorgänger](#7-vorgänger)
8. [Gibt es das schon?](#8-gibt-es-das-schon)
9. [Zugänge und Werkzeuge](#9-zugänge-und-werkzeuge)
10. [Umgebungen](#10-umgebungen)
11. [Änderungsprotokoll](#11-änderungsprotokoll)

## 1. Zweck

{{PURPOSE}} <!-- zwei Sätze -->

## 2. Zielgruppe

{{TARGET_GROUP}} <!-- privat/Unternehmen; wer, wie viele, wie häufig -->

## 3. Kostenrahmen

{{COST_FRAME}} <!-- Betrag oder Einschätzung samt Herleitung, z.B. Einsparung gegen Lizenzkosten; bei H: ohne Budget, Betriebskosten nahe null -->

## 4. Projektklasse

{{CLASS}} <!-- H, T oder E mit Begründung; der Projektleiter hat entschieden -->

## 5. Schutzbedarf

{{PROTECTION}} <!-- niedrig, normal oder hoch mit Merkmal der Daten; Abweichung unterhalb des Merkmals verweist auf EXC-nnn -->

## 6. Regelwerk

<!-- Nur bei T und E wird nach einem Regelwerk gefragt; bei H steht hier „nur Regeln von AppTrellis“ (CMD-01, Abnahme 3). -->

{{RULEBOOK}} <!-- keines, oder Quelle und Fassung -->

## 7. Vorgänger

{{PREDECESSOR}} <!-- ja/nein; Art; Bestandsdaten zu übernehmen? -->

## 8. Gibt es das schon?

<!-- Nur T und E; bei H entfällt der Abschnitt. -->

{{EXISTING_SOLUTION}} <!-- Ergebnis der Prüfung -->

## 9. Zugänge und Werkzeuge

<!-- Je Zugang Eigentümer und Zulässigkeit für dieses Projekt (ausdrücklich bestätigt); ohne Bestätigung gilt der Zugang als nicht nutzbar. Keine Zugangsdaten. -->

| Zugang / Werkzeug | Eigentümer (privat / Organisation) | Zulässig für dieses Projekt (ja / nein) | Bestätigt am |
|---|---|---|---|
| {{ACCESS}} | {{OWNER}} | {{ALLOWED}} | {{DATE}} |

Lokale Programme: {{LOCAL_PROGRAMS}}

## 10. Umgebungen

<!-- Angelegt von setup; ergänzt von prototype (Zielumgebung), build (Test-System) und migrate (Ort der Datenübernahme mit echten Daten: Agenten erhalten dort keinen Zugang). Hosts, die hier als Test-System eingetragen sind, nimmt die Server-Sperre (HOK-07) aus. Der Produktionsserver steht hier nicht als Test-System; Agenten erhalten dazu keinen Zugang. -->

| Umgebung | Art | Host | Eingetragen von | Hinweis |
|---|---|---|---|---|
| Test-System | {{TEST_SYSTEM_KIND}} | {{TEST_HOST}} | build | |
| Zielumgebung des Prototyps | {{PROTOTYPE_TARGET}} | {{PROTOTYPE_HOST}} | prototype | |
| Datenübernahme mit echten Daten | Datenübernahme | {{MIGRATION_PLACE}} | migrate | für echte Daten freigegeben; kein Zugang für Agenten |
| Weitere Hosts | {{OTHER_KIND}} | {{OTHER_HOST}} | | |

## 11. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
