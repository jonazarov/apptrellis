---
name: tech-power-apps
description: Fachwissen zu Microsoft Power Apps (Canvas-Apps, Model-driven Apps, Code-Komponenten, Power Fx, Dataverse, Lösungen, Umgebungen, Datenverlustprävention) auf der Power Platform. Laden bei Plattformvergleich, Prototyp, Entwicklung, Test, Entwurf von Bausteinen (Komponentenbibliothek), Rechtemodell (Dataverse-Sicherheitsrollen) oder Schemaänderungen mit Power Apps. Enthält die gemeinsamen Plattformthemen, auf die tech-power-automate und tech-power-bi verweisen.
status: draft
version: 0.1.0
date: 2026-12-14
---
<!-- spec: SKL-03 -->

# Microsoft Power Apps

Power Apps (Canvas-Apps, Model-driven Apps, Code-Komponenten) auf der Power Platform, einschließlich der Datenhaltung in Dataverse, soweit Power Apps sie nutzt. Gemeinsame Plattformthemen (Umgebungen, Lösungen, Datenverlustprävention, Lizenzen) stehen einmal hier; `tech-power-automate` und `tech-power-bi` verweisen darauf (Annahme der Spezifikation).

Abgrenzung:
* `tech-power-automate`: Abläufe und Trigger; Power Apps ruft Flows auf, dieser Skill verweist.
* `tech-power-bi`: Auswertung; Einbettung in Apps nur erwähnt.
* `tech-teams-apps`: Power Apps als Teams-App ist Verweis, das Teams-Manifest steht dort.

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

**App-Arten und Auswahl.**
* **Canvas-App:** freie Gestaltung der Oberfläche, Logik in Power Fx; geeignet für aufgabenbezogene, individuell gestaltete Apps.
* **Model-driven App:** datengetrieben aus Dataverse; Formulare, Ansichten und Navigation (Sitemap) werden aus dem Datenmodell zusammengesetzt; geeignet für datenzentrierte Fachanwendungen mit vielen Tabellen und Prozessen.
* **Code-Komponenten (Power Apps Component Framework):** eigene Steuerelemente in Code für Canvas- und Model-driven Apps; nur wenn Standardsteuerelemente nicht reichen.
* Auswahl: Datenmodell und Rechte zentral in Dataverse, viele Formulare: Model-driven. Individuelle Oberfläche, wenige Datenquellen: Canvas. Wiederkehrende Sonderbedienelemente: Code-Komponente.

**Stärken.** Schnelle Entwicklung, Anbindung vieler Microsoft-Dienste über Konnektoren, integrierte Sicherheit und Lösungsverwaltung in Dataverse.

**Grenzen.**
* **Delegierung:** Wird eine Abfrage nicht an die Datenquelle delegiert, holt die App nur die ersten 500 Datensätze (Standard); einstellbar bis höchstens 2.000 (für `UpdateIf`/`RemoveIf` und Excel bis 10.000). Quelle: Doku zu Datenquellen/Delegierung, Abruf 2026-12-14 (Suchtreffer-Zusammenfassung). Delegierungswarnung (gelbes Dreieck) ernst nehmen; Dataverse hat die breiteste Delegierungsunterstützung.
* Datenmengen, Leistung, begrenzter Gestaltungsspielraum bei Canvas, Abhängigkeit von Lizenzen und Plattformänderungen, Einordnung von Konnektoren in Standard und Premium.
* Zugriff auf Dataverse erfordert in der Regel Premium-Lizenz (Abschnitt unten; Einordnung beim Bau gegen die Lizenzdokumentation prüfen: unsicher).

**Lizenzmodell und Kosten** (Stand 2026-12-14, USD-Listenpreise, Änderungen vorbehalten, regional abweichend):
* Power Apps Premium: etwa 20 USD je Nutzer und Monat bei jährlicher Zahlung, unbegrenzt viele Apps. Quelle: Microsoft-Preisseite https://www.microsoft.com/en-us/power-platform/products/power-apps/pricing und Power Platform Licensing Guide (Suchtreffer, Abruf 2026-12-14; Seite regional und zeitlich veränderlich).
* Pay-as-you-go je aktivem Nutzer und App: etwa 10 USD im Monat nach dem Licensing Guide (ältere Fassungen nannten 5 USD: unsicher, vor Verwendung aktuelle Fassung prüfen).
* Mengenrabatt ab 2.000 neuen Lizenzen (12 USD je Nutzer und Monat laut Guide, unsicher).
* Dataverse-Speicher (Datenbank, Datei, Protokoll) wird nach Kapazität bemessen; Mengen und Preise: Lizenzierungs-FAQ https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq (Abruf 2026-12-14; Einzelwerte hier nicht geprüft: unsicher).
* Ob ein Projekt in der Klasse H (Betriebskosten nahe null) tragbar ist: Power Apps ist in der Regel kostenpflichtig pro Nutzer; Betriebskosten voraussichtlich nicht nahe null, das ist im Plattformvergleich deutlich zu benennen. Eine Entwickler-/Testmöglichkeit ohne Kosten ist je Mandant zu prüfen (nicht im Einzelnen geprüft: unsicher).

