---
name: tech-teams-apps
description: "Fachwissen zu Apps für Microsoft Teams: Tab, Bot, Nachrichtenerweiterung, Besprechungs-App, App-Manifest, Teams-Single-Sign-On, Veröffentlichung. Nicht für Power Apps (tech-power-apps) oder Hosting- und Oberflächencode."
status: draft
version: 0.2.0
date: 2026-12-15
---
<!-- spec: SKL-06 -->

# Microsoft Teams Apps

Teams ist bei einer Teams-App die Hülle und die Auslieferung: Das App-Paket enthält nur Manifest und Symbole, Logik und Daten liegen beim eigenen Hosting und werden von Teams über HTTPS geladen (Quelle 5). Dieser Skill beschreibt die Teams-spezifischen Teile (Manifest, Anmeldung, Freigabe, Veröffentlichung, Oberflächenvorgaben). Backend und Oberfläche folgen der gewählten Technologie.

Abgrenzung:

* Hosting und Backend: `tech-nodejs`, `tech-python`; Oberfläche: `tech-react`, `tech-typescript`. Auslieferung in Containern: `tech-docker`.
* Power Apps: `tech-power-apps`. Power Apps in Teams nur als Verweis dorthin; Plattformthemen der Power Platform stehen dort.
* Agenten, die nur Microsoft 365 Copilot betreffen (deklarative Agenten), sind nicht Gegenstand; der Skill nennt nur, wo das Manifest sie mit aufnimmt.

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

**App-Arten** (Quellen 2, 6, 7):

| Art | Wesen | Typischer Einsatz |
|---|---|---|
| Persönliche App / persönlicher Tab | Webseite im Teams-Rahmen, nur für den Benutzer | Werkzeug, Übersicht, Formular |
| Kanal-, Gruppen-, Besprechungs-Tab | Teams-fähige Webseite (iframe) für Team, Chat oder Besprechung, vor/während/nach der Besprechung | gemeinsame Tafel, Dashboard, Liste |
| Bot | Gespräch in persönlichem Chat, Gruppenchat oder Kanal; Befehls-, Benachrichtigungs-, Workflow-Bot, KI-Agent | Benachrichtigungen, Befehle, Rückfragen |
| Nachrichtenerweiterung | eigene Dialogaktionen und Suche im Nachrichtenfeld | Daten aus der Anwendung in eine Nachricht einfügen |
| Besprechungs-App | Tab oder Bot im Besprechungskontext | Besprechungsaufgaben |

**Wann Teams als Auslieferung sinnvoll ist:** Nutzer arbeiten ohnehin in Teams; Anmeldung über das Microsoft-Konto ohne zweite Anmeldung (Quelle 3); Benachrichtigungen im Aktivitäts-Feed oder per Bot; kleine, klar umrissene Aufgaben. Microsoft rät, einen Tab nicht als Einbettung einer ganzen Anwendung mit mehrstufiger Navigation zu nutzen (Quelle 8).

**Grenzen:**

* Abhängig von Richtlinien des Mandanten: Hochladen eigener Apps und Installation steuern Administratoren (Quellen 4, 10).
* Freigabe durch Administratoren für Veröffentlichung in der Organisation; Microsoft-Prüfung für den Teams Store (Quelle 4).
* Plattform und Werkzeuge ändern sich und werden umbenannt (Quellen 13 bis 15; aktuellen Namen vor Verwendung prüfen).
* Oberflächenvorgaben: Tabs laufen im iframe; Teams-Thema (hell, dunkel, Kontrast) ist zu beachten (Quelle 8).
* In einzelnen Regierungs- und regionalen Clouds ist das Hochladen eigener Apps eingeschränkt (Quelle 9, aktuell prüfen).

**Lizenzmodell und Kostentreiber** (Beträge und Pläne stehen nicht im Skill; aktuell über die Quellen „Preise und Lizenzbedingungen“ in Abschnitt 2 abrufen):

* Art: Die Nutzer brauchen einen Mandanten mit Teams-fähigem Microsoft-365-Plan (Quelle 10), die Teams-App selbst ist kein eigenes Abonnement. Für das Hosten der App fallen eigene Kosten an (z.B. Azure oder anderer Hoster, Verbrauch oder Abonnement je Hoster).
* Kostentreiber: Hosting und Azure-Dienste des Backends, Microsoft-365-Plan der Nutzer, Aufwand für Freigabe und Richtlinien im Mandanten.
* Entwicklung: Das Microsoft 365 Developer Program bietet einen Entwicklermandanten für qualifizierende Teilnehmer (Quelle 11); die Teilnahmebedingungen sind dort zu prüfen. Das Teams-Developer-CLI nutzt npm und braucht ein Microsoft-365-Arbeits- oder Schulkonto; für Azure-Vorgänge die Azure CLI (Quelle 13).

