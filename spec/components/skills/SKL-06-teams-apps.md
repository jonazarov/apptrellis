---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-06 Technologie-Skill Microsoft Teams Apps

Ziel in `plugin/`: `skills/tech-teams-apps/SKILL.md` (Skill-Name `tech-teams-apps`).

## Zweck

Fachwissen zu Apps für Microsoft Teams (Tabs, Bots, Nachrichtenerweiterungen, Besprechungs-Erweiterungen; App-Manifest, Veröffentlichung), auch für Apps, die Microsoft 365 insgesamt erweitern, soweit die Plattform sie gemeinsam beschreibt.

## Quellen

* KI-Umsetzung: 3.5, 3.5.1 (Eintrag Microsoft Teams Apps). Konzept: Baustein-Katalog, Rechtemodell, Phase 2.
* TPL-09 (Name `tech-teams-apps`), AGT-06, CMD-15.

## Auslöser und Voraussetzungen

* Übergabe, wenn die Anwendung in Teams ausgeliefert oder bedient werden soll.
* Frontmatter `description`: Teams-App, Tab, Bot, Nachrichtenerweiterung, App-Manifest, Teams-Single-Sign-On; steuert das Laden.
* Abgrenzung: Teams ist die Hülle und Auslieferung; die Anwendung selbst nutzt eine Hosting-/Oberflächentechnologie (`tech-nodejs`, `tech-typescript`, `tech-react`, `tech-python`) oder Power Apps (`tech-power-apps`; Power Apps in Teams nur als Verweis). Plattformthemen von Power Platform siehe SKL-03.

## Eingaben

* Pflichtlektüre beim Bau: TPL-09, KI-Umsetzung 3.5/3.5.1, diese Spezifikation. Nachschlagen: offizielle Dokumentation.

## Zu behandelnde Themen je Inhaltspunkt

