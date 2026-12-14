---
name: tech-power-bi
description: Fachwissen zu Microsoft Power BI (semantische Modelle, Berichte, Dashboards, Power BI Service, Einbettung, DAX, Zeilenebenensicherheit RLS, Workspaces, Power BI Projects, Bereitstellungspipelines). Laden bei Plattformvergleich, Prototyp, Entwicklung, Test, Entwurf von Bausteinen (zentrales Modell, Themen, Vorlagen) oder Rechtemodell (RLS) für Auswertung, Kennzahlen, Dashboards und Berichte. Nicht für Erfassung (tech-power-apps) oder Datenbewegung (tech-power-automate).
status: draft
version: 0.1.0
date: 2026-12-14
---
<!-- spec: SKL-05 -->

# Microsoft Power BI

Power BI (semantische Modelle, Berichte, Dashboards, Power BI Service, Einbettung) für Auswertungen und Berichte. Power BI ist lesend und auswertend: Baustein- und Rechtemodell beziehen sich auf Modell und Berichte, nicht auf Erfassungsformulare. Fabric-Themen werden nur berührt, soweit sie Power BI betreffen (Pipelines, Kapazität).

Abgrenzung:
* `tech-power-apps`: Erfassung und Bearbeitung, nicht Auswertung; Plattformthemen (Umgebungen, Lösungen, DLP) dort. Power BI hat eigene Konzepte: Workspace, Bereitstellungspipeline.
* `tech-power-automate`: Datenbewegung und Benachrichtigung.
* `tech-python`/`tech-react`: selbst gebaute Auswertungen.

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

