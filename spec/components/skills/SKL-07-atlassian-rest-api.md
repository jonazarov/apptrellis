---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-07 Technologie-Skill Atlassian REST API

Ziel in `plugin/`: `skills/tech-atlassian-rest-api/SKILL.md` (Skill-Name `tech-atlassian-rest-api`)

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

Fachwissen zur Anbindung von Atlassian-Produkten (Jira, Confluence) über ihre REST-Schnittstellen aus eigenem Code: Einsatzgebiet, Zugang, Entwicklung, Baustein-Katalog, Rechtemodell, Schemaänderungen. Regeln, die innerhalb von Atlassian laufen, behandelt `tech-atlassian-automation` (SKL-08).

## Quellen

* KI-Umsetzung: 3.5 (Inhalt eines Technologie-Skills, Nutzung, Lebenszyklus), 3.5.1 (Initiale Ausstattung: Atlassian REST API), 3.4 (`technology-expert`, `drift-checker`), 3.6 (Projektklassen).
* Konzept: Phase 2 „Architektur und Technologie“; Baustein-Katalog (Einheitlichkeit durch Bauweise); Rechtemodell (Zugriffsschicht); Projektklassen H, T, E.
* Andere Bestandteile: TPL-09 (Vorlage und Liste der initialen Skills, Nr. 7), AGT-06 (`technology-expert`), CMD-15 (`tech-add`).

## Auslöser und Voraussetzungen

* Der Skill wird geladen, wenn der Koordinator ihn einem Fachexperten übergibt, weil die Technologie für das Projekt infrage kommt oder gewählt ist (KI-Umsetzung 3.5, Nutzung), und vom `technology-expert` für die Bewertung. Die Beschreibung im Frontmatter steuert das Laden: Sie nennt die Technologie, Atlassian, Jira, Confluence, REST-Aufruf, JQL, Webhook und den Zugriff aus eigenem Code (nicht: Automatisierungsregeln in Jira).
* Voraussetzung für die Nutzung im Projekt: Die Zugangsprüfung (Pflichtabschnitt 3) ist durchgeführt; ohne Zugang meldet der Fachexperte das im Rückbericht.
* Voraussetzung für den Bau: Zugriff auf die offizielle Dokumentation (Abschnitt „Eingaben“).

## Eingaben

Pflichtlektüre beim Bau („muss vollständig gelesen werden“): TPL-09 (Vorlage), KI-Umsetzung 3.5 und 3.5.1, diese Spezifikation, `rules/core-rules.md`, `rules/security-baseline.md`.

Nachschlagen: Konzept (Baustein-Katalog, Rechtemodell, Projektklassen), `platforms.md`, ein bereits gebauter Technologie-Skill als Beispiel.

Offizielle Einstiegsseiten der Hersteller-Dokumentation (Einstieg für die Recherche; der Skill führt sie im Quellenverzeichnis mit Frage und Abrufdatum auf und vertieft sie durch Unterseiten):

| Thema | URL | Stand |
|---|---|---|
| Jira Cloud platform REST API v3 (Einstieg) | <https://developer.atlassian.com/cloud/jira/platform/rest/v3/intro/> | Seite per Websuche als vorhanden bestätigt (Abruf der Seite selbst nicht auswertbar), geprüft 2026-12-14 |
| Confluence Cloud REST API v2 (Einstieg) | <https://developer.atlassian.com/cloud/confluence/rest/v2/intro/> | geprüft 2026-12-14 |
| Jira Software (Agile) Cloud REST API | <https://developer.atlassian.com/cloud/jira/software/rest/intro/> | per Websuche als vorhanden bestätigt, geprüft 2026-12-14 |
| Jira Data Center REST APIs | <https://developer.atlassian.com/server/jira/platform/rest-apis/> | nicht geprüft (Annahme) |
| Confluence Data Center REST API | <https://developer.atlassian.com/server/confluence/rest/> | nicht geprüft (Annahme) |


## Abgrenzung