1. **Einsatzgebiet.** App-Arten (persönliche App, Kanal-/Gruppen-Tab, Bot, Nachrichtenerweiterung, Besprechungs-App), wann Teams als Auslieferung sinnvoll ist; Stärken (Nähe zu Nutzern, Anmeldung über Microsoft-Konto, Benachrichtigungen), Grenzen (Abhängigkeit von Mandanten-Richtlinien, Freigabe durch Administratoren, Plattformänderungen und Umbenennungen der Werkzeuge, Oberflächenvorgaben). Art des Lizenzmodells (Teams/Microsoft-365-Plan der Nutzer, Hosting, Azure-Dienste) und Kostentreiber, ohne Beträge und Pläne; Eignung nach Projektklasse.
2. **Dokumentation.** Plattformdokumentation, App-Manifest-Schema, Authentifizierung/Single Sign-On, Entwicklerwerkzeuge (Entwicklerportal, Teams SDK, Teams Developer CLI), Veröffentlichung, Designrichtlinien; als Quellenverzeichnis (Quelle, Beantwortet, Link, Abrufdatum) mit Pflichtzeilen für Preise und Lizenzbedingungen, Versionen und Unterstützung (Neuerungen der Plattform, Manifest-Schema) und Sicherheitshinweise; Namen und Stand der Werkzeuge werden dort abgerufen, nicht im Skill festgeschrieben.
3. **Zugangsprüfung.** Microsoft-365-Mandant mit zulässigen Sideloading-/Entwicklerrechten oder Entwicklermandant, Rechte zum Hochladen und Veröffentlichen von Apps, Administratorfreigabe, App-Registrierung für Anmeldung, Hosting-Umgebung für das Backend, Test-Konten; Zugang gehört privat oder der Organisation (im Projekt festhalten); keine Zugangsdaten im Skill.
4. **Prototyp, Entwicklung, Test.** Lokale Entwicklung und Tunnel/Zugriff von Teams auf lokales Backend, Teams SDK und Teams Developer CLI (Nachfolger; das Microsoft 365 Agents Toolkit, früher Teams Toolkit, ist für Teams-Apps laut Microsoft veraltet), Entwicklerportal, Manifest-Validierung, Test im Teams-Client (Web/Desktop) und in der Testumgebung, Oberflächentests (Screenshot im Teams-Web-Client, soweit zulässig; sonst Test der eingebetteten Seite), Test der Anmeldung und der Rechte je Rolle; Prototyp nur mit Testdaten und im Entwicklermandanten.
5. **Bausteine.** Wiederverwendbare Komponenten der Oberfläche (Komponentenbibliothek, vorgegebene Teams-UI-Bibliothek/Designsystem der Plattform, Thema hell/dunkel/Kontrast), Konfiguration je Modul (Tab-Konfiguration, Manifest, Karten-Vorlagen für Bots und Nachrichtenerweiterungen). Erkennungsmerkmale für den `drift-checker`: eigene Oberflächenelemente oder fest eingetragene Farben/Schriften statt Bausteine und Theme der Plattform; mehrere nahezu gleiche Karten-/Tab-Implementierungen; Konfiguration im Code statt im Manifest/Modul-Konfiguration; Manifest-Einträge, die nicht im Katalog stehen.
6. **Rechtemodell.** Identität über Microsoft Entra ID/Single Sign-On; Zugriffsschicht ist das Backend: Token (Zugriffstoken) wird serverseitig geprüft (Aussteller, Zielgruppe, Gültigkeit, Bereiche), Rechte je Objekt dort durchgesetzt; Teams-Kontextdaten (Benutzername, Team, Kanal) allein sind keine Berechtigung; Berechtigungen der App im Manifest und Zustimmung (Resource-specific Consent) nur so weit wie nötig; Weitergabe an andere Dienste (On-Behalf-Of). Erkennungsmerkmale: Schnittstellen des Backends ohne Token-Prüfung oder mit Prüfung nur im Client; Berechtigung nach Teams-Kontext statt serverseitiger Rolle; Datenzugriff mit Anwendungsrechten statt delegierten Rechten ohne Begründung; zu weit gefasste Berechtigungen im Manifest.
7. **Schemaänderungen und Rollback.** Manifest-Versionierung und App-Update (Versionsnummer, Zustimmungen bei Rechteänderung), Verträglichkeit alter Client-/Backend-Versionen, Änderungen am Datenmodell des Backends nach der jeweiligen Technologie (erweitern vor aufräumen); Rollback durch Wiederveröffentlichung der Vorgängerversion von App-Paket und Backend, Möglichkeiten und Verzögerungen bei Veröffentlichung/Zwischenspeicher über das Quellenverzeichnis belegen.

Kann-Abschnitte: Fallstricke (Zwischenspeicher von Apps, iFrame-Einschränkungen, Tunnel, Umbenennung der Werkzeuge), neutrale Beispiele, Prüffragen.

## Offizielle Dokumentation (Einstiegs-URLs)

Einstiegs-URLs für das Quellenverzeichnis, geprüft am 2026-12-14 (HTTP-Abruf erfolgreich, Inhalt nicht im Einzelnen geprüft); Pflichtquellen für Preise, Versionen und Sicherheitshinweise kommen hinzu, geprüft 2026-12-15:

* https://learn.microsoft.com/en-us/microsoftteams/platform/ (Einstieg)
* https://learn.microsoft.com/en-us/microsoftteams/platform/overview (Überblick)
* https://learn.microsoft.com/en-us/microsoftteams/platform/tabs/what-are-tabs (Tabs)
* https://learn.microsoft.com/en-us/microsoftteams/platform/bots/what-are-bots (Bots)
* https://learn.microsoft.com/en-us/microsoftteams/platform/messaging-extensions/what-are-messaging-extensions (Nachrichtenerweiterungen)
* https://learn.microsoft.com/en-us/microsoftteams/platform/resources/schema/manifest-schema (Manifest-Schema)
* https://learn.microsoft.com/en-us/microsoftteams/platform/tabs/how-to/authentication/tab-sso-overview (Single Sign-On)
* https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/build-and-test/teams-developer-portal (Entwicklerportal)
* https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/deploy-and-publish/apps-publish-overview (Veröffentlichung)
* https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/design/design-teams-app-overview (Design)
* https://learn.microsoft.com/en-us/microsoft-365/developer/ (Microsoft-365-Entwickler; aktueller Einstieg zum Toolkit)
* https://www.microsoft.com/en-us/microsoft-teams/compare-microsoft-teams-options (Preise; automatisierter Abruf 2026-12-15: 403, nicht geprüft)
* https://learn.microsoft.com/en-us/microsoftteams/platform/whats-new (Versionen und Unterstützung)
* https://msrc.microsoft.com/update-guide (Sicherheitshinweise)