## 2. Dokumentation

| Quelle | Link | Abrufdatum |
|---|---|---|
| Power Apps (Einstieg) | https://learn.microsoft.com/en-us/power-apps/ | 2026-12-14 |
| Canvas-Apps | https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/ | 2026-12-14 |
| Model-driven Apps | https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/ | 2026-12-14 |
| Komponentenbibliothek | https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/component-library | 2026-12-14 |
| Code-Komponenten (Component Framework) | https://learn.microsoft.com/en-us/power-apps/developer/component-framework/overview | 2026-12-14 |
| Power Fx | https://learn.microsoft.com/en-us/power-platform/power-fx/overview | 2026-12-14 |
| ALM und Lösungen | https://learn.microsoft.com/en-us/power-platform/alm/ | 2026-12-14 |
| Lösung aktualisieren oder upgraden | https://learn.microsoft.com/en-us/power-apps/maker/data-platform/update-solutions | 2026-12-14 |
| Power Platform CLI | https://learn.microsoft.com/en-us/power-platform/developer/cli/introduction | 2026-12-14 |
| Dataverse-Sicherheit (Besitzmodell) | https://learn.microsoft.com/en-us/power-platform/admin/wp-security-cds | 2026-12-14 |
| Sicherheitsrollen und Privilegien | https://learn.microsoft.com/en-us/power-platform/admin/security-roles-privileges | 2026-12-14 |
| Umgebungsvariablen | https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables | 2026-12-14 |
| Lizenzierung (FAQ) | https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq | 2026-12-14 |
| Preise | https://www.microsoft.com/en-us/power-platform/products/power-apps/pricing | 2026-12-14 |
| Test Engine (veraltet) und Playwright-Beispiele | https://learn.microsoft.com/en-us/power-platform/test-engine/overview | 2026-12-14 |

Stand der Plattform: Dokumentation ohne feste Versionsnummer, laufend aktualisiert; maßgeblich ist der Abrufstand 2026-12-14. Neuerungen in den Release-Plänen der Power Platform prüfen.

## 3. Zugangsprüfung

Zu Beginn abfragen (nie die Werte festhalten):
* Zugang zu einer Power-Platform-Umgebung: Entwicklungs-, Test-, Produktionsumgebung vorhanden? Nur in der Entwicklungsumgebung prototypisieren.
* Lizenz des Entwicklers und der Nutzer (Abschnitt 1); Rechte (Maker, Umgebungsrolle, z.B. Environment Maker, Systemanpassung).
* Dataverse in der Umgebung vorhanden (Datenbank angelegt)?
* Power Platform CLI (`pac`) installiert und angemeldet (Anmeldung interaktiv, keine Zugangsdaten in Dateien)?
* Datenverlustprävention-Richtlinien (DLP) der Umgebung: welche Konnektoren sind erlaubt, welche blockiert, welche Gruppen (Geschäft/Nicht-Geschäft) dürfen nicht gemischt werden?
* Wem gehört der Zugang (privat oder Organisation)? Zulässigkeit prüfen; im Projekt festhalten (`project-profile.md`). Keine Mandanten-, Umgebungs- oder Lizenzangaben im Skill.
* Bei fehlendem Zugang: melden und nicht auf andere Wege ausweichen (z.B. persönliche Konten für Fachdaten).

Stand: Die Prüfung der Werkzeuge zu Power Platform steht noch aus (KI-Umsetzung 9 Nr. 5); vor dem ersten Einsatz mit dem Projektleiter klären.

## 4. Prototyp, Entwicklung, Test