* Atlassian Automatisierungen (Regeln mit Trigger, Bedingung, Aktion innerhalb von Jira/Confluence): `tech-atlassian-automation` (SKL-08). Dieser Skill behandelt den Zugriff aus eigenem Code; er nennt die Schnittstelle zwischen beiden (Web-Anfrage einer Regel an einen eigenen Dienst, Webhook) und verweist für die Regelseite.
* Programmiersprache und Laufzeit des aufrufenden Codes: `tech-nodejs` (SKL-09), `tech-typescript` (SKL-10), `tech-python` (SKL-01); dieser Skill ist sprachneutral.
* Apps für die Atlassian-Plattform (Forge, Connect) sind nicht Gegenstand; der Skill erwähnt sie nur, soweit sie die Authentifizierung betreffen (Annahme).

## Ergebnisse

Datei `skills/tech-atlassian-rest-api/SKILL.md` im Format der Plattform (Frontmatter mit `name: tech-atlassian-rest-api` und Beschreibung, wann der Skill zu laden ist), Kopf nach TPL-02 (Status, Version, Datum, Änderungsprotokoll). Unterdateien (z.B. `reference.md` für lange Referenzen) nur, wo die `SKILL.md` sonst unübersichtlich wird; die `SKILL.md` verweist darauf. Die sieben Pflichtabschnitte in der Reihenfolge von TPL-09 behandeln mindestens folgende Themen:

### 1. Einsatzgebiet

* Einsatzgebiet: Lesen und Schreiben von Vorgängen, Projekten, Seiten, Benutzern und Berechtigungen aus eigenem Code; Eignung als Datenquelle oder -senke einer Anwendung.
* Stärken und Grenzen: unterschiedliche Schnittstellen je Produkt und Variante (Cloud, Data Center), API-Versionen (v2/v3) und Auslaufen von Schnittstellen, Atlassian Document Format, Paginierung, Ratenbegrenzung, Verfügbarkeit von Feldern je Projekt.
* Lizenzmodell und Kostentreiber: Zugriff setzt eine lizenzierte Instanz voraus; der Skill nennt die Art des Lizenzmodells und was die API-Nutzung grundsätzlich begrenzt, ohne Preise und Kontingentzahlen (diese über Abschnitt 2).
* Eignung nach Projektklasse; Klasse H: Betriebskosten nahe null, grundsätzliche Aussage, ob ein kostenfreier Plan infrage kommt.

### 2. Dokumentation

* Quellenverzeichnis: Einstiegsseiten und Unterseiten (Authentifizierung, Paginierung, Ratenbegrenzung, Webhooks, JQL, Änderungsprotokoll der API) mit Frage und Abrufdatum; Pflichtquellen für Preise und Lizenzbedingungen, Versionen und Abkündigungen (Änderungsprotokoll der API), Sicherheitshinweise.
* API-Version, gegen die die Bauweise beschrieben ist (Cloud v3, Confluence v2; Data Center getrennt ausgewiesen), soweit die Anweisungen davon abhängen.

### 3. Zugangsprüfung

* Zu Beginn abzufragen: Cloud oder Data Center; Instanz-Adresse; Art der Authentifizierung (API-Token mit Basisauthentifizierung für Skripte, OAuth 2.0 für Integrationen, weitere laut Dokumentation); Testinstanz bzw. Testprojekt getrennt von Produktion; verfügbare Werkzeuge (Konnektoren, Kommandozeile, HTTP-Werkzeug).
* Bei fehlendem Zugang: Entwicklung gegen aufgezeichnete, synthetische Antworten; Meldung im Rückbericht.
* Zugangsdaten werden nie im Skill, im Repo oder in Berichten gespeichert; wem der Zugang gehört (privat/Organisation) ist im Projekt festzuhalten. Die Prüfung der Werkzeuge für Atlassian steht nicht in KI-Umsetzung 9 Nr. 5 und ist als offen zu kennzeichnen.

### 4. Prototyp, Entwicklung, Test

* Prototyp: gegen Testinstanz oder Mock-Server; nur synthetische Daten.
* Entwicklung: Paginierung, Ratenbegrenzung (Wiederholung mit Wartezeit), Fehlerbehandlung, gezielte Feldauswahl und Abfragelimits, Umgang mit Atlassian Document Format.
* Test: Vertragstests gegen aufgezeichnete synthetische Antworten, Integrationstests gegen Testinstanz; Oberflächentests entfallen, soweit der Code keine Oberfläche hat.