**Eignung nach Projektklasse:** H (Betriebskosten nahe null): geeignet nur, wenn der Mandant samt Lizenzen ohnehin vorhanden ist und das Backend auf kostenlosem Hosting läuft; Hosting-Kosten sind einzeln zu belegen, Eignung offen. T und E: geeignet, wenn Mandanten-Richtlinien und Freigaben geklärt sind.

## 2. Dokumentation

Quellenverzeichnis (zitiert als „Quelle n“). Tagesaktuelle Angaben (Preise, Versionen, Schema-Stand, Sicherheitshinweise, Werkzeugnamen) stehen nicht im Skill, sondern kommen aus den Pflichtzeilen 19 bis 21 und den Quellen 13 bis 16.

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| 1 Teams-Plattform, Einstieg | Einstieg, Namen | https://learn.microsoft.com/en-us/microsoftteams/platform/ | 2026-12-14 |
| 2 Teams-Plattform, Überblick | App-Arten | https://learn.microsoft.com/en-us/microsoftteams/platform/overview | 2026-12-14 |
| 3 Single Sign-On im Tab | Anmeldung, Token, Grenzen | https://learn.microsoft.com/en-us/microsoftteams/platform/tabs/how-to/authentication/tab-sso-overview | 2026-12-14 |
| 4 Veröffentlichung (Überblick) | Freigabe, Store, Organisation | https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/deploy-and-publish/apps-publish-overview | 2026-12-14 |
| 5 App-Paket | Inhalt des Pakets | https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/build-and-test/apps-package | 2026-12-14 |
| 6 Bots (Überblick) | Bot-Arten | https://learn.microsoft.com/en-us/microsoftteams/platform/bots/what-are-bots | 2026-12-14 |
| 7 Nachrichtenerweiterungen | Dialogaktionen, Suche | https://learn.microsoft.com/en-us/microsoftteams/platform/messaging-extensions/what-are-messaging-extensions | 2026-12-14 |
| 8 Tabs, Entwurf | Oberflächenvorgaben, Theme | https://learn.microsoft.com/en-us/microsoftteams/platform/tabs/design/tabs | 2026-12-14 |
| 9 Eigene App hochladen | Sideloading, Updates | https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/deploy-and-publish/apps-upload | 2026-12-14 |
| 10 Mandant vorbereiten (eigene Apps zulassen) | Richtlinien, Pläne | https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/build-and-test/prepare-your-o365-tenant | 2026-12-14 |
| 11 Microsoft 365 Developer Program | Entwicklermandant | https://developer.microsoft.com/en-us/microsoft-365/dev-program | 2026-12-14 |
| 12 Resource-specific Consent | Berechtigungen je Kontext | https://learn.microsoft.com/en-us/microsoftteams/platform/graph-api/rsc/resource-specific-consent | 2026-12-14 |
| 13 Teams Developer CLI | Befehle, Voraussetzungen | https://learn.microsoft.com/en-us/microsoftteams/platform/teams-developer-cli-overview | 2026-12-14 |
| 14 Teams SDK, Überblick | SDK, Sprachen, frühere Namen | https://learn.microsoft.com/en-us/microsoftteams/platform/teams-sdk-overview | 2026-12-14 |
| 15 Microsoft 365 Agents Toolkit (Hinweis auf Veralten) | Status des früheren Teams Toolkit | https://learn.microsoft.com/en-us/previous-versions/microsoftteams/platform/toolkit/overview-agents-toolkit | 2026-12-14 |
| 16 Manifest-Schema (Versionsverlauf) | Schema-Versionen, Pflichtfelder | https://learn.microsoft.com/en-us/microsoftteams/platform/resources/schema/manifest-schema | 2026-12-15 |
| 17 Entwicklerportal | Validierung, Registrierung | https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/build-and-test/teams-developer-portal | 2026-12-14 (nicht ausgewertet) |
| 18 Designrichtlinien | Gestaltung | https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/design/design-teams-app-overview | 2026-12-14 (nicht ausgewertet) |
| 19 Preise und Lizenzbedingungen | Preise, Pläne | https://www.microsoft.com/en-us/microsoft-teams/compare-microsoft-teams-options | 2026-12-15 (403, nicht geprüft) |
| 20 Versionen und Unterstützung (Neuerungen der Plattform) | Neuerungen, Veralten | https://learn.microsoft.com/en-us/microsoftteams/platform/whats-new | 2026-12-15 |
| 21 Sicherheitshinweise (Security Update Guide) | offene Sicherheitshinweise | https://msrc.microsoft.com/update-guide | 2026-12-15 |