* **Umgebungsstrategie:** Entwicklung, Test, Produktion getrennt; Änderungen wandern als Lösung von Umgebung zu Umgebung, nie von Hand in Produktion ändern.
* **Entwicklung in Lösungen:** Alle Komponenten (Apps, Tabellen, Flows, Umgebungsvariablen, Verbindungsreferenzen) in einer Lösung mit eigenem Herausgeber; Lösung entpackt in Git versionieren (z.B. `pac solution unpack`/`pack`), Quelltext reviewbar.
* **Power Fx** als Formelsprache: benannte Formeln und zentrale Variablen für Wiederverwendung, `With`/`Concurrent` für Leistung; Delegierung beachten (Abschnitt 1).
* **Leistung:** Daten vorab filtern statt in der App, Bildschirm-Start schlank, Anzahl Datenquellenaufrufe gering.
* **Test:**
  * Test Engine ist nach der Deprecation-Mitteilung seit April 2026 veraltet; Microsoft verweist auf die Playwright-Beispiele der Power Platform (TypeScript, Standard-Playwright-Runner). Quelle: https://learn.microsoft.com/en-us/power-platform/test-engine/overview und Migrationsleitfaden, Abruf 2026-12-14 (Suchtreffer).
  * Test Studio für Canvas-Apps: aktueller Status nicht ermittelt (unsicher); Verfügbarkeit mit Datum beim Bau prüfen.
  * Oberflächentests im Browser (Browser-Test des Projekts) gegen die App in der Testumgebung.
  * Tests der Rechte mit Testkonten je Rolle (Abschnitt 6).
* **Prototyp:** nur in der Entwicklungsumgebung mit Testdaten, nie mit echten Daten; Prototyp-Lösung getrennt benennen; Verbindungen auf Testkonten.

## 5. Bausteine

**Umsetzung.**
* **Komponentenbibliotheken** (Canvas-Komponenten mit Eingabe- und Ausgabeeigenschaften) als Baustein-Katalog: eine Bibliotheks-App, aus der alle Apps ihre Komponenten (Tabelle, Formular, Schaltfläche, Kopfbereich) beziehen. Code-Komponenten für Sonderbedienelemente.
* **Design-Grundlage** (Farben, Schriften, Abstände) in zentralen Variablen/benannten Formeln oder in der Bibliothek, nicht je Steuerelement.
* **Konfiguration je Modul über Daten:** Konfigurationstabelle in Dataverse oder Umgebungsvariablen; Bildschirm liest Spalten/Felder/Filter daraus.
* **Model-driven:** Formular-, Ansichts- und Sitemap-Definition sind die Konfiguration; keine eigene Oberflächenlogik per Skript, wo eine Einstellung genügt.

**Erkennungsmerkmale für den `drift-checker`** (in der entpackten Lösung prüfbar, z.B. in `*.pa.yaml`/Canvas-App-Quelle):
1. Steuerelemente (Galerie, Tabelle, Formular, Schaltflächen) mit eigener Formatierung direkt in einem Bildschirm statt Komponenteninstanz aus der Bibliothek (z.B. `Fill`, `Color`, `Font`, `Size` mit Literalwerten im Bildschirm).
2. Fest eingetragene Farben/Schriften (`RGBA(...)`, `ColorValue("#...")`, `Font.`-Literale) statt Referenz auf die Design-Grundlage.
3. Kopierte Komponenten ohne Bibliotheksbezug (Komponente im App-Quelltext statt aus der Komponentenbibliothek).
4. Bildschirm mit Logik (lange Formeln, Filter, feste Listen) statt Konfiguration aus Daten.

## 6. Rechtemodell

**Umsetzung: Dataverse-Sicherheitsrollen als zentrale Zugriffsschicht.**
* Sicherheitsrolle = Menge von Privilegien je Tabelle (Create, Read, Write, Delete, Append, Append To, Assign, Share), jeweils mit **Zugriffsebene**: Benutzer, Geschäftseinheit, Über-/Untergeordnete Geschäftseinheit, Organisation (ältere Bezeichnungen: Basic, Local, Deep, Global). Privilegien addieren sich über Rollen und Teams. Quelle: Sicherheitsrollen und Besitzmodell-Seiten, Abruf 2026-12-14 (Suchtreffer-Zusammenfassung).
* **Besitz:** Tabellen sind benutzer-/teambesitzt oder organisationsbesitzt (bei Anlage festgelegt, nicht änderbar). Geschäftseinheit bildet die Sicherheitsgrenze; im Matrix-Modell sind Rollen in mehreren Geschäftseinheiten möglich.
* **Spaltensicherheit** (Spaltensicherheitsprofile) ergänzt, ersetzt nicht den Datensatzzugriff.
* **Freigabe** und **Teams** für gezielte Ausnahmen.
* **Durchsetzung auf dem Server in Dataverse**, nicht in der App: Ausblenden von Steuerelementen ist keine Prüfung. Standard „verboten“: Rolle ohne Privileg hat keinen Zugriff.
* Andere Datenquellen (z.B. SharePoint-Listen): Es gelten die Rechte der Quelle; sie sind in der Rechte-Matrix gesondert zu belegen.
* Tests: je Rolle ein Testkonto, Matrix aus dem Rechtemodell durchspielen (nicht nur Oberfläche, auch direkter Zugriff über API/andere App).