Hinweis zum Toolkit: Die frühere Adresse `…/microsoftteams/platform/toolkit/teams-toolkit-fundamentals` leitet auf eine Seite unter `previous-versions` mit dem Titel „Microsoft 365 Agents Toolkit“ um; das Werkzeug wurde umbenannt. Der Skill verweist auf die Quellen für den aktuellen Namen, statt ihn festzuschreiben (Annahme: beim Bau erneut prüfen). Die Adresse `…/build-and-test/debug-local` lieferte 404 und wird nicht verwendet. Beim Bau (3f) festgestellt: Für Teams-Apps nennt Microsoft das Agents Toolkit veraltet und verweist auf Teams SDK und Teams Developer CLI (Abruf 2026-12-14); der Skill nennt dies nur als Hinweis, ohne Datum und Stand.

## Ergebnisse

* `plugin/skills/tech-teams-apps/SKILL.md` mit Frontmatter, Kopf nach TPL-02 und den sieben Abschnitten; Status `draft`.

## Regeln und Grenzen

* TPL-09 Abschnitt 6. Keine Mandanten-, App-Registrierungs- oder Lizenzangaben einer Organisation. Der Skill fasst die öffentliche Dokumentation nicht zusammen und enthält keine tagesaktuellen Angaben (Preise und Lizenzbedingungen, Versionen und Unterstützungszeiträume, Sicherheitshinweise); sie werden bei Bedarf über das Quellenverzeichnis (Abschnitt 2) abgerufen (KI-Umsetzung 3.5).
* Zugangsprüfung nennt, dass die Prüfung zu Werkzeugen für Teams/Power Platform noch aussteht (KI-Umsetzung 9 Nr. 5).

## Abnahme

* Alle sieben Abschnitte vorhanden; Manifest, Single Sign-On/Token-Prüfung, Sideloading/Freigabe und Veröffentlichung werden behandelt.
* Abschnitt 5 und 6 enthalten je mindestens ein konkretes Erkennungsmerkmal für den `drift-checker`.
* Abschnitt 1 nennt Art des Lizenzmodells und Kostentreiber; Abschnitt 2 ist ein Quellenverzeichnis mit Pflichtzeilen für Preise und Lizenzbedingungen, Versionen und Unterstützung, Sicherheitshinweise. Kein Preis, Versionsstand, Schema-Stand oder Sicherheitshinweis im Skill (KI-Umsetzung 3.5); Umbenennung der Werkzeuge als Fallstrick berücksichtigt, Namen über die Quellen abzurufen.
* Abgrenzung zu den Hosting-/Oberflächen-Skills und zu Power Apps im Skill.
* Keine Secrets oder Organisationsdaten.

## Annahmen und offene Punkte

* Annahme: Teams Apps sind Hülle und Auslieferung; Datenhaltung und Backend folgen der gewählten Technologie, Abschnitte 5 bis 7 verweisen dorthin, soweit nicht Teams-spezifisch.
* Annahme: Der Skill behandelt Teams-spezifische Erweiterungen von Microsoft 365 nur, wo die Plattform sie gemeinsam beschreibt.
* Offen: Zugangsprüfung zu Teams/Power Platform (KI-Umsetzung 9 Nr. 5).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Teams SDK |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