### 5. Bausteine

* Umsetzung: ein wiederverwendbarer Client als einzige Stelle für Atlassian-Aufrufe; Abfragen (Filter, Feldzuordnung, Projektschlüssel) als Konfiguration je Modul, nicht im Code.
* Erkennungsmerkmale für den `drift-checker`: HTTP-Aufrufe auf Pfade mit `/rest/api/` bzw. `/wiki/api/` außerhalb des Clients; hartkodierte Feldkennungen der Form `customfield_` im Modulcode; hartkodierte Abfragen oder Projektschlüssel im Modulcode; eigene Paginierungsschleifen je Modul.

### 6. Rechtemodell

* Umsetzung: Atlassian-Aufrufe nur serverseitig aus der Zugriffsschicht; Entscheidung und Folgen darstellen, ob mit Dienstkonto oder im Namen des Benutzers (OAuth) gearbeitet wird, und wie die Matrix des Projekts auf Atlassian-Berechtigungen abgebildet wird; Durchsetzung je Objekt, Standard verboten.
* Erkennungsmerkmale: Atlassian-Token oder -Zugangsdaten außerhalb der Zugriffsschicht oder in Client-Code; Aufrufe mit einem Dienstkonto mit weitreichenden Rechten ohne Prüfung der Berechtigung des anfragenden Benutzers; Atlassian-Aufrufe aus Oberflächencode.

### 7. Schemaänderungen und Rollback

* Auswirkungen von Änderungen an Feldern, Workflows und Vorgangstypen der Instanz auf den Code: erst erweitern (neues Feld, tolerante Auswertung), später aufräumen; keine Annahme fester Feldkennungen.
* API-Änderungen (Auslaufen von Endpunkten): Änderungsprotokoll der API beobachten; Versionswechsel rückwärtsverträglich.
* Rollback: Code-Stand zurücksetzen; Änderungen an Daten und Konfiguration der Instanz sind meist nicht rückgängig zu machen, daher Sicherung bzw. Export vorher und Testlauf bei Massenänderungen; was die Instanz an Wiederherstellung bietet, mit Verweis auf die Quelle in Abschnitt 2.

Kann-Abschnitte (TPL-09): Fallstricke (Paginierung, Ratenbegrenzung, Dokumentformat, Zeitzonen), neutrale Beispiele (erfundene Projekte und Felder), Prüffragen für den `technology-expert`.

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
* Der Skill trennt durchgängig Cloud und Data Center und nennt, welche Aussage für welche Variante gilt.
* Authentifizierungsarten sind mit Eignung je Einsatz (Skript, Integration) und Verweis auf die Dokumentation beschrieben, ohne Beispiel-Zugangsdaten.
* Der Skill enthält keine Secrets, Zugangsdaten, Projekt-, Personen- oder Organisationsdaten (Prüfung durch den `independent-reviewer` mit leerem Kontext).
* Die Zugangsprüfung nennt, wem der Zugang gehört (privat oder Organisation) als im Projekt festzuhaltende Angabe und was bei fehlendem Zugang geschieht.

## Annahmen und offene Punkte

* Annahme: Umfang Jira und Confluence; Jira Service Management und weitere Produkte nur, soweit die Dokumentation es im Einstieg nahelegt.
* Annahme: Die Data-Center-Seiten (zwei URLs oben) sind nicht geprüft; sie sind beim Bau zu bestätigen oder zu ersetzen.
* Offen: Werkzeuge für Atlassian (Konnektor, Kommandozeile) und ihre Prüfung (KI-Umsetzung 9 Nr. 5 nennt Atlassian nicht).
* Annahme: Skill-Name `tech-atlassian-rest-api` laut TPL-09 Abschnitt 5 (dort als Annahme geführt).
* Offen: Wie der Skill auf Plattformen ohne Skill-Format (Codex) abgebildet wird, regelt `platforms.md`.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
