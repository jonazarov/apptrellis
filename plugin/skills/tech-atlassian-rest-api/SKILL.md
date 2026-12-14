---
name: tech-atlassian-rest-api
description: Fachwissen zur Anbindung von Atlassian Jira und Confluence über ihre REST-Schnittstellen aus eigenem Code (REST-Aufruf, JQL, Webhook, API-Token, OAuth 2.0, Paginierung, Ratenbegrenzung, Atlassian Document Format). Laden bei Plattformvergleich, Prototyp, Entwicklung, Test, Entwurf von Bausteinen oder Rechtemodell, wenn Jira oder Confluence Datenquelle oder -senke einer Anwendung ist. Nicht für Automatisierungsregeln innerhalb von Jira oder Confluence (tech-atlassian-automation), nicht für die aufrufende Sprache (tech-nodejs, tech-typescript, tech-python).
status: draft
version: 0.1.0
date: 2026-12-14
---
<!-- spec: SKL-07 -->

# Atlassian REST API

Zugriff auf Jira und Confluence aus eigenem Code über die REST-Schnittstellen der Hersteller. Der Skill ist sprachneutral. Aussagen gelten, wenn nicht anders vermerkt, für **Atlassian Cloud**; Aussagen zu **Data Center** sind als solche gekennzeichnet und weniger belegt.

Abgrenzung:

* Regeln innerhalb von Atlassian (Trigger, Bedingung, Aktion): `tech-atlassian-automation`. Übergabe zwischen beiden: Eine Regel ruft per „Web-Anfrage“ einen eigenen Dienst auf, oder Jira ruft per Webhook an (Abschnitt 4 und 6); die Regelseite beschreibt der andere Skill.
* Sprache und Laufzeit: `tech-nodejs`, `tech-typescript`, `tech-python`.
* Apps für die Atlassian-Plattform (Forge, Connect) sind nicht Gegenstand; erwähnt nur, soweit sie die Anmeldung betreffen.

## Inhalt

