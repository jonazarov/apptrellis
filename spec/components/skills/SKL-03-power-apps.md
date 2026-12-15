---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-03 Technologie-Skill Microsoft Power Apps

Ziel in `plugin/`: `skills/tech-power-apps/SKILL.md` (Skill-Name `tech-power-apps`).

## Zweck

Fachwissen zu Microsoft Power Apps (Canvas-Apps, Model-driven Apps, Code-Komponenten) auf der Power Platform, einschließlich der Datenhaltung in Dataverse, soweit Power Apps sie nutzt.

## Quellen

* KI-Umsetzung: 3.5, 3.5.1 (Eintrag Microsoft Power Apps). Konzept: Baustein-Katalog, Rechtemodell, Phase 2, Phase 3 (Prototyp), Phase 4.
* TPL-09 (Name `tech-power-apps`), AGT-06, CMD-15.

## Auslöser und Voraussetzungen

* Übergabe an `technology-expert` und Entwickler-Fachexperten, wenn Power Apps infrage kommt oder gewählt ist.
* Frontmatter `description`: Power Apps, Canvas, Model-driven, Dataverse, Power Fx, Lösungen; steuert das Laden.
* Abgrenzung: `tech-power-automate` (Abläufe und Trigger; Power Apps ruft sie auf, der Skill verweist), `tech-power-bi` (Auswertung; Einbettung in Apps nur erwähnen), `tech-teams-apps` (Power Apps als Teams-App ist Verweis, Teams-Manifest dort). Gemeinsame Plattformthemen (Umgebungen, Lösungen, Datenverlustprävention) stehen einmal in diesem Skill; `tech-power-automate` und `tech-power-bi` verweisen darauf (Annahme).

## Eingaben

* Pflichtlektüre beim Bau: TPL-09, KI-Umsetzung 3.5/3.5.1, diese Spezifikation. Nachschlagen: offizielle Dokumentation.

## Zu behandelnde Themen je Inhaltspunkt

1. **Einsatzgebiet.** Canvas-App (freie Gestaltung, Power Fx) gegenüber Model-driven App (datengetrieben aus Dataverse) gegenüber Code-Komponenten (Power Apps Component Framework); Auswahlkriterien; Stärken (schnelle Entwicklung, Anbindung Microsoft-Dienste), Grenzen (Delegierungsgrenzen, Datenmengen, Leistung, Gestaltungsspielraum, Abhängigkeit von Lizenzen und Plattformänderungen, Konnektoren, Standard- und Premium-Einordnung). Art des Lizenzmodells (je Nutzer, je App bzw. nach Verbrauch, Premium-Konnektoren, Dataverse-Kapazität) und Kostentreiber, ohne Beträge und Pläne; Eignung nach Projektklasse (H: Betriebskosten voraussichtlich nicht nahe null, deutlich benennen).
2. **Dokumentation.** Quellenverzeichnis (Quelle, Beantwortet, Link, Abrufdatum): Dokumentation zu Canvas-Apps, Model-driven Apps, Dataverse, Power Fx, Component Framework, ALM, Power Platform CLI, Sicherheit; Pflichtzeilen für Preise und Lizenzbedingungen, Versionen und Unterstützung (Release-Pläne) und Sicherheitshinweise.
3. **Zugangsprüfung.** Zugang zu einer Power-Platform-Umgebung (Entwicklungs-, Test-, Produktionsumgebung), Lizenz des Entwicklers und der Nutzer, Rechte (Maker, Umgebungsrolle), Dataverse in der Umgebung vorhanden, Power Platform CLI, Datenverlustprävention-Richtlinien der Umgebung; Zugang gehört privat oder der Organisation (im Projekt festhalten); Zulässigkeit prüfen. Werkzeuge zu Power Platform sind noch nicht geprüft (KI-Umsetzung 9 Nr. 5), das nennt der Skill.
4. **Prototyp, Entwicklung, Test.** Umgebungsstrategie (Entwicklung/Test/Produktion), Entwicklung in Lösungen, Versionsverwaltung der entpackten Lösung (Quellcode in Git), Power Fx als Formelsprache, Delegierung, Leistungshinweise, Test: Test Studio bzw. Test Engine für Canvas-Apps (Verfügbarkeit aktuell über das Quellenverzeichnis prüfen) und Oberflächentests im Browser; Tests der Rechte mit Testkonten je Rolle; Prototyp nur in Entwicklungsumgebung mit Testdaten, nie mit echten Daten.
5. **Bausteine.** Wiederverwendbare Komponenten: Komponentenbibliotheken (Canvas-Komponenten mit Eingabe-/Ausgabeeigenschaften) als Baustein-Katalog, Code-Komponenten, Themes/Design-Grundlage in zentralen Variablen oder Bibliothek, Konfiguration je Modul über Daten (Konfigurationstabelle in Dataverse oder Umgebungsvariablen), bei Model-driven die Formular-, Ansichts- und Sitemap-Definition als Konfiguration. Erkennungsmerkmale für den `drift-checker`: Steuerelemente (Galerie, Tabelle, Formular, Schaltflächen) mit eigener Formatierung direkt in einem Bildschirm statt Komponente aus der Bibliothek; fest eingetragene Farben/Schriften statt Design-Grundlage; kopierte Komponenten ohne Bibliotheksbezug; Bildschirm mit Logik statt Konfiguration.
6. **Rechtemodell.** Dataverse-Sicherheitsrollen (Rolle, Privileg, Zugriffsebene/Geschäftseinheit, Besitz) als zentrale Zugriffsschicht; Spaltensicherheit, Freigabe, Teams; Durchsetzung auf dem Server in Dataverse, nicht in der App (Ausblenden von Steuerelementen ist keine Prüfung); Sichtbarkeitsbereiche über Zugriffsebenen; Verhalten bei anderen Datenquellen (z.B. SharePoint-Listen: Rechte der Quelle). Erkennungsmerkmale: App oder Flow greift über einen Konnektor mit gemeinsamer/fremder Identität zu und umgeht so die Sicherheitsrollen; Rollenprüfungen als Formel in Bildschirmen (z.B. Sichtbarkeit nach Benutzername/E-Mail) statt Sicherheitsrolle; Daten in Tabellen ohne Sicherheitsrolle/mit organisationsweitem Lesezugriff; Datenquelle ohne Rechte der Plattform (z.B. Excel-Datei) für Fachdaten.
7. **Schemaänderungen und Rollback.** Lösungen (verwaltet/unverwaltet), Lösungsversionen, Export/Import je Umgebung, Umgebungsvariablen und Verbindungsreferenzen je Umgebung, Schemaänderungen in Dataverse: erst Spalten/Tabellen ergänzen, alte Elemente erst nach Umstellung entfernen, bestehende Apps und Abläufe nicht brechen, Datenmigration, Rollback über Wiederherstellung einer früheren Lösungsversion und Sicherung der Umgebung (Möglichkeiten und Grenzen über das Quellenverzeichnis belegen).