## 3. Zugangsprüfung

Zu Beginn im Projekt abzufragen (nie die Werte selbst; nichts davon im Skill oder Repo):

1. Microsoft-365-Mandant: ein Entwicklermandant (z.B. aus dem Developer Program) oder der Mandant der Organisation; ist „Eigene Apps hochladen“ (Sideloading) zugelassen (Teams Admin Center: Teams-Apps, Setup-Richtlinien, „Upload custom apps“; Wirkung bis 24 Stunden verzögert, Quelle 10)?
2. Rechte zum Hochladen und Veröffentlichen von Apps, Administratorfreigabe für die Organisation (Quelle 4).
3. App-Registrierung in Microsoft Entra ID für die Anmeldung; für einen Bot die Bot-Registrierung (Azure oder über das Teams-Werkzeug, Quelle 13).
4. Hosting-Umgebung für das Backend mit HTTPS (Quelle 9) und Zugang von Teams zum lokalen Backend (Tunnel).
5. Testkonten für Rollen der Matrix.
6. Werkzeuge: Node.js und npm, Teams Developer CLI, Azure CLI, Teams-Client (Web/Desktop).

Wem Mandant, Registrierung und Hosting gehören (privat oder Organisation), ist im Projekt festzuhalten (`project-profile.md`).

**Bei fehlendem Zugang:** nur Entwurf (Manifest-Entwurf, Beschreibung der Rollen, Anmelde-Ablauf), lokale Entwicklung des Backends und Test der eingebetteten Seite im Browser; Meldung im Rückbericht. Kein Test mit echten Konten der Organisation.

**Prüfung der Werkzeuge für Teams und Power Platform: steht noch aus** (KI-Umsetzung 9 Nr. 5). Der Fachexperte kennzeichnet das in seinem Rückbericht.

## 4. Prototyp, Entwicklung, Test

**Werkzeuge:** Microsoft nennt für neue Teams-Entwicklung das Teams SDK und die Teams Developer CLI; das frühere Teams Toolkit (heute Microsoft 365 Agents Toolkit) und das TeamsFx SDK gelten laut Microsoft als veraltet (Quellen 13 bis 15). Die Namen ändern sich häufig: vor Verwendung über Quelle 1 und 20 prüfen.

**Prototyp:** im Entwicklermandanten, nur mit Testdaten, mit einem Tab oder einem Bot nach Teams-Vorlage. Das Teams-Werkzeug bringt Gerüst, Test und Bereitstellung mit; Microsoft nennt den „Agents Playground“ als lokales Testwerkzeug ohne Entwicklermandant und Tunnel (Quelle 15; für Teams-spezifische Funktionen nicht ausreichend, nicht verifiziert für Tabs).

