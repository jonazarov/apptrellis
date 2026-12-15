---
name: tech-atlassian-rest-api
description: "Fachwissen zur Anbindung von Jira und Confluence über REST aus eigenem Code: JQL, Webhook, API-Token, OAuth 2.0, Paginierung, Ratenbegrenzung. Nicht für Automatisierungsregeln (tech-atlassian-automation)."
status: draft
version: 0.2.0
date: 2026-12-15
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

* Je Produkt und Variante unterschiedliche Schnittstellen und Versionen (Jira v2/v3, Confluence v1/v2; Data Center eigene Referenz). Schnittstellen laufen im Lauf der Zeit aus (z.B. Suche mit `nextPageToken` statt `total`, Confluence v1 zugunsten v2); Fristen nicht annehmen, im Änderungsprotokoll nachschlagen (Quellen 3, 18).
* Atlassian Document Format (ADF) für Kommentare und mehrzeilige Felder in v3 (Quelle 6); Paginierung; Ratenbegrenzung; Felder und Vorgangstypen unterscheiden sich je Projekt.

**Data Center:** eigene REST-Referenz (Quellen 10, 11), eigener Lebenszyklus; Ende der Laufzeit über Quelle 12 abrufen. Aussagen dieses Skills gelten für Cloud, wenn nicht anders vermerkt; Data Center ist nicht ausgewertet. Neue Projekte sind auf Cloud auszurichten.

**Lizenzmodell und Kostentreiber:**

* Zugriff setzt eine lizenzierte Instanz voraus; Abonnement je Benutzer mit Stufen (kostenloser Plan mit kleiner Benutzerzahl, bezahlte Stufen mit größerem Umfang und zusätzlichen Funktionen wie Audit-Protokollen). Kostentreiber: Benutzerzahl und Stufe. Preise und Planumfang über Quellen 13 und 17.
* Die REST-Nutzung selbst ist nicht gesondert bepreist, aber durch Ratenbegrenzung gebunden (Abschnitt 4). Kontingente und Limits können je Art des Zugangs (App, API-Token) verschieden sein und ändern sich; aktuell über Quelle 4 abrufen.
* Eignung: Klasse H (Betriebskosten nahe null) nur, wenn die Instanz im kostenlosen Plan auskommt und die dort fehlenden Funktionen (z.B. Audit-Protokolle) nicht gebraucht werden; sonst offen. Klassen E und T: je nach Bedarf der Organisation.

## 2. Dokumentation

