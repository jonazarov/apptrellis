---
name: tech-power-apps
description: "Fachwissen zu Microsoft Power Apps: Canvas-Apps, Model-driven Apps, Code-Komponenten, Power Fx, Dataverse, Lösungen, Umgebungen; gemeinsame Themen der Power Platform."
status: draft
version: 0.2.0
date: 2026-12-15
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
* **Delegierung:** Wird eine Abfrage nicht an die Datenquelle delegiert, verarbeitet die App nur eine begrenzte Zeilenzahl (laut Dokumentation standardmäßig 500, einstellbar bis 2.000; aktuell prüfen, Quelle: Dokumentation zu Canvas-Apps in Abschnitt 2). Delegierungswarnung (gelbes Dreieck) ernst nehmen; Dataverse hat die breiteste Delegierungsunterstützung.
* Datenmengen, Leistung, begrenzter Gestaltungsspielraum bei Canvas, Abhängigkeit von Lizenzen und Plattformänderungen, Einordnung von Konnektoren in Standard und Premium.

**Lizenzmodell und Kostentreiber** (Beträge und Pläne stehen nicht im Skill; aktuell über die Quellen „Preise und Lizenzbedingungen“ in Abschnitt 2 abrufen):
* Art: Abonnement je Nutzer (unbegrenzt viele Apps) oder nach Verbrauch je aktivem Nutzer und App; Premium-Konnektoren und Dataverse setzen in der Regel eine Premium-Lizenz voraus.
* Kostentreiber: Anzahl der Nutzer, Premium-Konnektoren und Dataverse-Nutzung, Dataverse-Speicherkapazität (Datenbank, Datei, Protokoll), zusätzliche Umgebungen.
* Eignung nach Projektklasse: Klasse H (Betriebskosten nahe null) in der Regel nicht tragbar, weil je Nutzer lizenziert wird; das ist im Plattformvergleich deutlich zu benennen. Ob ein kostenfreier Entwickler-/Testzugang besteht, ist je Mandant über die Lizenzquellen zu prüfen.

## 2. Dokumentation

Quellenverzeichnis. Tagesaktuelle Angaben (Preise, Versionen, Sicherheitshinweise) stehen nicht im Skill, sondern werden über die drei Pflichtzeilen abgerufen und in der Projektdokumentation mit Abrufdatum festgehalten.

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| Preise und Lizenzbedingungen (Preisseite) | aktuelle Preise und Pläne | https://www.microsoft.com/en-us/power-platform/products/power-apps/pricing | 2026-12-14 (automatisierter Abruf 2026-12-15: 403, nicht geprüft) |
| Preise und Lizenzbedingungen (Lizenzierung FAQ) | Lizenzbedingungen, Dataverse-Kapazität, Standard/Premium | https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq | 2026-12-15 |
| Versionen und Unterstützung (Release-Pläne) | Neuerungen, geplante Änderungen, Veralten von Funktionen | https://learn.microsoft.com/en-us/power-platform/release-plan/ | 2026-12-15 |
| Sicherheitshinweise (Security Update Guide) | offene Sicherheitshinweise zu Microsoft-Produkten | https://msrc.microsoft.com/update-guide | 2026-12-15 |
| Sicherheitshinweise (Power-Platform-Sicherheit) | Sicherheitsüberblick und -einstellungen der Plattform | https://learn.microsoft.com/en-us/power-platform/admin/security/ | 2026-12-15 |
| Power Apps (Einstieg) | Überblick, Einstieg | https://learn.microsoft.com/en-us/power-apps/ | 2026-12-14 |
| Canvas-Apps | Aufbau, Delegierung, Datenquellen | https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/ | 2026-12-14 |
| Model-driven Apps | Aufbau, Formulare, Ansichten, Sitemap | https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/ | 2026-12-14 |
| Komponentenbibliothek | wiederverwendbare Canvas-Komponenten | https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/component-library | 2026-12-14 |
| Code-Komponenten (Component Framework) | eigene Steuerelemente | https://learn.microsoft.com/en-us/power-apps/developer/component-framework/overview | 2026-12-14 |
| Power Fx | Formelsprache | https://learn.microsoft.com/en-us/power-platform/power-fx/overview | 2026-12-14 |
| ALM und Lösungen | Umgebungen, Lösungen, Bereitstellung | https://learn.microsoft.com/en-us/power-platform/alm/ | 2026-12-14 |
| Lösung aktualisieren oder upgraden | Upgrade-Verfahren, Rollback | https://learn.microsoft.com/en-us/power-apps/maker/data-platform/update-solutions | 2026-12-14 |
| Power Platform CLI | `pac`-Befehle, Lösungen entpacken/packen | https://learn.microsoft.com/en-us/power-platform/developer/cli/introduction | 2026-12-14 |
| Dataverse-Sicherheit (Besitzmodell) | Besitz, Geschäftseinheiten, Zugriffsebenen | https://learn.microsoft.com/en-us/power-platform/admin/wp-security-cds | 2026-12-14 |
| Sicherheitsrollen und Privilegien | Privilegien je Tabelle | https://learn.microsoft.com/en-us/power-platform/admin/security-roles-privileges | 2026-12-14 |
| Umgebungsvariablen | Konfiguration je Umgebung | https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables | 2026-12-14 |
| Test Engine und Playwright-Beispiele | Testwerkzeuge für Canvas-Apps | https://learn.microsoft.com/en-us/power-platform/test-engine/overview | 2026-12-14 |

