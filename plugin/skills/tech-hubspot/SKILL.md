---
name: tech-hubspot
description: "Fachwissen zu HubSpot als Datenquelle oder Zielsystem: CRM, Kontakte, Unternehmen, Deals, Tickets, Eigenschaften, Pipelines, HubSpot-API, Webhooks, Testkonten. Nicht für die aufrufende Sprache, nicht für Atlassian-Systeme."
status: draft
version: 0.2.0
date: 2026-12-15
---
<!-- spec: SKL-12 -->

# HubSpot

HubSpot ist eine CRM-Plattform (Kunden- und Vertriebsdaten, Marketing, Service) mit offener API und Entwicklerplattform. Dieser Skill behandelt HubSpot als Datenquelle oder Zielsystem einer Anwendung und als Plattform für Erweiterungen. Sprache und Laufzeit des aufrufenden Codes: `tech-nodejs`, `tech-typescript`, `tech-python`; Vorgänge und Automatisierung in Atlassian: `tech-atlassian-rest-api`, `tech-atlassian-automation`; eigene Oberflächen: `tech-react`. Umfang (Annahme): CRM-Objekte, API und Entwicklerplattform; Marketing- und Service-Werkzeuge nur, soweit sie für Anwendungen relevant sind. HubSpot ändert Versionen, Limits und Pläne häufig; solche Angaben stehen nicht im Skill, sondern sind über Abschnitt 2 abzurufen.

## Inhalt