**Lokale Entwicklung:** Teams lädt die App über HTTPS; ein lokales Backend braucht einen Tunnel (z.B. ngrok, Dev Tunnels). Microsoft beschreibt Tunnel in einer Seite zum älteren v3-Bot-Framework (Quelle: https://learn.microsoft.com/en-us/previous-versions/microsoftteams/platform/resources/bot-v3/bots-test); die Tunnel-Adresse ändert sich beim Neustart und muss im Manifest/Bot-Endpunkt nachgezogen werden.

**Manifest:** Datei `manifest.json` im Paket, Schema mit Version nach Quelle 16 (aktuelle Version dort abrufen); Prüfung im Entwicklerportal („App validation“, Link in Quelle 9) und gegen das veröffentlichte Schema; zum Teams Store muss das Manifest dem neuesten Schema folgen (Quelle 5).

**Test:**

* Hochladen des Pakets über „Apps, Apps verwalten, App hochladen“ (Quelle 9); Codeänderungen am Backend wirken sofort, Änderungen an der Konfiguration (Manifest) verlangen erneute Installation.
* Test im Teams-Client (Web und Desktop; Verfügbarkeit je nach Richtlinie und Cloud, Quelle 9).
* Oberflächentests: Screenshot im Teams-Web-Client, soweit nach Nutzungsbedingungen zulässig; sonst Test der eingebetteten Seite direkt im Browser mit simuliertem Thema (hell, dunkel, Kontrast).
* Anmeldung und Rechte je Rolle: Token-Prüfung im Backend (Abschnitt 6), Negativtests (kein Token, falsche Zielgruppe, abgelaufenes Token, fremder Mandant).
* Mehrfaches Hochladen einer Nachrichtenerweiterung erzeugt mehrere Instanzen; vermeiden (Quelle 9).

## 5. Bausteine

**Umsetzung:**

* Oberfläche: Teams-UI-Kit und Fluent-UI-Komponenten mit Farb-Tokens statt fester Farben, damit hell, dunkel und Kontrast automatisch gelten (Quelle 8). Komponentenbibliothek im Projekt (`tech-react`), nicht je Modul neu.
* Konfiguration je Modul: Tab-Konfiguration (konfigurierbarer Tab), Einträge im Manifest (`staticTabs`, `configurableTabs`, `bots`, `composeExtensions` laut Schema, Quelle 16), Karten-Vorlagen (Adaptive Cards) für Bots und Nachrichtenerweiterungen als Vorlagendateien mit Parametern.
* Ein Manifest je App; Katalogeinträge bilden sich auf Manifest-Einträge und Modul-Konfiguration ab, nicht auf Code.
* Aktivitäts-Feed-Benachrichtigungen und Deep Links als gemeinsamer Baustein (Quelle 8).

**Erkennungsmerkmale für den `drift-checker`:**

1. Fest eingetragene Farben (`#rrggbb`, `rgb(`) oder Schriften in Oberflächencode statt Farb-Tokens bzw. Theme der Plattform (Suche in `*.css`, `*.tsx`, `*.ts` außerhalb der Theme-Datei).
2. Mehrere nahezu gleiche Adaptive-Card-JSON-Dateien oder Tab-Komponenten statt einer parametrisierten Vorlage (gleiche Struktur, nur Texte verschieden).
3. Konfiguration im Code: Kanal-, Team-, Mandanten- oder Datenquellenkennungen als Literale im Modulcode statt in Manifest oder Modul-Konfiguration.
4. Manifest-Einträge (`staticTabs[].entityId`, `bots[].commands`, `composeExtensions[].commands`), die nicht im Baustein-Katalog stehen.
5. Eigene Anmelde-Seiten oder Fenster (`microsoftTeams.authentication.authenticate`, eigene Login-Formulare) im Modul, wo der Katalog den Anmelde-Baustein vorsieht.

## 6. Rechtemodell

**Umsetzung:**

* Identität: Microsoft Entra ID mit Single Sign-On. Der Tab ruft über die Teams-Bibliothek `getAuthToken()` auf; das Token ist ein JWT, Teams puffert es (Quelle 3). Das Token geht im Header `Authorization` an das Backend.
* Zugriffsschicht ist das Backend: Dort wird das Token geprüft (Signatur, Aussteller, Zielgruppe (`aud`) = App-ID-URI, Gültigkeit, Mandant, Bereich) und die Rolle des Benutzers serverseitig ermittelt. Rechte je Objekt werden dort durchgesetzt, Standard verboten (Konzept, Rechtemodell). Teams-Kontextdaten (Benutzername, Team, Kanal, Besprechung) liefert der Client und sind keine Berechtigung.
* `getAuthToken()` deckt nur grundlegende Benutzerbereiche (z.B. E-Mail, Profil, offline_access, OpenID) ab; andere Graph-Bereiche brauchen einen Austausch (On-Behalf-Of) im Backend. Das OBO-Token gehört nie zum Client; Graph-Aufrufe nur serverseitig (Quelle 3, Empfehlungen).
* Das Token nicht im Client speichern (Quelle 3).
* Berechtigungen der App im Manifest nur so weit wie nötig. Resource-specific Consent (RSC) begrenzt Berechtigungen auf Team, Chat, Besprechung oder Benutzer, wo die App installiert ist; nur Besitzer oder Administratoren gewähren Anwendungsberechtigungen (app-only), Mitglieder delegierte (Quelle 12). RSC-Berechtigungen werden im Entra-Admin-Center nicht angezeigt, sondern im Teams-Installationsdialog.
* Delegierte Rechte vor Anwendungsrechten: Anwendungsrechte nur mit Begründung im Projekt.
* Grenzen: SSO unterstützt OAuth-2.0-Token, kein SAML; keine Anmeldung für anonyme Benutzer; mehrere Domänen je App nicht unterstützt; Weiterleitungen in iframes nicht unterstützt (Quelle 3). Nach Microsofts Seite zum Zustimmen kann eine Mandanten-Richtlinie die Benutzerzustimmung auch bei sonst zustimmbaren Rechten sperren.

**Erkennungsmerkmale für den `drift-checker`:**

1. Schnittstellen (Routen, Handler) des Backends ohne Aufruf der zentralen Token-Prüfung (z.B. Middleware fehlt in der Routen-Registrierung), oder Token nur dekodiert, nicht verifiziert (`jwt.decode(` ohne `verify`, `jwt-decode` auf dem Server).
2. Prüfung von Rollen oder Rechten nur in Client-Code (Bedingungen auf `app.getContext()`/`context.user`, `context.team`, `channel` entscheiden Zugriff, ohne Serverprüfung).
3. Zugriff auf Daten mit Anwendungsrechten (Client-Credentials-Fluss, `.default`-Bereich) in Code, der im Namen eines Benutzers handelt, ohne Begründung.
4. Zu weit gefasste Berechtigungen im Manifest: `webApplicationInfo`/`authorization.permissions.resourceSpecific` mit `*.ReadWrite.*`, `*.Manage.*`, `ChannelMessage.Read.Group`, `ChatMessage.Read.Chat` ohne Eintrag im Projekt, der sie begründet.
5. OBO- oder Graph-Token an den Client zurückgegeben (Antwort enthält `access_token`).

## 7. Schemaänderungen und Rollback

**Manifest und App-Update:**

* Jede Änderung erhöht die App-Version (`version` im Manifest) und das Paket wird neu hochgeladen bzw. veröffentlicht. Genaue Versionsregeln und Fristen: im Schema nachschlagen (nicht verifiziert).
* Änderungen an Konfiguration (Manifest) verlangen erneute Installation, Codeänderungen wirken sofort (Quelle 9, benutzerdefinierte Apps). Bei einem Update muss der Benutzer in einem Kontext zustimmen, das Update gilt dann in allen zugehörigen Kontexten (Quelle 9).
* Berechtigungen: Eine Erweiterung der Berechtigungen löst eine neue Zustimmung aus; Erweiterung vermeiden oder ankündigen. Nach Microsoft gilt die Zustimmung nur im Installationskontext (Quelle 12).
* Neue Manifest-Version des Schemas nur nach Prüfung, welche Eigenschaften sich ändern (Verlauf in Quelle 16, mehrere Eigenschaften je Version neu).

**Verträglichkeit:** Alte Clients (Teams-Versionen) und neue Backend-Version laufen zeitweise gleichzeitig; Backend bleibt für das alte und das neue Paket lauffähig (erst erweitern, später aufräumen). Datenmodell des Backends: nach dem Skill der gewählten Technologie (`tech-nodejs` Abschnitt 7 usw.).

**Rollback:**

* Vorgängerversion von App-Paket und Backend gemeinsam wiederherstellen; das alte Paket mit der höheren Versionsnummer neu verpacken (Version nicht zurücksetzen; nicht verifiziert, ob Teams kleinere Versionen ablehnt).
* Verzögerungen bei Veröffentlichung in der Organisation und beim Zwischenspeichern der App im Client: Microsoft nennt bis zu 24 Stunden für Wirkung von Richtlinien (Quelle 10); für App-Updates nennt die gelesene Dokumentation keine feste Frist (nicht belegt). Rollback-Zeit entsprechend einplanen.
* Datenänderungen am Backend: Sicherung vor der Migration; was nicht rückgängig zu machen ist, vorher benennen.

## 8. Fallstricke, Beispiel, Prüffragen

**Fallstricke:** Zwischenspeicher der App im Client und Richtlinienverzögerung (bis 24 Stunden); iframe-Einschränkungen (Weiterleitungen, Cookies von Dritten, z.B. iOS blockiert Cookies von Dritten, Quelle 3); wechselnde Tunnel-Adresse; mehrfaches Hochladen einer Nachrichtenerweiterung; Umbenennung und Veralten der Werkzeuge; Bot, der nicht mit einer Teams-App verbunden ist, ist für Benutzer nicht ansprechbar (Quelle 9).

**Beispiel (erfunden):** Persönlicher Tab „Bestellübersicht“ liest über das Backend die Liste „Bestellungen“. Der Tab holt per `getAuthToken()` ein Token, das Backend prüft Aussteller und Zielgruppe, ermittelt die Rolle „Lesen“ aus seiner Matrix und liefert nur sichtbare Zeilen.

**Prüffragen für den `technology-expert`:**

1. Ist Teams als Auslieferung wirklich nötig, oder genügt eine Webanwendung?
2. Erlaubt der Mandant eigene Apps und wer gibt frei?
3. Welche Werkzeuge (Teams SDK, Developer CLI) sind aktuell (Quellen 13 bis 15 und 20)?
4. Wo liegt die Zugriffsschicht, und wie prüft sie das Token?
5. Welche Berechtigungen stehen im Manifest und warum?
6. Wie wird ein Rollback von Paket und Backend gemeinsam gemacht?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-06 |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
