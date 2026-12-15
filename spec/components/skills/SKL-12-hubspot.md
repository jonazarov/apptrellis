---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-12 Technologie-Skill HubSpot

Ziel in `plugin/`: `skills/tech-hubspot/SKILL.md` (Skill-Name `tech-hubspot`)

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Abgrenzung](#abgrenzung)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Abnahme](#abnahme)
9. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)
10. [Änderungsprotokoll](#änderungsprotokoll)

## Zweck

Fachwissen zu HubSpot (CRM-Plattform) als Datenquelle oder Zielsystem einer Anwendung und als Plattform für Erweiterungen: Einsatzgebiet, Zugang, Entwicklung und Test, Baustein-Katalog, Rechtemodell, Schemaänderungen. Programmiersprachen und Laufzeit behandeln `tech-nodejs` (SKL-09) und `tech-typescript` (SKL-10).

## Quellen

* KI-Umsetzung: 3.5 (Inhalt eines Technologie-Skills, Nutzung, Lebenszyklus), 3.5.1 (Initiale Ausstattung: HubSpot), 3.4 (`technology-expert`, `drift-checker`), 3.6 (Projektklassen).
* Konzept: Phase 2 „Architektur und Technologie“; Baustein-Katalog (Einheitlichkeit durch Bauweise); Rechtemodell (Zugriffsschicht); Projektklassen H, T, E.
* Andere Bestandteile: TPL-09 (Vorlage und Liste der initialen Skills, Nr. 12), AGT-06 (`technology-expert`), CMD-15 (`tech-add`).

## Auslöser und Voraussetzungen

* Der Skill wird geladen, wenn der Koordinator ihn einem Fachexperten übergibt, weil die Technologie für das Projekt infrage kommt oder gewählt ist (KI-Umsetzung 3.5, Nutzung), und vom `technology-expert` für die Bewertung. Die Beschreibung im Frontmatter steuert das Laden: Sie nennt die Technologie, HubSpot, CRM, Kontakte, Unternehmen, Deals, Eigenschaften, Pipelines, HubSpot-API, Webhooks.
* Voraussetzung für die Nutzung im Projekt: Die Zugangsprüfung (Pflichtabschnitt 3) ist durchgeführt; ohne Zugang meldet der Fachexperte das im Rückbericht.
* Voraussetzung für den Bau: Zugriff auf die offizielle Dokumentation (Abschnitt „Eingaben“).

## Eingaben

Pflichtlektüre beim Bau („muss vollständig gelesen werden“): TPL-09 (Vorlage), KI-Umsetzung 3.5 und 3.5.1, diese Spezifikation, `rules/core-rules.md`, `rules/security-baseline.md`.

Nachschlagen: Konzept (Baustein-Katalog, Rechtemodell, Projektklassen), `platforms.md`, ein bereits gebauter Technologie-Skill als Beispiel.

Offizielle Einstiegsseiten der Hersteller-Dokumentation (Einstieg für die Recherche; der Skill führt sie im Quellenverzeichnis mit Frage und Abrufdatum auf und vertieft sie durch Unterseiten):

| Thema | URL | Stand |
|---|---|---|
| HubSpot Developer Documentation (Einstieg) | <https://developers.hubspot.com/docs> | geprüft 2026-12-14 |
| HubSpot API-Referenz (Übersicht, datumsbasierte Versionen) | <https://developers.hubspot.com/docs/api-reference/overview> | geprüft 2026-12-14 |
| HubSpot Preise und Pläne (nur als Quelle für Lizenz und Kosten) | <https://www.hubspot.com/pricing> | nicht geprüft (Annahme) |


## Abgrenzung

* Sprache und Laufzeit des aufrufenden Codes: `tech-nodejs` (SKL-09), `tech-typescript` (SKL-10), `tech-python` (SKL-01). Dieser Skill ist sprachneutral.
* Andere Systeme für Vorgänge und Automatisierung (Atlassian): `tech-atlassian-rest-api` (SKL-07), `tech-atlassian-automation` (SKL-08).
* Eigene Oberflächen: `tech-react` (SKL-11); Erweiterungen innerhalb der HubSpot-Oberfläche behandelt dieser Skill, soweit die Dokumentation sie vorsieht (Annahme).

## Ergebnisse

Datei `skills/tech-hubspot/SKILL.md` im Format der Plattform (Frontmatter mit `name: tech-hubspot` und Beschreibung, wann der Skill zu laden ist), Kopf nach TPL-02 (Status, Version, Datum, Änderungsprotokoll). Unterdateien (z.B. `reference.md` für lange Referenzen) nur, wo die `SKILL.md` sonst unübersichtlich wird; die `SKILL.md` verweist darauf. Die sieben Pflichtabschnitte in der Reihenfolge von TPL-09 behandeln mindestens folgende Themen:

### 1. Einsatzgebiet

* Einsatzgebiet: Kunden- und Vertriebsdaten (Kontakte, Unternehmen, Deals, Tickets, eigene Objekte), Marketing- und Service-Funktionen; Anbindung per API; Erweiterungen.
* Stärken und Grenzen: Funktionsumfang und Grenzen je Produktbereich und Stufe, Ratenbegrenzung und Mengenbegrenzungen grundsätzlich (ohne Zahlen je Stufe), datumsbasierte API-Versionen als Prinzip.
* Art des Lizenzmodells (Stufen, Plätze, kostenfreie Optionen, Entwicklerkonten) und Kostentreiber, ohne Preise und Kontingentzahlen (diese über Abschnitt 2); Eignung nach Projektklasse (H: Betriebskosten nahe null).
* Hinweis: HubSpot enthält typischerweise personenbezogene Daten; der Skill verweist auf Schutzbedarf und Datenschutzanforderungen des Projekts, ohne sie selbst zu regeln.

### 2. Dokumentation

* Quellenverzeichnis: Einstiegsseiten und Unterseiten (Authentifizierung, Objekte, Eigenschaften, Webhooks, Ratenbegrenzung, Entwicklerprojekte, Testkonten) mit Frage und Abrufdatum; Pflichtquellen für Preise und Lizenzbedingungen, Versionen und Abkündigungen (Entwickler-Changelog), Sicherheitshinweise.
* Hinweis auf die Art der API-Versionierung (datumsbasiert), ohne Versionsstände.

### 3. Zugangsprüfung

* Zu Beginn abzufragen: Konto und Stufe, Berechtigung zum Anlegen von Zugängen, Art der Authentifizierung (Zugang einer privaten Anwendung, OAuth; laut Dokumentation), Test- bzw. Entwicklerkonto getrennt vom Produktivkonto, benötigte Berechtigungsbereiche (so eng wie möglich).
* Bei fehlendem Zugang: Entwicklung gegen synthetische Antworten; Meldung im Rückbericht.
* Zugangsdaten nie im Skill, Repo oder Bericht; Eigentümer des Zugangs (privat/Organisation) ist im Projekt festzuhalten.
* Die Prüfung der Werkzeuge für HubSpot steht noch aus (KI-Umsetzung 9 Nr. 5); der Skill nennt das ausdrücklich.

### 4. Prototyp, Entwicklung, Test

* Prototyp und Entwicklung: Testkonto bzw. Sandbox mit synthetischen Daten; nie echte Kundendaten in Tests oder Prototypen.
* Entwicklung: Paginierung, Ratenbegrenzung, Wiederholung bei Fehlern, Stapelaufrufe, Webhooks (Prüfung der Signatur, Wiederholbarkeit).
* Test: Vertragstests gegen aufgezeichnete synthetische Antworten, Integrationstests gegen Testkonto; Oberflächentests nur bei eigenen Oberflächen.

### 5. Bausteine

* Umsetzung: ein wiederverwendbarer Client für alle HubSpot-Aufrufe; Zuordnung von Objekten, Eigenschaften und Pipelines als Konfiguration je Modul statt im Code; HubSpot-Entwicklerprojekte als Baustein, soweit zutreffend.
* Erkennungsmerkmale für den `drift-checker`: Aufrufe der HubSpot-API außerhalb des Clients; hartkodierte interne Eigenschaftsnamen, Pipeline- oder Phasenkennungen im Modulcode; Eigenschaften oder Objekte, die im Datenmodell nicht stehen.

### 6. Rechtemodell

* Umsetzung: HubSpot-Zugänge (Tokens) umgehen Benutzerrechte; die Anwendung führt die Rechte-Matrix in ihrer Zugriffsschicht serverseitig aus und ruft HubSpot nur von dort auf; der Skill beschreibt, welche Berechtigungsbereiche und Benutzerrechte HubSpot selbst bietet und was davon durchsetzbar ist (grundsätzlich; Einzelheiten über die Quellen in Abschnitt 2).
* Erkennungsmerkmale: HubSpot-Token oder -Schlüssel außerhalb der Zugriffsschicht oder im Client; Zugriff mit einem Zugang, dessen Bereiche weiter sind als die Matrix; Webhook-Endpunkte ohne Prüfung; Rückgabe von HubSpot-Daten an Benutzer ohne Prüfung je Objekt.

### 7. Schemaänderungen und Rollback

* Änderungen an Eigenschaften, Objekten, Pipelines und ihren Typen: erst erweitern (neue Eigenschaft, tolerante Auswertung), später aufräumen; Umbenennen und Löschen vermeiden, Archivieren bevorzugen; Wirkung auf Berichte, Automatisierungen und Integrationen.
* Rollback: Wiederherstellung gelöschter Datensätze und Eigenschaften nur im Rahmen der Möglichkeiten von HubSpot (Fristen und Grenzen über die Quellen in Abschnitt 2); Massenänderungen und Importe nur mit Testlauf im Testkonto und vorheriger Sicherung; API-Versionswechsel rückwärtsverträglich.

Kann-Abschnitte (TPL-09): Fallstricke (interne Namen und Kennungen, Mengenbegrenzungen, Webhook-Wiederholungen), neutrale Beispiele (erfundene Eigenschaften), Prüffragen für den `technology-expert`.

Rückbericht beim Bau an den Koordinator: gelesene Pflichtdateien, Quellen mit Abrufdatum, Annahmen, nicht belegte Aussagen.

## Regeln und Grenzen

* Geltende Regeldateien beim Bau: `rules/core-rules.md`, `rules/security-baseline.md`; Konventionen KI-Umsetzung 5.
* Der Skill enthält keine Zugangsdaten, Secrets, Projektinhalte, Personendaten und keine Angaben einer Organisation (Umgebungen, Konventionen, vorhandene Lizenzen: Regelwerk-Profil; projektbezogene Angaben: Projektdokumentation). Namen von Herstellern und Produkten sind zulässig.
* Der Skill fasst die öffentliche Dokumentation nicht zusammen (KI-Umsetzung 3.5); Kern sind die Abschnitte 3 bis 7. Tagesaktuelle Angaben (Preise, Lizenzbedingungen, Versionsstände, Sicherheitshinweise, Kontingent- und Limitzahlen je Plan) stehen nicht im Skill; er verweist dafür auf die Quellen in Abschnitt 2. Unsicheres ist gekennzeichnet.
* Der Skill beschreibt nur diese Technologie; für Angrenzendes verweist er auf den zuständigen Skill (Abschnitt „Abgrenzung“).
* Die Fachinhalte werden beim Bau aus der offiziellen Dokumentation recherchiert und belegt; diese Spezifikation legt nur fest, welche Themen der Skill behandelt.
* Erstellt wird der Skill nach TPL-09; Ablage in `plugin/` wie im Kopf angegeben. Er entsteht im Plugin-Repo über `spec/` → `plugin/` → `plugin/CHANGELOG.md` (KI-Umsetzung 3.8), nicht über `tech-add`.

## Abnahme

* Der Skill enthält die sieben Pflichtabschnitte in der Reihenfolge von TPL-09; ein Abschnitt, der nicht zutrifft, nennt „entfällt“ mit Begründung oder verweist auf den zuständigen Skill.
* Das Frontmatter enthält `name` und eine Beschreibung, die Technologie und Auslöser nennt; sie unterscheidet den Skill erkennbar von den Nachbar-Skills (Abschnitt „Abgrenzung“).
* Jedes unter „Ergebnisse“ genannte Thema ist behandelt oder ausdrücklich als nicht zutreffend bzw. offen vermerkt.
* Abschnitt 2 ist ein Quellenverzeichnis mit Frage und Abrufdatum je Quelle und enthält die Pflichtquellen für Preise und Lizenzbedingungen, Versionen und Unterstützung (Änderungsprotokoll, Abkündigungen) und Sicherheitshinweise.
* Der Skill enthält keine tagesaktuellen Angaben (Preise, Versionsstände, Sicherheitshinweise, Kontingent- und Limitzahlen je Plan); Abschnitt 1 nennt die Art des Lizenzmodells und die Kostentreiber.
* Abschnitt 5 enthält mindestens ein konkretes, am Code oder an Konfigurationsdateien prüfbares Erkennungsmerkmal für Einzelstücke, Abschnitt 6 mindestens eines für Zugriffe an der Zugriffsschicht vorbei; der `drift-checker` kann danach suchen, ohne Annahmen zu treffen.
* Der Skill weist die ausstehende Werkzeugprüfung (KI-Umsetzung 9 Nr. 5) aus und nimmt keine Werkzeuge als geprüft an.
* Der Skill verlangt synthetische Daten in Prototyp und Test und nennt, wie ein Testkonto zu beschaffen ist (mit Quelle).
* Der Skill enthält keine Secrets, Zugangsdaten, Projekt-, Personen- oder Organisationsdaten (Prüfung durch den `independent-reviewer` mit leerem Kontext).
* Die Zugangsprüfung nennt, wem der Zugang gehört (privat oder Organisation) als im Projekt festzuhaltende Angabe und was bei fehlendem Zugang geschieht.

## Annahmen und offene Punkte

* Annahme: Die Preisseite ist nur als Quelle für Lizenz und Kosten vorgesehen und nicht geprüft; beim Bau zu bestätigen oder zu ersetzen.
* Annahme: Umfang auf CRM-Objekte, API und Entwicklerplattform; Marketing- und Service-Werkzeuge nur, soweit sie für Anwendungen relevant sind.
* Offen: Verfügbare Werkzeuge für HubSpot und ihre Prüfung (KI-Umsetzung 9 Nr. 5).
* Annahme: Skill-Name `tech-hubspot` laut TPL-09 Abschnitt 5 (dort als Annahme geführt).
* Offen: Wie der Skill auf Plattformen ohne Skill-Format (Codex) abgebildet wird, regelt `platforms.md`.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