**Einsatz.** Auswertung und Visualisierung; Self-Service und verwaltete Berichte; Einbettung in andere Anwendungen (Power BI Embedded, https://learn.microsoft.com/en-us/power-bi/developer/embedded/).

**Speichermodi.** Import (Daten im Modell, geplante Aktualisierung), DirectQuery (Abfrage zur Laufzeit an die Quelle), Direct Lake (liest aus OneLake, benötigt Fabric-Kapazität). Nach der Fabric-Dokumentation laufen Import und DirectQuery mit jeder Fabric- oder Power-BI-Lizenz, Direct Lake nur mit Fabric-Kapazität (Quelle: https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-overview und Lizenzseite, Suchtreffer-Zusammenfassung, Abruf 2026-12-14). Verbundmodelle (Composite Models) mischen Modi.

**Grenzen.** Aktualisierungshäufigkeit und Modellgröße abhängig von Lizenz/Kapazität; Datenschutz bei Weitergabe (Export, Freigabe); kein Erfassungswerkzeug; Aufwand der Modellierung (Sternschema, DAX).

**Lizenzmodell und Kosten** (USD-Listenpreise, jährliche Zahlung, Stand 2026-12-14, Suchtreffer-Zusammenfassung der Microsoft-Seiten; regional abweichend; Preise vor Verwendung an der Preisseite prüfen):
* **Free:** Berichte erstellen und in „Mein Arbeitsbereich“ ansehen; kein Teilen mit anderen.
* **Pro:** etwa 14 USD je Nutzer und Monat (Preisänderung wirksam seit 2025-04-01 laut Fabric-Community-Blog; Altverträge behalten Preis bis zur Verlängerung); Voraussetzung zum Teilen/Zusammenarbeiten.
* **Premium je Nutzer (PPU):** etwa 24 USD je Nutzer und Monat; größere Modelle, häufigere Aktualisierung.
* **Kapazität** (Fabric F-SKU; Power-BI-Premium-Kapazitäts-SKUs werden laut Microsoft ausgemustert): Betrachter brauchen bei großer Kapazität (ab F64) nur Free-Lizenz mit Betrachterrolle; Ersteller brauchen weiter Pro oder PPU. Kapazität wird separat berechnet (Preis hier nicht geprüft: unsicher). Quelle: https://learn.microsoft.com/en-us/fabric/enterprise/licenses und https://learn.microsoft.com/en-us/power-bi/fundamentals/service-features-license-type.
* Power BI Desktop ist kostenlos (Annahme aus Herstellerangaben; Quelle in Suchtreffer nicht im Einzelnen geprüft: unsicher).
* Eignung nach Projektklasse: Klasse H: Betriebskosten nicht nahe null, sobald Berichte geteilt werden (Pro je Ersteller und Betrachter oder Kapazität); Kosten und Freigabemöglichkeiten kritisch prüfen; ein lokaler Einzelnutzer-Bericht in Desktop ohne Teilen ist kostenlos möglich.

## 2. Dokumentation

| Quelle | Link | Abrufdatum |
|---|---|---|
| Power BI (Einstieg) | https://learn.microsoft.com/en-us/power-bi/ | 2026-12-14 |
| Entwicklerdokumentation | https://learn.microsoft.com/en-us/power-bi/developer/ | 2026-12-14 |
| Einbettung | https://learn.microsoft.com/en-us/power-bi/developer/embedded/ | 2026-12-14 |
| Power BI Projects (PBIP) | https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview | 2026-12-14 |
| Zeilenebenensicherheit (RLS) im Fabric-Bereich | https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security | 2026-12-14 |
| RLS (Power BI Enterprise) | https://learn.microsoft.com/en-us/power-bi/enterprise/service-admin-rls | 2026-12-14 |
| Rollen in Arbeitsbereichen | https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-roles-new-workspaces | 2026-12-14 |
| Berichtsvorlagen | https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-templates | 2026-12-14 |
| Lizenzarten | https://learn.microsoft.com/en-us/power-bi/fundamentals/service-features-license-type | 2026-12-14 |
| Leitfäden (Modellierung, Leistung) | https://learn.microsoft.com/en-us/power-bi/guidance/ | 2026-12-14 |
| Bereitstellungspipelines | https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines | 2026-12-14 |
| Speichermodus von Tabellen | https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-storage-mode | 2026-12-14 |
| Preise | https://www.microsoft.com/en-us/microsoft-fabric/features/power-bi | 2026-12-14 |

Stand: Dokumentation laufend aktualisiert (monatliche Desktop-Updates, Archiv https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-latest-update-archive); maßgeblich ist der Abrufstand 2026-12-14. Fabric- und Power-BI-Seiten sind teilweise umgezogen: Adressen beim Bau prüfen.

## 3. Zugangsprüfung

Zu Beginn abfragen (nie die Werte festhalten):
* Lizenz des Entwicklers und der Betrachter (Abschnitt 1); Power BI Desktop verfügbar?
* Workspace und die eigene Rolle darin (Admin, Member, Contributor, Viewer); ist der Workspace einer Kapazität zugeordnet (für Pipelines, Direct Lake)?
* Zugriff auf die Datenquellen; für lokale Quellen Datengateway.
* Mandanteneinstellungen: Freigabe, Export, Weitergabe außerhalb, Einbettung (ggf. nur der Mandantenadministrator).
* Zugangsdaten der Datenquellen nicht in Berichten oder im Skill; Anmeldeinformationen im Service je Datenquelle, bevorzugt Identität des Betrachters/Dienstkonto mit minimalen Rechten.
* Wem gehört der Zugang (privat oder Organisation)? Im Projekt festhalten (`project-profile.md`).
* Bei fehlendem Zugang: melden, nicht ausweichen.

Stand: Die Prüfung der Werkzeuge zu Power Platform bzw. Power BI steht noch aus (KI-Umsetzung 9 Nr. 5).

## 4. Prototyp, Entwicklung, Test

* **Entwicklung in Power BI Desktop mit Testdaten**; Prototyp nie mit echten Daten.
* **Modellierung:** Sternschema (Faktentabellen, Dimensionen), eindeutige Beziehungen, ausgeblendete technische Spalten; Kennzahlen als DAX-Measures im Modell, nicht als berechnete Spalten, wo ein Measure genügt.
* **Leistung:** Leistungsanalyse in Desktop, Modellgröße klein halten (nur nötige Spalten), Aggregationen; Leitfäden unter „guidance“.
* **Versionsverwaltung:** Power BI Projects (PBIP): textbasierte Projektdateien (Modell als TMDL, Bericht im PBIR-Format), Git-tauglich. Nach den aktuellen englischen Seiten sind PBIP, PBIR und die TMDL-Ansicht in Desktop allgemein verfügbar; TMDL-Ansicht im Web und das Erkennen externer Änderungen in Desktop sind Vorschau. Lokalisierte Seiten nennen teils noch Vorschau (veraltet). Beim Bearbeiten im Service werden Berichte ins PBIR-Format konvertiert (Quelle: Projects-Seiten, Suchtreffer, Abruf 2026-12-14; Git-Integration selbst nicht gesondert bestätigt: unsicher).
* **Test:**
  * Kennzahlen gegen bekannte Werte (Stichprobe in Testdaten, Abgleich mit Quellsumme).
  * Rechte mit Testkonten: „Als Rolle anzeigen“ in Desktop/Service und Anmeldung als echter Betrachter (wenn „Als Rolle testen“ nicht unterstützt wird, z.B. DirectQuery mit SSO).
  * Oberflächenprüfung (Screenshot, Berichtsseiten) im Browser.
* **Prototyp gegenüber Entwicklung:** Prototyp: Desktop-Datei mit Testdaten, kein Veröffentlichen; Entwicklung: PBIP in Git, Pipeline-Stufen, Tests, RLS-Test.

## 5. Bausteine

**Umsetzung.**
* **Zentrales semantisches Modell** mit gemeinsamen Kennzahlen; Berichte sind „dünne“ Berichte auf diesem veröffentlichten Modell (Live-Verbindung bzw. Direktverbindung), definieren keine eigenen Kennzahlen.
* **Berichtsvorlagen** (`.pbit`) mit Seitenaufbau und Standard-Visuals.
* **Design-Grundlage** als Themendatei (JSON) mit Farben, Schriften, Standardformatierung.
* **Visual-Gruppen und Lesezeichen** als Muster; Seiten und Visuals bilden sich aus Modellfeldern, nicht aus eigener Logik.
* **Konfiguration je Modul:** welche Felder/Kennzahlen ein Bericht nutzt, kommt aus dem Modell.

**Erkennungsmerkmale für den `drift-checker`** (in PBIP-Dateien prüfbar):
1. Kennzahlen/Berechnungen im Bericht statt im gemeinsamen Modell: Measures in der Berichtsebene (`reportExtensions.json`/Berichtsmeasures) bzw. ein Bericht mit eigenem eingebetteten Modell statt Verweis auf das zentrale Modell (`definition.pbir` ohne `byConnection`/`byPath` zum gemeinsamen Modell).
2. Mehrere Kopien desselben Modells (gleiche Tabellen-/Measure-Definitionen in mehreren `.SemanticModel`-Ordnern).
3. Farben/Schriften je Visual statt Thema: Literale (`"color": "#..."`, `fontFamily`) in Visual-Definitionen (`visual.json`), nicht aus dem Thema.
4. Bericht ohne Bezug zu Vorlage/Thema (kein Themenverweis in `report.json`/`themeCollection`).
5. Visuals mit eigener Formatierung (viele `objects`-Überschreibungen) statt Standardformatierung.

## 6. Rechtemodell

**Umsetzung: Zugriffsschicht = Datenebene.**
* **Zeilenebenensicherheit (RLS)** im semantischen Modell: Rollen mit DAX-Filterausdrücken; dynamisch über Benutzeridentität (`USERPRINCIPALNAME()`/Zuordnungstabelle). Ggf. Objektebenensicherheit (OLS).
* **Workspace-Rollen** und Freigabe von Apps/Berichten: bestimmen, wer was sieht oder bearbeitet.
* **Belegter Wirkungsbereich** (Quelle: https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security und Rollen-Seite, Suchtreffer-Zusammenfassung, Abruf 2026-12-14): RLS schränkt nur Nutzer mit der Betrachterrolle (Viewer) ein. Admin, Member und Contributor haben Bearbeitungsrecht am semantischen Modell, RLS gilt für sie nicht. Build-Berechtigung für Betrachter ändert daran nichts (RLS gilt dann weiter); höhere Berechtigungen als Build zeigen alle Daten. Empfehlung der Dokumentation: Nutzer, die gefiltert werden müssen, als Viewer ohne Build; Verteilung über eine Power-BI-App erzwingt RLS für Konsumenten mit Nur-Lese-Recht. Verhalten bei Export, Analyse in Excel, Einbettung und Direktzugriff auf das Modell ist beim Bau mit Quelle festzuhalten (hier nicht geprüft: unsicher).
* Standard „verboten“: Modell mit sensiblen Daten bekommt mindestens eine RLS-Rolle; nicht zugeordnete Nutzer sehen nichts.
* Tests: je Rolle Testkonto, Matrix durchspielen, auch Export.

**Erkennungsmerkmale für den `drift-checker`:**
1. Semantisches Modell mit sensiblen Daten ohne RLS-Rolle (kein `role` in `definition/roles/` der TMDL-Dateien/`model.bim`).
2. Berechtigung nur durch Ausblenden von Seiten/Visuals (`hidden`, ausgeblendete Seite) ohne RLS-Filter dahinter.
3. Nutzer mit Workspace-Rolle jenseits Betrachter (Admin/Member/Contributor), die den Berichtsnutzern entsprechen und damit RLS umgehen.
4. Berichte, die auf die Datenquelle mit gemeinsamen Zugangsdaten zugreifen (gespeicherte Anmeldeinformationen eines Einzelnen/Dienstkontos) und so die Rechte der Quelle umgehen.
5. Export- und Weitergabe-Einstellungen offen (Export zugelassen, „Freigeben außerhalb der Organisation“, Veröffentlichen im Web) ohne Begründung im Rechtemodell.

## 7. Schemaänderungen und Rollback

* **Änderungen am semantischen Modell** (Spalten, Kennzahlen, Beziehungen) rückwärtsverträglich: neue Elemente ergänzen, alte erst nach Umstellung aller Berichte entfernen; Umbenennen als Ergänzen plus später Entfernen; Änderungsfolgen für abhängige Berichte prüfen (Lineage-Ansicht, Auswirkungsanalyse).
* **Bereitstellungspipelines** (Entwicklung, Test, Produktion): nach der Fabric-Dokumentation nicht in Pro-Workspaces, wohl in PPU- und Fabric-Kapazitäts-Workspaces (Quelle: Lizenz-Vergleich, Suchtreffer, Abruf 2026-12-14); Parameter- und Datenquellenregeln je Stufe; bei Direct Lake sind Datenquellenregeln nicht unterstützt (Parameterregeln verwenden).
* **Versionsverwaltung:** PBIP in Git; Änderung per Pull Request.
* **Rollback:** frühere Version aus der Versionsverwaltung wiederherstellen und veröffentlichen bzw. Vorgängerversion über Pipeline zurückspielen; Berichte, die auf das Modell zeigen, bleiben lauffähig, wenn das Modell rückwärtsverträglich war.
* **Grenzen** (Versionsverlauf im Service, Wiederherstellung gelöschter Elemente, Aufbewahrung): nicht geprüft, mit Datum und Quelle beim Bau belegen: unsicher.

## 8. Fallstricke, Beispiele, Prüffragen

**Fallstricke.**
* RLS und Workspace-Rollen: Bearbeiter sehen alle Daten (Abschnitt 6); Export kann Zeilen umgehen, wenn Rechte zu weit sind.
* Aktualisierungsfehler (abgelaufene Anmeldeinformationen, Quelle nicht erreichbar, Gateway offline).
* Gateway: lokale Quellen brauchen ein Gateway mit gepflegtem Betrieb.
* Berichte im Service bearbeitet konvertieren ins PBIR-Format (Versionsverwaltung beachten).
* Preisangaben und Kapazitäts-SKUs ändern sich; Dokumentation kann zwischen Power-BI- und Fabric-Bereich umziehen.

**Beispiel (neutral, erfunden).** Zentrales Modell „Aufgaben“ mit Tabelle `Aufgabe`, Dimension `Bereich`, Measure `Offene Aufgaben`; RLS-Rolle „Bereich“ filtert `Bereich[Name]` auf Benutzer-Zuordnung; Bericht „Übersicht“ ist ein dünner Bericht mit dem Projektthema; Nutzer sind Viewer, Entwickler Contributor.

**Prüffragen für den `technology-expert`.**
1. Wer erstellt, wer betrachtet, und welche Lizenzen sind nötig?
2. Welcher Speichermodus passt, und ist dafür Kapazität nötig?
3. Wie sehen RLS-Rollen aus, und sind die Nutzer Viewer?
4. Gibt es Export-/Weitergabebeschränkungen, und wer legt sie fest?
5. Wie läuft die Versionsverwaltung und Bereitstellung (Pipeline, PBIP)?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-05 |