## 3. Zugangsprüfung

Zu Beginn abfragen (nie die Werte festhalten):
* Zugang zu einer Power-Platform-Umgebung: Entwicklungs-, Test-, Produktionsumgebung vorhanden? Nur in der Entwicklungsumgebung prototypisieren.
* Lizenz des Entwicklers und der Nutzer (Lizenzquellen in Abschnitt 2); Rechte (Maker, Umgebungsrolle, z.B. Environment Maker, Systemanpassung).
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
  * Test Engine gilt laut Microsoft als veraltet; Microsoft verweist auf die Playwright-Beispiele der Power Platform (TypeScript, Standard-Playwright-Runner). Aktuellen Stand über die Quelle „Test Engine“ in Abschnitt 2 und die Release-Pläne prüfen.
  * Test Studio für Canvas-Apps: Verfügbarkeit beim Bau über Abschnitt 2 prüfen.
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
* Sicherheitsrolle = Menge von Privilegien je Tabelle (Create, Read, Write, Delete, Append, Append To, Assign, Share), jeweils mit **Zugriffsebene**: Benutzer, Geschäftseinheit, Über-/Untergeordnete Geschäftseinheit, Organisation (ältere Bezeichnungen: Basic, Local, Deep, Global). Privilegien addieren sich über Rollen und Teams. Quelle: Sicherheitsrollen und Besitzmodell-Seiten (Abschnitt 2).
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
* **Upgrade-Verfahren:** „Upgrade“ (Standard) ersetzt die Vorgängerversion in einem Schritt; „Stage for Upgrade“ hält beide Versionen, bis „Solution Upgrade anwenden“ die alten Komponenten löscht (sinnvoll, wenn Daten vorher migriert werden müssen). Ein liegengebliebenes `_Upgrade`-Paket blockiert neue Upgrades: nicht stehen lassen. Quelle: „Lösung aktualisieren oder upgraden“ (Abschnitt 2).
* **Datenmigration** getrennt skriptbar und wiederholbar; Löschen einer managed Lösung entfernt dessen Tabellen und Daten.
* **Rollback:** Ein „Zurück“-Knopf ist in der geprüften Quelle nicht dokumentiert. Dokumentiert ist: Fehlgeschlagenes Upgrade (`_Upgrade`-Lösung) deinstallieren, im Quellsystem korrigieren, neue Version exportieren und erneut importieren; frühere Lösungsversion aus Git/Export erneut einspielen. Datenänderungen werden dadurch nicht zurückgenommen: Sicherung/Wiederherstellung der Umgebung als Plattformfunktion (Verfügbarkeit, Aufbewahrungsdauer und Grenzen beim Bau über Abschnitt 2 belegen).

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
2. Welche Lizenzart brauchen Entwickler und Nutzer (aktuell über Abschnitt 2 abrufen), und passen die Betriebskosten zur Projektklasse?
3. Welche Umgebungen und DLP-Richtlinien gelten, und wer besitzt die Verbindungen?
4. Welche Sicherheitsrollen und Zugriffsebenen bilden die Rechte-Matrix ab?
5. Wie wird gesichert und zurückgerollt?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-03 |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