Quellenverzeichnis. Preise, Versionen, Abkündigungen und Sicherheitshinweise stehen nicht im Skill; sie werden bei Bedarf über die Pflichtzeilen abgerufen. Bezug der Bauweise: Jira Cloud Platform REST API v3 (Version 2 nur bei Klartext statt ADF) und Confluence Cloud REST API v2.

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| Quelle 1: Jira Cloud Platform REST API v3, Einstieg | Aufbau, Authentifizierung, Endpunkte | https://developer.atlassian.com/cloud/jira/platform/rest/v3/intro/ | 2026-12-14 (Seite dynamisch, nur teilweise auswertbar) |
| Quelle 2: Confluence Cloud REST API v2, Einstieg | Aufbau, Authentifizierung, Paginierung | https://developer.atlassian.com/cloud/confluence/rest/v2/intro/ | 2026-12-14 (nur Anfang ausgewertet) |
| Quelle 3: Versionen und Unterstützung: Jira Cloud Änderungsprotokoll | Änderungen, Abkündigungen, neue Grenzen | https://developer.atlassian.com/cloud/jira/platform/changelog/ | 2026-12-14 |
| Quelle 18: Versionen und Unterstützung: Confluence Cloud Änderungsprotokoll | Änderungen, Abkündigungen Confluence | https://developer.atlassian.com/cloud/confluence/changelog/ | 2026-12-15 |
| Quelle 12: Versionen und Unterstützung: Data Center Ende der Laufzeit | Unterstützungszeitraum Data Center | https://www.atlassian.com/licensing/data-center-end-of-life | 2026-12-14 (Seite lieferte keinen Inhalt; nicht geprüft) |
| Quelle 13: Preise und Lizenzbedingungen: Jira Cloud Pläne | Planumfang, Benutzerzahlen, Funktionen je Plan | https://support.atlassian.com/jira-cloud-administration/docs/explore-jira-cloud-plans/ | 2026-12-14 |
| Quelle 17: Preise und Lizenzbedingungen: Jira Preisseite | Preise je Benutzer und Stufe | https://www.atlassian.com/software/jira/pricing | 2026-12-15 (Titel abrufbar, Inhalt gekürzt) |
| Quelle 19: Sicherheitshinweise: Atlassian Security Advisories | offene Sicherheitshinweise | https://www.atlassian.com/trust/security/advisories | 2026-12-15 (abrufbar, Inhalt gekürzt) |
| Quelle 4: Ratenbegrenzung Jira Cloud | Limits, Kopfzeilen, Wiederholung | https://developer.atlassian.com/cloud/jira/platform/rate-limiting/ | 2026-12-14 |
| Quelle 5: Basisauthentifizierung mit API-Token | Anmeldung für Skripte | https://developer.atlassian.com/cloud/jira/platform/basic-auth-for-rest-apis/ | 2026-12-14 |
| Quelle 6: Atlassian Document Format | Aufbau von ADF | https://developer.atlassian.com/cloud/jira/platform/apis/document/structure/ | 2026-12-14 |
| Quelle 7: OAuth 2.0 (3LO) | Anmeldung im Namen von Benutzern, Bereiche | https://developer.atlassian.com/cloud/jira/platform/oauth-2-3lo-apps/ | 2026-12-14 |
| Quelle 8: RFC-61 neue Suche (Community) | Suche mit `nextPageToken` | https://community.developer.atlassian.com/t/rfc-61-evolving-search-capabilities-addressing-scalability-with-a-new-enhanced-search-api/83027 | 2026-12-14 (nur über Suchergebnis belegt) |
| Quelle 10: Jira Data Center REST | REST-Referenz Data Center | https://developer.atlassian.com/server/jira/platform/rest-apis/ | 2026-12-14 (unvollständig ausgewertet) |
| Quelle 11: Confluence Data Center REST | REST-Referenz Data Center | https://developer.atlassian.com/server/confluence/rest/ | 2026-12-14 (unvollständig ausgewertet) |
| Quelle 14: API-Tokens verwalten | Ablauf, Bereiche, Dienstkonten | https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/ | 2026-12-14 |
| Quelle 15: Jira Webhooks | Registrierung, Signatur, Wiederholung | https://developer.atlassian.com/cloud/jira/platform/webhooks/ | 2026-12-14 |
| Quelle 16: Jira Software (Agile) Cloud REST | Boards, Sprints | https://developer.atlassian.com/cloud/jira/software/rest/intro/ | nicht geprüft |

## 3. Zugangsprüfung

Zu Beginn im Projekt abzufragen (keine Werte im Skill oder Repo):