**Erkennungsmerkmale für den `drift-checker`:**
1. App oder Flow greift über einen Konnektor mit gemeinsamer/fremder Identität zu (eingebettete Verbindung, Dienstkonto) und umgeht so die Sicherheitsrollen des Aufrufers.
2. Rollenprüfungen als Formel in Bildschirmen, z.B. `User().Email = "..."`, `If(User().FullName ...)`, `Visible`/`DisplayMode` nach Benutzername/E-Mail statt Sicherheitsrolle.
3. Dataverse-Tabellen ohne Sicherheitsrolle oder mit organisationsweitem Lesezugriff für alle Rollen (Privileg Read auf Zugriffsebene Organisation, ohne Begründung in der Matrix).
4. Datenquelle ohne Rechte der Plattform (z.B. Excel-Datei, gemeinsame Tabelle) für Fachdaten.
5. Berechtigung nur durch Ausblenden (`Visible = false`) ohne Entsprechung in einer Rolle.

## 7. Schemaänderungen und Rollback

* **Lösungen:** unmanaged in der Entwicklung, managed in Test und Produktion; eine managed Lösung kann nicht in die Umgebung importiert werden, die die zugehörige unmanaged Lösung enthält. Lösungsversion bei jeder Änderung erhöhen; Export/Import je Umgebung (Pipeline oder `pac solution`).
* **Umgebungsvariablen und Verbindungsreferenzen** je Umgebung setzen, nicht in der Lösung festschreiben.
* **Erweitern vor aufräumen:** Neue Tabellen/Spalten zuerst ergänzen, Apps und Flows umstellen, erst danach alte Elemente entfernen; bestehende Apps und Abläufe nicht brechen. Spaltentyp und Besitztyp einer Tabelle sind nicht frei änderbar: Änderung als neue Spalte plus Datenmigration.
* **Upgrade-Verfahren:** „Upgrade“ (Standard) ersetzt die Vorgängerversion in einem Schritt; „Stage for Upgrade“ hält beide Versionen, bis „Solution Upgrade anwenden“ die alten Komponenten löscht (sinnvoll, wenn Daten vorher migriert werden müssen). Ein liegengebliebenes `_Upgrade`-Paket blockiert neue Upgrades: nicht stehen lassen. Quelle: Upgrade or update a solution, Abruf 2026-12-14 (Suchtreffer).
* **Datenmigration** getrennt skriptbar und wiederholbar; Löschen einer managed Lösung entfernt dessen Tabellen und Daten.
* **Rollback:** Ein „Zurück“-Knopf ist in der geprüften Quelle nicht dokumentiert. Dokumentiert ist: Fehlgeschlagenes Upgrade (`_Upgrade`-Lösung) deinstallieren, im Quellsystem korrigieren, neue Version exportieren und erneut importieren; frühere Lösungsversion aus Git/Export erneut einspielen. Datenänderungen werden dadurch nicht zurückgenommen: Sicherung/Wiederherstellung der Umgebung als Plattformfunktion (Verfügbarkeit, Aufbewahrungsdauer und Grenzen nicht geprüft: unsicher, beim Bau belegen).

## 8. Fallstricke, Beispiele, Prüffragen

**Fallstricke.**
* Delegierung: Filter über nicht delegierbare Funktionen liefern stillschweigend unvollständige Ergebnisse jenseits des Zeilenlimits.
* Besitz von Verbindungen: Läuft eine App/ein Flow mit der Verbindung eines Einzelnen, bricht sie bei Wechsel oder Ausscheiden; Dienstkonto/Dienstprinzipal verwenden.
* Namenskonflikte und mehrere Herausgeber in Lösungen können Upgrade oder Löschen blockieren.
* Eine Lösung, die Komponenten fremder Lösungen enthält, erzeugt Abhängigkeiten.
* Testdaten und echte Daten nie mischen; Umgebungen getrennt halten.

**Beispiel (neutral, erfunden).** Lösung „Aufgabenverwaltung“: Tabelle `Aufgabe` (benutzerbesitzt) in Dataverse; Sicherheitsrollen „Bearbeiter“ (Read/Write auf Benutzerebene) und „Leitung“ (Read auf Geschäftseinheit); Canvas-App nutzt Komponente `cmpTabelle` aus der Bibliothek, Spalten aus Konfigurationstabelle; Testkonto je Rolle.

**Prüffragen für den `technology-expert`.**
1. Reicht ein Canvas- oder Model-driven-Ansatz, und welche Datenmenge wird erwartet (Delegierung)?
2. Welche Lizenz brauchen Entwickler und Nutzer, und passen die Betriebskosten zur Projektklasse?
3. Welche Umgebungen und DLP-Richtlinien gelten, und wer besitzt die Verbindungen?
4. Welche Sicherheitsrollen und Zugriffsebenen bilden die Rechte-Matrix ab?
5. Wie wird gesichert und zurückgerollt?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-03 |