1. [Einsatzgebiet](#1-einsatzgebiet)
2. [Dokumentation](#2-dokumentation)
3. [Zugangsprüfung](#3-zugangsprüfung)
4. [Prototyp, Entwicklung, Test](#4-prototyp-entwicklung-test)
5. [Bausteine](#5-bausteine)
6. [Rechtemodell](#6-rechtemodell)
7. [Schemaänderungen und Rollback](#7-schemaänderungen-und-rollback)
8. [Fallstricke, Beispiel, Prüffragen](#8-fallstricke-beispiel-prüffragen)
9. [Änderungsprotokoll](#9-änderungsprotokoll)

## 1. Einsatzgebiet

**Einsatz:** Vorgänge (Jira „work items“/„issues“), Projekte, Seiten, Benutzer und Berechtigungen lesen und schreiben; Jira oder Confluence als Datenquelle oder -senke einer Anwendung; Ereignisse per Webhook empfangen.

**Stärken:** Weit gefasste, dokumentierte Schnittstellen je Produkt (Jira Cloud Platform REST API v3, Jira Software, Confluence Cloud REST API v2); Webhooks mit JQL-Filter; Anmeldung per API-Token oder OAuth 2.0.

**Grenzen (Cloud):**

* Je Produkt und Variante unterschiedliche Schnittstellen und Versionen (Jira v2/v3, Confluence v1/v2; Data Center eigene Referenz).
* Auslaufende Schnittstellen: Die Suche `/rest/api/3/search` wurde nach Community-Beiträgen von Atlassian durch `/rest/api/3/search/jql` mit `nextPageToken` ersetzt (ohne `total`); das Token läuft nach 7 Tagen ab (RFC-61, Quelle 8). Der offizielle Änderungsprotokoll-Eintrag CHANGE-2046 wurde nicht gefunden: Datum der Abschaltung nicht verifiziert. Confluence-v1-Endpunkte werden schrittweise zugunsten v2 abgeschaltet, einzelne Fristen wurden verschoben (Quelle 9, nur Community-Beiträge, Daten nicht verifiziert).
* Neue Grenzen laut Jira-Änderungsprotokoll (Quelle 3): Felder ohne Größenbegrenzung auf 25 MB je Feld begrenzt ab 2026-12-14; JQL auf Feldänderungsverlauf (`WAS`, `CHANGED`, `UPDATEDBY()`) mit Standardfenster von einem Jahr ab 2027-01-11; Massenabruf `POST /rest/api/3/issue/bulkfetch` für reine Unteraufgaben/Kinder auf 100 ab 2027-05-31.
* Atlassian Document Format (ADF) für Kommentare und mehrzeilige Felder in v3 (Quelle 6); Paginierung; Ratenbegrenzung; Felder und Vorgangstypen unterscheiden sich je Projekt.
* Anonyme Aufrufe der Jira-Expression-Endpunkte sind veraltet und liefern ab 2027-06-07 den Status 401 (Quelle 3).

**Data Center:** Eigene REST-Referenz mit anderen Versionsständen (Jira Data Center Seite verweist auf v12000, Confluence auf v10223/v1110, Quellen 10, 11; Authentifizierung und Paginierung dort nicht ausgewertet). Atlassian hat laut Suchergebnissen als Ende von Data Center den 2029-03-28 genannt (Quelle 12, nur Suchzusammenfassung, nicht von der Seite abgerufen: nicht verifiziert). Neue Projekte sind danach auf Cloud auszurichten.

**Lizenzmodell und Betriebskosten (Abruf 2026-12-14):**

* Zugriff setzt eine lizenzierte Instanz voraus. Jira Cloud Free: bis 10 Benutzer; Standard, Premium, Enterprise bis 100.000 Benutzer; Audit-Protokolle in Free nicht enthalten (Quelle 13). Preise je Benutzer: **nicht verifiziert** (die Preisseite lieferte keinen Inhalt); Quelle zum Nachschlagen: https://www.atlassian.com/software/jira/pricing.
* Die REST-Nutzung selbst ist nicht gesondert bepreist; sie ist begrenzt durch Ratenbegrenzung: Seit 2026-03-02 gilt für Forge-, Connect- und OAuth-2.0-(3LO-)Apps ein punktebasiertes Stundenkontingent (65.000 Punkte je Stunde im globalen Pool, bis 500.000 je Mandant nach Prüfung), Spitzenlimits je Sekunde und Limits je Vorgang für Schreibzugriffe; Verkehr mit API-Token ist davon nicht betroffen (Quelle 4). Das Verhalten für API-Token-Verkehr kann trotzdem durch Spitzenlimits begrenzt werden (Quelle 4 nennt Spitzenlimits allgemein; nicht verifiziert für Token).
* Klasse H (Betriebskosten nahe null): geeignet, wenn die Instanz im kostenlosen Plan (bis 10 Benutzer) ausreicht und kein Audit-Protokoll nötig ist; sonst offen.

## 2. Dokumentation

Alle Quellen abgerufen 2026-12-14.

| Nr. | Quelle | Link | Hinweis |
|---|---|---|---|
| 1 | Jira Cloud Platform REST API v3, Einstieg | https://developer.atlassian.com/cloud/jira/platform/rest/v3/intro/ | Seite im Abruf nicht auswertbar (dynamisch); Inhalt aus Unterseiten |
| 2 | Confluence Cloud REST API v2, Einstieg | https://developer.atlassian.com/cloud/confluence/rest/v2/intro/ | nur Anfang ausgewertet: Apps mit JWT oder OAuth 2.0, direkter Zugriff mit Basisauthentifizierung |
| 3 | Jira Cloud Änderungsprotokoll | https://developer.atlassian.com/cloud/jira/platform/changelog/ | Einträge Nov./Dez. 2026 |
| 4 | Ratenbegrenzung Jira Cloud | https://developer.atlassian.com/cloud/jira/platform/rate-limiting/ | |
| 5 | Basisauthentifizierung mit API-Token | https://developer.atlassian.com/cloud/jira/platform/basic-auth-for-rest-apis/ | |
| 6 | Atlassian Document Format | https://developer.atlassian.com/cloud/jira/platform/apis/document/structure/ | |
| 7 | OAuth 2.0 (3LO) | https://developer.atlassian.com/cloud/jira/platform/oauth-2-3lo-apps/ | |
| 8 | RFC-61 neue Suche (Community) | https://community.developer.atlassian.com/t/rfc-61-evolving-search-capabilities-addressing-scalability-with-a-new-enhanced-search-api/83027 | nur über Suchergebnis belegt |
| 9 | Confluence v1-Abkündigung (Community) | https://community.developer.atlassian.com/t/update-to-confluence-v1-api-deprecation-timeline/79687/1 | nur über Suchergebnis belegt |
| 10 | Jira Data Center REST | https://developer.atlassian.com/server/jira/platform/rest-apis/ | Seite vorhanden; Inhalt unvollständig ausgewertet |
| 11 | Confluence Data Center REST | https://developer.atlassian.com/server/confluence/rest/ | Seite vorhanden; Inhalt unvollständig ausgewertet |
| 12 | Data Center Ende der Laufzeit | https://www.atlassian.com/licensing/data-center-end-of-life | Seite lieferte keinen Inhalt; Datum nur aus Suche, nicht verifiziert |
| 13 | Jira Cloud Pläne | https://support.atlassian.com/jira-cloud-administration/docs/explore-jira-cloud-plans/ | |
| 14 | API-Tokens verwalten | https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/ | |
| 15 | Jira Webhooks | https://developer.atlassian.com/cloud/jira/platform/webhooks/ | |
| 16 | Jira Software (Agile) Cloud REST | https://developer.atlassian.com/cloud/jira/software/rest/intro/ | nicht abgerufen (Annahme aus SKL-07) |

Bezogene Version(en): Jira Cloud Platform REST API v3 (Quelle 1; Version 2 nur bei Klartext statt ADF), Confluence Cloud REST API v2 (Quelle 2), Stand 2026-12-14. Data Center: Jira REST v12000, Confluence v10223/v1110 laut Verweisen der Seiten; nicht geprüft, welche zu welcher Produktversion gehört.

## 3. Zugangsprüfung

Zu Beginn im Projekt abzufragen (keine Werte im Skill oder Repo):

1. Cloud oder Data Center; Adresse der Instanz.
2. Art der Anmeldung (Cloud):
   * **API-Token mit Basisauthentifizierung** (`Authorization: Basic base64(E-Mail:Token)`): nach Atlassian nur für einfache Skripte und manuelle Aufrufe; Passwörter sind veraltet (Quelle 5). Token laufen standardmäßig nach einem Jahr ab, einstellbar 1 bis 365 Tage; **Token mit Bereichen (scoped)** werden empfohlen, ihre Aufrufe gehen über `https://api.atlassian.com/ex/jira/{cloudId}` bzw. `…/ex/confluence/{cloudId}` (Quelle 14). Dienstkonten erhalten Token über die Atlassian-Administration.
   * **OAuth 2.0 (3LO)** für Integrationen im Namen von Benutzern: Autorisierung bei `auth.atlassian.com`, Aufrufe über `https://api.atlassian.com/ex/jira/{cloudId}/…`, Bereich `offline_access` für Aktualisierungs-Token (rotierend, 90 Tage Inaktivität), Bereiche je Operation in der Referenz (Quelle 7). Apps, die Benutzer ihre API-Token abgeben lassen, entsprechen nicht den Sicherheitsanforderungen von Atlassian (Quelle 5).
   * Forge (OAuth 2.0) und Connect (JWT) für Apps der Plattform: nicht Gegenstand.
3. Testinstanz oder Testprojekt getrennt von Produktion.
4. Verfügbare Werkzeuge: Konnektoren, Kommandozeile, HTTP-Werkzeug. **Die Prüfung der Werkzeuge für Atlassian ist offen** (in KI-Umsetzung 9 Nr. 5 nicht genannt); im Rückbericht als offen kennzeichnen.

Wem Instanz, Token und Konto gehören (privat oder Organisation), ist im Projekt festzuhalten (`project-profile.md`). Zugangsdaten nie in Skill, Repo oder Bericht.

**Bei fehlendem Zugang:** Entwicklung gegen aufgezeichnete, synthetische Antworten (Mock-Server); Meldung im Rückbericht.

## 4. Prototyp, Entwicklung, Test

**Prototyp:** gegen Testinstanz oder Mock; nur synthetische Daten; Konto mit den geringsten nötigen Rechten.

**Entwicklung:**

* **Paginierung:** Jira-Suche über `/rest/api/3/search/jql` mit `nextPageToken` und `maxResults` (kein `total`, Quelle 8); andere Jira-Listen mit `startAt`/`maxResults`; Confluence v2 mit Cursor über Links in der Antwort (Quelle 2, nicht ausgewertet: Struktur im Dokument nachschlagen). Immer bis zum Ende abrufen, Schleife mit Obergrenze.
* **Ratenbegrenzung:** Bei Status 429 mindestens `Retry-After` abwarten, sonst exponentielles Warten mit Zufallsanteil, begrenzte Wiederholungen, nur idempotente Anfragen wiederholen; Header `RateLimit-Reason`, `X-RateLimit-*` beachten; Last senken durch Bündeln, gezielte Feldauswahl, Zwischenspeicher mit ETag und Webhooks statt Abfragen (Quelle 4).
* Schreibzugriffe auf denselben Vorgang: höchstens 20 je 2 Sekunden und 100 je 30 Sekunden (Quelle 4).
* **Felder gezielt anfordern** (`fields=`), Abfragen begrenzen.
* **ADF:** In v3 sind Kommentare und mehrzeilige Felder JSON mit `version`, `type: "doc"`, `content` (Quelle 6). Bibliothek oder eigener Baustein für Umwandlung von und nach Text.
* **Webhooks** (Quelle 15): Registrierung in der Verwaltung oder dynamisch per REST (läuft nach 30 Tagen ab, mit PUT verlängern; bis 5 je Benutzer und Mandant bei OAuth-2.0-Apps, bis 100 bei Connect); Signatur im Header `X-Hub-Signature` (HMAC, SHA-256; Vergleich zeitkonstant, Rohdaten verwenden); Wiederholungen bis fünfmal bei 408, 409, 425, 429, 5xx; Duplikate über `X-Atlassian-Webhook-Identifier` erkennen; schnell antworten, Verarbeitung asynchron; HTTPS mit öffentlich vertrauenswürdigem Zertifikat. Bei OAuth-2.0-Webhooks stattdessen Bearer-Token im Header `Authorization`.
* **Zeitzonen und Datumsformate** der Instanz beachten (Fallstrick).

**Test:**

* Vertragstests gegen aufgezeichnete, synthetische Antworten (inkl. leere Seite, letzte Seite, 429, 401, 403, 404).
* Integrationstests gegen Testinstanz; Testdaten mit Kennung, danach aufräumen.
* Oberflächentests entfallen, soweit der Code keine Oberfläche hat.

## 5. Bausteine

**Umsetzung:**

* Ein **wiederverwendbarer Atlassian-Client** als einzige Stelle für Atlassian-Aufrufe (Anmeldung, Paginierung, Wiederholung bei 429, ADF-Umwandlung, Fehlerabbildung).
* Abfragen (JQL-Filter), **Feldzuordnung** (logischer Name auf Feldkennung), Projektschlüssel und Vorgangstypen als **Konfiguration je Modul** (Datei, gegen das Schema des Katalogs geprüft), nicht im Code.
* Webhook-Empfänger als gemeinsamer Baustein (Signaturprüfung, Duplikaterkennung).

**Erkennungsmerkmale für den `drift-checker`:**

1. HTTP-Aufrufe auf Pfade mit `/rest/api/`, `/rest/agile/` oder `/wiki/api/` bzw. auf `api.atlassian.com/ex/` außerhalb der Datei des Clients (Suche in allen `*.ts`, `*.js`, `*.py` außer dem Client-Modul).
2. Hartkodierte Feldkennungen der Form `customfield_` im Modulcode (Treffer außerhalb der Konfigurationsdateien).
3. Hartkodierte JQL-Texte (`project =`, `assignee =`, `ORDER BY` in Zeichenketten) oder Projektschlüssel im Modulcode statt Konfiguration.
4. Eigene Paginierungsschleifen (`startAt`, `nextPageToken`, `maxResults` in Modulcode) statt Aufruf der Paginierung des Clients.
5. Eigene 429-Behandlung oder eigene Basic-Auth-Kopfzeilen (`Authorization: Basic`) im Modul.

## 6. Rechtemodell

**Umsetzung:**

* Atlassian-Aufrufe nur **serverseitig aus der Zugriffsschicht**; keine Atlassian-Token oder -Aufrufe im Oberflächencode.
* **Entscheidung Dienstkonto oder Benutzerkontext:** (a) Dienstkonto mit API-Token: einfach, aber das Konto sieht, was seine Atlassian-Rechte erlauben; die Anwendung muss die Matrix des Projekts selbst je Anfrage und je Objekt durchsetzen und darf nur das herausgeben, was dem anfragenden Benutzer erlaubt ist. (b) OAuth 2.0 (3LO) im Namen des Benutzers: Atlassian prüft die Rechte des Benutzers mit; die Matrix ist trotzdem in der Zugriffsschicht durchzusetzen, Atlassian-Rechte sind nur eine zweite Grenze (die Rechte des Benutzers begrenzen die App unabhängig vom Bereich, Quelle 7). Beide Wege im Projekt entscheiden und begründen.
* Abbildung der Matrix: Rollen der Anwendung auf Atlassian-Gruppen oder Projektrollen; Standard verboten.
* Dienstkonto mit minimalen Rechten und mit Token mit Bereichen; Token in Umgebung oder Geheimnisverwaltung, mit Ablauf und Rotation.

**Erkennungsmerkmale für den `drift-checker`:**

1. Atlassian-Token oder -Zugangsdaten (`ATLASSIAN_`, `JIRA_API_TOKEN`, `Authorization: Basic`, `client_secret` von Atlassian) außerhalb der Zugriffsschicht, in Oberflächencode oder in Dateien des Repos.
2. Aufrufe mit einem Dienstkonto mit weitreichenden Rechten ohne vorherige Prüfung der Berechtigung des anfragenden Benutzers in derselben Funktion.
3. Atlassian-Aufrufe (`fetch`, `axios`, `requests`) in Komponenten des Browsers.
4. Webhook-Empfänger ohne Signaturprüfung (`X-Hub-Signature`) oder ohne Vergleich mit zeitkonstanter Funktion.

## 7. Schemaänderungen und Rollback

* **Felder, Workflows, Vorgangstypen der Instanz** ändern sich unabhängig vom Code: erst erweitern (neues Feld, tolerante Auswertung, Standardwert bei fehlendem Feld), später aufräumen; keine festen Feldkennungen annehmen, Zuordnung aus der Konfiguration lesen und beim Start prüfen.
* **API-Änderungen:** Änderungsprotokoll der API beobachten (Quelle 3); Versionswechsel rückwärtsverträglich (neue und alte Antwortform lesen, bis die alte abgeschaltet ist); Frist nicht annehmen, im Änderungsprotokoll belegen.
* **Rollback:** Code-Stand zurücksetzen (Client und Konfiguration gemeinsam). Änderungen an Daten und Konfiguration der Instanz sind meist nicht rückgängig zu machen; daher vor Massenänderungen Export bzw. Sicherung und Testlauf mit kleiner Menge im Testprojekt. Was die Instanz an Wiederherstellung bietet (z.B. Papierkorb, Sicherung): **nicht verifiziert**; Quelle zu klären, bevor sich ein Projekt darauf verlässt.
* Verlängerung dynamischer Webhooks (30 Tage) als Betriebsaufgabe: Ausfall = keine Ereignisse.

## 8. Fallstricke, Beispiel, Prüffragen

**Fallstricke:** Paginierung ohne `total`; Token der Suche läuft ab; Ratenbegrenzung ab 2026-03-02 für Apps; ADF statt Klartext; Zeitzonen; Felder fehlen je Projekt; Hinweise zu „work item“ statt „issue“ in neuer Oberflächensprache; Basic-Auth-Token laufen standardmäßig nach einem Jahr ab; Webhook-Registrierung läuft ab; Free-Plan ohne Audit-Protokoll.

**Beispiel (erfunden):** Modul „Störungsliste“ liest Vorgänge des Projekts mit Schlüssel `DEMO`. Die Konfiguration nennt JQL `project = DEMO AND statusCategory != Done`, die Felder `summary`, `status` und das logische Feld „Priorität Kunde“ mit Zuordnung zu einer Feldkennung. Der Client holt Seiten bis das Token leer ist.

**Prüffragen für den `technology-expert`:**

1. Cloud oder Data Center? Welche Frist bis zum Ende von Data Center?
2. Skript (API-Token) oder Integration (OAuth 2.0)?
3. Dienstkonto oder Benutzerkontext, und wie ist die Matrix abgebildet?
4. Wird die Ratenbegrenzung eingehalten (Last je Stunde)?
5. Welche Felder und Workflows ändern sich voraussichtlich?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-07 |