1. [Einsatzgebiet](#1-einsatzgebiet)
2. [Dokumentation](#2-dokumentation)
3. [Zugangsprüfung](#3-zugangsprüfung)
4. [Prototyp, Entwicklung, Test](#4-prototyp-entwicklung-test)
5. [Bausteine](#5-bausteine)
6. [Rechtemodell](#6-rechtemodell)
7. [Schemaänderungen und Rollback](#7-schemaänderungen-und-rollback)
8. [Fallstricke, Beispiele, Prüffragen](#8-fallstricke-beispiele-prüffragen)
9. [Änderungsprotokoll](#9-änderungsprotokoll)

## 1. Einsatzgebiet

* **Einsatz:** Kunden- und Vertriebsdaten (Kontakte, Unternehmen, Deals, Tickets, eigene Objekte), Marketing- und Service-Funktionen; Anbindung per API (Lesen, Schreiben, Suchen, Stapelaufrufe, Importe und Exporte, Webhooks); Erweiterungen innerhalb der HubSpot-Oberfläche (z.B. CRM-Karten) über die Entwicklerplattform (Quelle 1).
* **Grenzen:**
  * Ratenbegrenzung und Obergrenzen je Konto und App (Abschnitt 4; Zahlen über Quelle 3) sowie eigene Grenzen für Zuordnungen (Assoziationen), CRM-Suche und GraphQL (in deren Anleitungen).
  * Funktionsumfang hängt von Produktbereich und Stufe ab; manche Funktionen (z.B. hoch sensible Eigenschaften, Sandboxes) setzen die höchste Stufe voraus (Quellen 5, 7).
  * Datumsbasierte API-Versionen (Quelle 2): neue Versionen erscheinen regelmäßig, ältere laufen bis zum Ende der Unterstützung weiter; für neue Integrationen die jeweils neueste Version nutzen. Ende der Unterstützung je Version im Entwickler-Changelog (Quelle 13).
  * Datenschutz: HubSpot enthält typischerweise personenbezogene Daten. Schutzbedarf und Datenschutzanforderungen legt das Projekt fest (Projektdokumentation); der Skill regelt sie nicht, verlangt aber synthetische Daten in Prototyp und Test.
* **Lizenzmodell und Kostentreiber:**
  * Abonnement je Produktbereich (CRM, Marketing, Vertrieb, Service) mit Stufen (kostenlos, Starter, Professional, Enterprise) und Plätzen. Kostentreiber: Produktbereich, Stufe, Zahl der Plätze, Kontaktumfang; höhere Stufen erweitern Funktionen und API-Kontingente. Preise und Stufenumfang über Quelle 4.
  * Entwicklerkonten für Tests sind kostenlos; ihre Bedingungen (Anzahl, Laufzeit, Verfall) über Quelle 5.
  * API-Nutzung: ein Tageskontingent je Konto, zusätzliche Kontingente sind kostenpflichtig (Quelle 3).
  * Eignung nach Projektklasse: H (Betriebskosten nahe null) nur mit dem kostenlosen CRM bzw. vorhandenem Konto und ohne kostenpflichtige Stufe; für E und T je nach Bedarf. Vorhandene Lizenzen einer Organisation stehen im Regelwerk-Profil, nicht hier.

## 2. Dokumentation

Quellenverzeichnis. Preise, Limitzahlen, Versionsstände und Sicherheitshinweise stehen nicht im Skill; sie werden bei Bedarf über die Pflichtzeilen abgerufen. Bezug der Bauweise: HubSpot-API mit datumsbasierten Versionen (Basis-URL `https://api.hubapi.com/`) und Entwicklerplattform; die konkrete Version wird im Projekt festgeschrieben.

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| Quelle 4: Preise und Lizenzbedingungen: Preise und Pläne | Stufen, Preise, Plätze | https://www.hubspot.com/pricing | 2026-12-14 |
| Quelle 13: Versionen und Unterstützung: Entwickler-Changelog | aktuelle API-Versionen, Änderungen, Abkündigungen | https://developers.hubspot.com/changelog | 2026-12-15 |
| Quelle 2: Versionen und Unterstützung: API-Referenz (Übersicht) | datumsbasierte Versionen, Basis-URL | https://developers.hubspot.com/docs/api-reference/overview | 2026-12-14 |
| Quelle 14: Sicherheitshinweise: HubSpot Security | Sicherheitsprogramm, Meldungen | https://legal.hubspot.com/security | 2026-12-15 |
| Quelle 1: HubSpot Developer Documentation (Einstieg) | Überblick, Unterseiten | https://developers.hubspot.com/docs | 2026-12-14 |
| Quelle 3: API-Nutzungsrichtlinien und Limits | Ratenlimits, Kontingente, Obergrenzen | https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines.md | 2026-12-14 |
| Quelle 5: Kontotypen (Standard, Developer Test, Sandbox) | Testkonten, Sandboxes, Bedingungen | https://developers.hubspot.com/docs/getting-started/account-types.md | 2026-12-14 |
| Quelle 6: Konfigurierbare Testkonten | Testkonten per CLI, Importe | https://developers.hubspot.com/docs/developer-tooling/local-development/configurable-test-accounts.md | 2026-12-14 |
| Quelle 7: Eigenschaften: Sensible Daten | sensible Eigenschaften, Bereiche | https://developers.hubspot.com/docs/api-reference/latest/crm/properties/sensitive-data.md | 2026-12-14 |
| Quelle 8: Webhooks (Anleitung) | Zustellung, Signatur, Wiederholung | https://developers.hubspot.com/docs/api-reference/latest/webhooks/guide.md | 2026-12-14 |
| Quelle 9: Objekt-APIs verwenden | Paginierung, Stapel, Löschen, Bereiche | https://developers.hubspot.com/docs/api-reference/latest/crm/using-object-apis.md | 2026-12-14 |
| Quelle 10: Eigenschaften (Anleitung) | interne Namen, Beschriftungen | https://developers.hubspot.com/docs/api-reference/latest/crm/properties/guide.md | 2026-12-14 |
| Quelle 11: Entwicklerplattform (Apps, Projekte, Versionen) | Apps, Projekte, Zugangsarten | https://developers.hubspot.com/docs/apps/developer-platform/overview.md | 2026-12-14 |
| Quelle 12: Werkzeuge für Entwickler | CLI, Konfigurationsprofile | https://developers.hubspot.com/docs/developer-tooling/overview.md | 2026-12-14 |
| Seitenverzeichnis der Dokumentation | Unterseiten finden | https://developers.hubspot.com/docs/llms.txt | 2026-12-14 |
| Pipelines (Anleitung) | Pipelines und Phasen | https://developers.hubspot.com/docs/api-reference/latest/crm/pipelines/guide.md | 2026-12-14 (nur im Verzeichnis gesehen, Seite nicht gelesen) |

Dauerhafte Hinweise: Neue Legacy-Apps können nicht mehr angelegt werden; HubSpot empfiehlt die Entwicklerplattform (Quelle 11). Testkonten per CLI setzen eine aktuelle Plattformversion und CLI voraus (Quelle 6).

## 3. Zugangsprüfung

**Die Prüfung der Werkzeuge für HubSpot steht noch aus (KI-Umsetzung 9 Nr. 5). Kein Werkzeug (CLI, Entwickler-MCP-Server, Agent-CLI in Beta; die Dokumentation nennt sie, Quellen 1 und 12) gilt als geprüft; vor der Nutzung ist jedes Werkzeug zu prüfen und freizugeben.**

Zu Beginn abzufragen (nie Werte im Skill, Repo oder Bericht):

* Konto und Stufe und Plätze; sind Sandboxes verfügbar (stufenabhängig, Quelle 5)?
* Darf der Fachexperte Zugänge anlegen? Wer ist Super-Admin des Kontos?
* Art der Authentifizierung laut Dokumentation: Entwicklerplattform-App (Entwicklerprojekt, per CLI), OAuth-Zugang, Zugang einer bestehenden Legacy-Privat-App (Zugriffstoken) oder, für einige APIs, ein Dienstschlüssel (Quelle 11; Details zu Zugangsarten sind **hier nicht belegt** und in der aktuellen Dokumentation zu klären). Der Skill legt die Art nicht fest.
* **Test- bzw. Entwicklerkonto getrennt vom Produktivkonto**: Beschaffung: in der HubSpot-Oberfläche unter „Development > Testing > Test Accounts“ → „Create developer test account“, oder per CLI `hs test-account create` (Quelle 6). Kostenfrei, kann CSV-Daten importieren (`hs test-account import-data`), verfällt ohne API-Aufrufe nach einer Frist (Anzahl und Frist: Quelle 5, Quelle 6).
* Benötigte Berechtigungsbereiche (Scopes): so eng wie möglich, je Objekt und Richtung (z.B. lesend statt schreibend, Quelle 9: `crm.objects.deals.read` für Deals); Fehlen eines Bereichs liefert 403 `MISSING_SCOPES` (Quelle 9).
* Eigentümer des Zugangs (privat oder Organisation): im Projekt festzuhalten (`project-profile.md`).

Bei fehlendem Zugang: Entwicklung gegen synthetische Antworten (aufgezeichnete oder von Hand erfundene Beispielantworten im Format der API-Version); Meldung im Rückbericht. Zugangsdaten (Tokens, Client-Geheimnisse, Webhook-Geheimnis) niemals im Skill, Repo, Bericht oder Client-Code.

## 4. Prototyp, Entwicklung, Test

**Prototyp und Entwicklung:** Testkonto bzw. Sandbox mit synthetischen, erfundenen Daten (CSV-Import ins Testkonto); **nie echte Kundendaten in Prototyp oder Test**. Nur Produktivkonto-Zugänge, wenn der Projektleiter es ausdrücklich beschlossen hat.

* **Paginierung:** `limit` (Obergrenze beachten) und `after` aus `paging.next.after` (Quelle 9).
* **Stapelaufrufe:** Eingaben je Aufruf begrenzt (Quelle 9); Stapel statt Einzelaufrufe; `idProperty` für Zugriff über eigene eindeutige Kennung und für Upserts (Quelle 9).
* **Eigenschaften auswählen:** `properties` (nur benötigte); Eigenschaften ohne Wert fehlen in der Antwort (Quelle 9) – tolerant auswerten.
* **Ratenbegrenzung (Quelle 3):** HubSpot begrenzt Aufrufe in einem kurzen Fenster je App und mit einem Tageskontingent je Konto (geteilt von allen privaten Apps); die Zahlen hängen von Stufe, App-Art und zugekauften Kontingenten ab und ändern sich: aktuell über Quelle 3 abrufen. Bei Überschreitung antwortet HubSpot mit 429 (`policyName` und `message` zeigen die Grenze). Gegenmaßnahmen: drosseln, zwischenspeichern, Stapel, Webhooks statt Abfragen; Fehlerantworten gering halten. CRM-Suche, Assoziationen und GraphQL haben eigene Limits (Anleitungen); Suchantworten enthalten keine Rate-Limit-Kopfzeilen.
* **Wiederholung:** Wiederholung bei 429 und 5xx mit wachsender Wartezeit und Obergrenze; nur idempotente Aufrufe automatisch wiederholen.
* **Webhooks (Quelle 8):** Zustellung per HTTPS-POST an einen öffentlich erreichbaren Endpunkt; **Signatur prüfen** (Kopfzeile `X-HubSpot-Signature`, SHA-256 über Geheimnis und unverarbeiteten Rumpf; die Dokumentation beschreibt die Eingabewerte an zwei Stellen leicht verschieden, daher gegen die aktuelle Seite prüfen); bei Fehlerantwort, Verbindungsfehler oder ausbleibender Antwort wiederholt HubSpot mehrfach über einen längeren Zeitraum (Quelle 8); Reihenfolge nicht garantiert (`occurredAt` nutzen); Duplikate möglich, `eventId` nicht als eindeutig voraussetzen; mehrere Ereignisse je Aufruf, Begrenzung gleichzeitiger Anfragen je Konto. Webhook-Aufrufe zählen nicht gegen die API-Limits. Verarbeitung idempotent, Antwort schnell, Arbeit asynchron.
* **Entwicklerprojekte:** Dateibasiertes Verfahren, Projekt wird mit `hs project create` angelegt; Konfiguration in `app-hsmeta.json`; Konfigurationsprofile für Umgebungen (Quelle 11, 12).

**Test:**

* Vertragstests gegen aufgezeichnete synthetische Antworten (Form der API-Version festhalten; bei Versionswechsel neu aufzeichnen).
* Integrationstests gegen das Testkonto (Anlegen, Lesen, Aktualisieren, Archivieren, Webhook-Ereignisse, Fehlerfälle: fehlender Bereich 403, Ratenbegrenzung 429).
* Oberflächentests nur bei eigenen Oberflächen bzw. Erweiterungen (siehe `tech-react`).
* Tests mit Importen und Massenänderungen nur im Testkonto.

## 5. Bausteine

**Umsetzung:**

* **Ein wiederverwendbarer Client** für alle HubSpot-Aufrufe (Authentifizierung, API-Version, Paginierung, Wiederholung, Drosselung, Fehlerabbildung, Protokollierung ohne Personendaten). Module rufen nur den Client auf.
* **Zuordnung** von Objekten, Eigenschaften (interne Namen), Pipelines und Phasen als **Konfiguration je Modul** (Datei oder Konfigurationsobjekt), nicht im Code.
* HubSpot-Entwicklerprojekte (Abschnitt 4) als Baustein für Erweiterungen und App-Konfiguration, soweit zutreffend.
* Die API-Version steht an einer Stelle der Konfiguration.

**Erkennungsmerkmale für den `drift-checker`:**

* Zeichenketten `api.hubapi.com` oder `hubapi.com`, `/crm/objects/`, `/crm/v3/`, `/crm/v4/` oder Importe des HubSpot-Pakets (z.B. aus `@hubspot/…`; genauen Paketnamen der Abhängigkeitsliste entnehmen) außerhalb des Client-Verzeichnisses.
* Hartkodierte interne Eigenschaftsnamen (Zeichenketten wie `hs_…`, `hubspot_owner_id`, `dealstage`, `pipeline`, eigene Namen) und Pipeline- oder Phasenkennungen (Zahlen- oder Zeichenfolgen) in Modulcode statt in der Zuordnungs-Konfiguration.
* Eigenschaften oder Objekte in Aufrufen oder Konfiguration, die im Datenmodell (Dokumentation des Projekts) nicht stehen.
* Abweichende API-Versionen im Pfad (z.B. zwei verschiedene Datumsversionen nebeneinander) oder Versionsangabe im Modulcode.
* Eigene Wiederholungs- oder Drosselschleifen für HubSpot-Aufrufe außerhalb des Clients.

## 6. Rechtemodell

**Umsetzung:**

* HubSpot-Zugänge (Tokens der Apps) sind Zugänge der Anwendung, nicht der einzelnen Benutzer: **sie wenden die Benutzerrechte der Anwendung nicht an.** Die Anwendung führt die Rechte-Matrix in ihrer Zugriffsschicht serverseitig, je Objekt, aus und ruft HubSpot nur von dort auf. Benutzer erhalten nur, was die Zugriffsschicht freigibt.
* Was HubSpot selbst bietet und was davon durchsetzbar ist (aus den abgerufenen Seiten): Berechtigungsbereiche (Scopes) je Objekt und Richtung begrenzen, was ein Zugang tun darf (Quelle 9; fehlt einer, antwortet HubSpot mit 403); für sensible Eigenschaften gibt es eigene Bereiche, nur in Enterprise-Konten (Quelle 7). Benutzer- und Teamrechte innerhalb von HubSpot gelten für die HubSpot-Oberfläche; **wie weit sie bei API-Zugängen greifen, ist hier nicht belegt** und ist vor einem Entwurf, der sich darauf stützt, in der Dokumentation zu klären.
* Der Zugang erhält nur Bereiche, die die Rechte-Matrix braucht (eine App je Zweck, lesend wenn lesend genügt).
* Webhook-Endpunkt: Signatur prüfen (Abschnitt 4), nur den eigenen Zweck bedienen.

**Erkennungsmerkmale für den `drift-checker`:**

* HubSpot-Token, Client-Geheimnis oder Schlüssel (Zeichenketten `pat-`, `Bearer ` mit Literal, Variablen wie `HUBSPOT_*`, `HUBSPOT_ACCESS_TOKEN`, `client_secret`) außerhalb des Verzeichnisses der Zugriffsschicht oder des Clients, im Client-Code, in versionierten Dateien oder Konfiguration des Bündels.
* Aufrufe des HubSpot-Clients aus Oberflächen-, Routen- oder Modulcode ohne vorherigen Aufruf der Zugriffsschicht (Berechtigungsprüfung).
* Zugang mit weiteren Bereichen als die Matrix verlangt (Liste der Scopes in `app-hsmeta.json`, Konfiguration oder Dokumentation des Zugangs mit `write` oder `*.sensitive.*`/`highly_sensitive`, ohne dass die Matrix es verlangt).
* Webhook-Endpunkte (Routen mit HubSpot-Ereignissen) ohne Vergleich der Kopfzeile `X-HubSpot-Signature` bzw. der aktuellen Signaturkopfzeilen.
* Antworten mit HubSpot-Daten an Benutzer ohne Prüfung je Objekt: Rückgabe von HubSpot-Rohdaten statt gefilterter Felder.

## 7. Schemaänderungen und Rollback

* **Eigenschaften, Objekte, Pipelines:** Erst erweitern (neue Eigenschaft, tolerante Auswertung), später aufräumen. Eigenschaften haben einen internen Namen (`name`, z.B. `favorite_food`) und eine Beschriftung (`label`); der interne Name wird im Code genutzt (Quelle 10). Ob Namen oder Typen sich nachträglich ändern lassen, **sagt die gelesene Seite nicht**; deshalb Umbenennen und Löschen vermeiden und Archivieren bevorzugen. Sensibilität einer Eigenschaft ist nach Anlage nicht änderbar (Quelle 7).
* **Wirkung auf Abhängige:** Berichte, Listen, Workflows und Integrationen verweisen auf Eigenschaften und Pipeline-Phasen; vor einer Änderung die abhängigen Stellen suchen (nicht belegt, wie HubSpot das anzeigt; Dokumentation prüfen).
* **Rollback und Wiederherstellung:**
  * Gelöschte Datensätze liegen im Papierkorb; Wiederherstellung in HubSpot nur innerhalb einer Frist (Quelle 9); die Seite beschreibt keinen Wiederherstellungs-Endpunkt (Quelle 9).
  * Archivierte Eigenschaften werden laut Quelle 7 nach einer Frist endgültig gelöscht (Angabe steht im Zusammenhang mit sensiblen Daten; Gültigkeit für alle Eigenschaften **nicht bestätigt**).
  * Massenänderungen und Importe nur nach Testlauf im Testkonto und nach vorheriger Sicherung (Export, Quelle: Export-API und Anleitung); keine Massenänderung ohne Sicherung des Ausgangszustands.
  * API-Versionswechsel: schrittweise, rückwärtsverträglich: erst Verträge der neuen Version im Testkonto prüfen, dann umschalten; alte Version bleibt bis zu ihrem Ende der Unterstützung nutzbar, Rückschalten durch Konfiguration (Abschnitt 5).

## 8. Fallstricke, Beispiele, Prüffragen

### Fallstricke

* Interne Namen und Kennungen statt Beschriftungen im Code; Phasenkennungen unterscheiden sich je Konto (Testkonto ≠ Produktivkonto): Zuordnung per Konfiguration.
* Mengenbegrenzungen (Tageskontingent, Webhook-Abonnements, Stapelgrößen) werden in Tests nicht sichtbar und im Betrieb zum Problem.
* Webhook-Wiederholungen und -Duplikate; fehlende Reihenfolge; Signatur nicht geprüft.
* Sensible Eigenschaften erscheinen in Webhook-Nutzdaten als „redacted“; Wert muss per Abruf geholt werden (Quelle 7).
* Zugänge umgehen Benutzerrechte; Rechte-Matrix in der Anwendung, nicht in HubSpot suchen.
* Testkonto läuft ohne API-Aufrufe nach einer Frist ab (Quelle 5).
* Echte Daten in Tests: Datenschutzrisiko.

### Beispiele

Neutral und erfunden (Zuordnung als Konfiguration, kein Code):

```yaml
modul: lieferantenkontakte
objekt: contacts
eigenschaften:            # logischer Name im Modul -> interner Name in HubSpot (erfunden)
  telefon_privat: beispiel_telefon
  kategorie: beispiel_kategorie
pipeline: beispiel-pipeline   # Kennung je Konto, aus Konfiguration der Umgebung
api_version: "<Datumsversion aus Quelle 13>"
```

### Prüffragen für den technology-expert

* Welches Konto, welche Stufe, und ist ein getrenntes Test-/Entwicklerkonto vorhanden?
* Welche Art von Zugang ist vorgesehen, mit welchen Bereichen, und wie wird er rotiert?
* Reichen die Ratenlimits der Stufe (Quelle 3) für das erwartete Volumen, auch bei einem Import?
* Wo wird die Rechte-Matrix durchgesetzt, und welche HubSpot-Daten verlassen die Zugriffsschicht?
* Welche API-Version, und wann endet ihre Unterstützung (Quelle 13)?
* Werden personenbezogene Daten verarbeitet, und wie ist der Schutzbedarf im Projekt festgelegt?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