Kann-Abschnitte: Fallstricke (Delegierung, Besitz von Verbindungen, Namenskonflikte in Lösungen), neutrale Beispiele, Prüffragen.

## Offizielle Dokumentation (Einstiegs-URLs)

Einstiegs-URLs für das Quellenverzeichnis, geprüft am 2026-12-14 (HTTP-Abruf erfolgreich, Inhalt nicht im Einzelnen geprüft); Pflichtquellen für Versionen und Sicherheitshinweise (Release-Pläne, Security Update Guide) kommen hinzu, geprüft 2026-12-15:

* https://learn.microsoft.com/en-us/power-apps/ (Einstieg)
* https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/ (Canvas-Apps)
* https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/ (Model-driven Apps)
* https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/component-library (Komponentenbibliothek)
* https://learn.microsoft.com/en-us/power-apps/developer/component-framework/overview (Code-Komponenten)
* https://learn.microsoft.com/en-us/power-platform/power-fx/overview (Power Fx)
* https://learn.microsoft.com/en-us/power-platform/alm/ (Application Lifecycle Management, Lösungen)
* https://learn.microsoft.com/en-us/power-platform/developer/cli/introduction (Power Platform CLI)
* https://learn.microsoft.com/en-us/power-platform/admin/wp-security-cds (Dataverse-Sicherheit, Besitzmodell)
* https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq (Lizenzierung)
* https://www.microsoft.com/en-us/power-platform/products/power-apps/pricing (Preise; regional und zeitlich veränderlich, automatisierter Abruf 2026-12-15: 403)
* https://learn.microsoft.com/en-us/power-platform/release-plan/ (Versionen und Unterstützung)
* https://msrc.microsoft.com/update-guide (Sicherheitshinweise)

## Ergebnisse

* `plugin/skills/tech-power-apps/SKILL.md` mit Frontmatter, Kopf nach TPL-02 und den sieben Abschnitten; Status `draft`.

## Regeln und Grenzen

* TPL-09 Abschnitt 6. Keine Mandanten-, Umgebungs- oder Lizenzangaben einer Organisation (stehen im Regelwerk-Profil). Der Skill fasst die öffentliche Dokumentation nicht zusammen und enthält keine tagesaktuellen Angaben (Preise und Lizenzbedingungen, Versionen und Unterstützungszeiträume, Sicherheitshinweise); sie werden bei Bedarf über das Quellenverzeichnis (Abschnitt 2) abgerufen (KI-Umsetzung 3.5).
* Zugangsprüfung nennt ausdrücklich, dass Werkzeuge zu Power Platform noch nicht geprüft sind.

## Abnahme

* Alle sieben Abschnitte vorhanden; Canvas, Model-driven, Komponentenbibliotheken, Sicherheitsrollen und Lösungen/ALM werden behandelt.
* Abschnitt 5 und 6 enthalten je mindestens ein konkretes Erkennungsmerkmal für den `drift-checker` (s.o.).
* Abschnitt 1 nennt Art des Lizenzmodells und Kostentreiber; Abschnitt 2 ist ein Quellenverzeichnis mit Pflichtzeilen für Preise und Lizenzbedingungen, Versionen und Unterstützung, Sicherheitshinweise. Kein Preis, Versionsstand oder Sicherheitshinweis im Skill (KI-Umsetzung 3.5); Unsicheres gekennzeichnet.
* Abgrenzung zu Power Automate, Power BI und Teams Apps im Skill.
* Keine Secrets oder Organisationsdaten.

## Annahmen und offene Punkte

* Annahme: Dataverse wird in diesem Skill mitbehandelt (kein eigener Dataverse-Skill in 3.5.1).
* Annahme: Plattformübergreifende Themen (Umgebungen, Lösungen, Datenverlustprävention) stehen hier, die übrigen Power-Skills verweisen darauf.
* Offen: Zugangsprüfung zu Power Platform (KI-Umsetzung 9 Nr. 5).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