1. Cloud oder Data Center; Adresse der Instanz.
2. Art der Anmeldung (Cloud):
   * **API-Token mit Basisauthentifizierung** (`Authorization: Basic base64(E-Mail:Token)`): nach Atlassian nur für einfache Skripte und manuelle Aufrufe; Passwörter sind veraltet (Quelle 5). Token laufen ab (Dauer einstellbar, Quelle 14); **Token mit Bereichen (scoped)** werden empfohlen, ihre Aufrufe gehen über `https://api.atlassian.com/ex/jira/{cloudId}` bzw. `…/ex/confluence/{cloudId}` (Quelle 14). Dienstkonten erhalten Token über die Atlassian-Administration.
   * **OAuth 2.0 (3LO)** für Integrationen im Namen von Benutzern: Autorisierung bei `auth.atlassian.com`, Aufrufe über `https://api.atlassian.com/ex/jira/{cloudId}/…`, Bereich `offline_access` für Aktualisierungs-Token (rotierend, laufen bei Inaktivität ab), Bereiche je Operation in der Referenz (Quelle 7). Apps, die Benutzer ihre API-Token abgeben lassen, entsprechen nicht den Sicherheitsanforderungen von Atlassian (Quelle 5).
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
* Für Schreibzugriffe auf denselben Vorgang gelten eigene Limits (Quelle 4): Schreibvorgänge je Vorgang bündeln und drosseln.
* **Felder gezielt anfordern** (`fields=`), Abfragen begrenzen.
* **ADF:** In v3 sind Kommentare und mehrzeilige Felder JSON mit `version`, `type: "doc"`, `content` (Quelle 6). Bibliothek oder eigener Baustein für Umwandlung von und nach Text.
* **Webhooks** (Quelle 15): Registrierung in der Verwaltung oder dynamisch per REST (läuft nach 30 Tagen ab, mit PUT verlängern; Anzahl je App-Art begrenzt, Quelle 15); Signatur im Header `X-Hub-Signature` (HMAC, SHA-256; Vergleich zeitkonstant, Rohdaten verwenden); Wiederholungen bis fünfmal bei 408, 409, 425, 429, 5xx; Duplikate über `X-Atlassian-Webhook-Identifier` erkennen; schnell antworten, Verarbeitung asynchron; HTTPS mit öffentlich vertrauenswürdigem Zertifikat. Bei OAuth-2.0-Webhooks stattdessen Bearer-Token im Header `Authorization`.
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
* **API-Änderungen:** Änderungsprotokoll der API beobachten (Quellen 3, 18); Versionswechsel rückwärtsverträglich (neue und alte Antwortform lesen, bis die alte abgeschaltet ist); Frist nicht annehmen, im Änderungsprotokoll belegen.
* **Rollback:** Code-Stand zurücksetzen (Client und Konfiguration gemeinsam). Änderungen an Daten und Konfiguration der Instanz sind meist nicht rückgängig zu machen; daher vor Massenänderungen Export bzw. Sicherung und Testlauf mit kleiner Menge im Testprojekt. Was die Instanz an Wiederherstellung bietet (z.B. Papierkorb, Sicherung): **nicht verifiziert**; Quelle zu klären, bevor sich ein Projekt darauf verlässt.
* Verlängerung dynamischer Webhooks (30 Tage) als Betriebsaufgabe: Ausfall = keine Ereignisse.

## 8. Fallstricke, Beispiel, Prüffragen

**Fallstricke:** Paginierung ohne `total`; Token der Suche läuft ab; Ratenbegrenzung für Apps; ADF statt Klartext; Zeitzonen; Felder fehlen je Projekt; Hinweise zu „work item“ statt „issue“ in neuer Oberflächensprache; Token laufen ab; Webhook-Registrierung läuft ab.

**Beispiel (erfunden):** Modul „Störungsliste“ liest Vorgänge des Projekts mit Schlüssel `DEMO`. Die Konfiguration nennt JQL `project = DEMO AND statusCategory != Done`, die Felder `summary`, `status` und das logische Feld „Priorität Kunde“ mit Zuordnung zu einer Feldkennung. Der Client holt Seiten bis das Token leer ist.

**Prüffragen für den `technology-expert`:**

1. Cloud oder Data Center? Wann endet die Unterstützung (Quelle 12)?
2. Skript (API-Token) oder Integration (OAuth 2.0)?
3. Dienstkonto oder Benutzerkontext, und wie ist die Matrix abgebildet?
4. Wird die Ratenbegrenzung eingehalten (Last je Stunde, Limits aus Quelle 4)?
5. Welche Felder und Workflows ändern sich voraussichtlich?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-07 |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
