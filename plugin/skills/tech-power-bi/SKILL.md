---
name: tech-power-bi
description: "Fachwissen zu Microsoft Power BI: semantische Modelle, Berichte, Dashboards, Kennzahlen, DAX, Zeilenebenensicherheit (RLS), Workspaces. Nicht für Erfassung (tech-power-apps) oder Datenbewegung (tech-power-automate)."
status: draft
version: 0.2.0
date: 2026-12-15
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

**Einsatz.** Auswertung und Visualisierung; Self-Service und verwaltete Berichte; Einbettung in andere Anwendungen (Power BI Embedded, Quelle „Einbettung“ in Abschnitt 2).

**Speichermodi.** Import (Daten im Modell, geplante Aktualisierung), DirectQuery (Abfrage zur Laufzeit an die Quelle), Direct Lake (liest aus OneLake, benötigt Fabric-Kapazität). Verbundmodelle (Composite Models) mischen Modi. Welcher Modus mit welcher Lizenz läuft, steht in den Lizenzquellen (Abschnitt 2).

**Grenzen.** Aktualisierungshäufigkeit und Modellgröße abhängig von Lizenz/Kapazität (aktuelle Werte über Abschnitt 2); Datenschutz bei Weitergabe (Export, Freigabe); kein Erfassungswerkzeug; Aufwand der Modellierung (Sternschema, DAX).

**Lizenzmodell und Kostentreiber** (Beträge und Pläne stehen nicht im Skill; aktuell über die Quellen „Preise und Lizenzbedingungen“ in Abschnitt 2 abrufen):
* Art: kostenlose Nutzung zum Erstellen (ohne Teilen), Abonnement je Nutzer (Pro, Premium je Nutzer) und Kapazität (Fabric), bei der Betrachter je nach Kapazitätsgröße nur eine kostenlose Lizenz brauchen, Ersteller aber weiter eine Nutzerlizenz. Power BI Desktop ist als Werkzeug kostenlos (aktuell prüfen).
* Kostentreiber: Anzahl der Ersteller und Betrachter, sobald Berichte geteilt werden; Kapazität für große Modelle, Direct Lake oder viele Betrachter; Gateway-Betrieb für lokale Quellen.
* Eignung nach Projektklasse: Klasse H: Betriebskosten nicht nahe null, sobald Berichte geteilt werden; Kosten und Freigabemöglichkeiten kritisch prüfen; ein lokaler Einzelnutzer-Bericht in Desktop ohne Teilen ist ohne Lizenzkosten möglich.

## 2. Dokumentation

Quellenverzeichnis. Tagesaktuelle Angaben (Preise, Kapazitätsstufen, Versionen, Sicherheitshinweise) stehen nicht im Skill, sondern werden über die Pflichtzeilen abgerufen und in der Projektdokumentation mit Abrufdatum festgehalten. Fabric- und Power-BI-Seiten sind teilweise umgezogen: Adressen beim Bau prüfen.

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| Preise und Lizenzbedingungen (Preisseite) | aktuelle Preise der Pläne und Kapazitäten | https://www.microsoft.com/en-us/microsoft-fabric/features/power-bi | 2026-12-14 (automatisierter Abruf 2026-12-15: 403, nicht geprüft) |
| Preise und Lizenzbedingungen (Lizenzarten) | was welche Lizenzart erlaubt | https://learn.microsoft.com/en-us/power-bi/fundamentals/service-features-license-type | 2026-12-14 |
| Preise und Lizenzbedingungen (Fabric-Lizenzen) | Kapazitäten, Betrachter- und Erstellerlizenz | https://learn.microsoft.com/en-us/fabric/enterprise/licenses | 2026-12-15 |
| Versionen und Unterstützung (Desktop-Updates) | aktuelle Desktop-Version, Neuerungen | https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-latest-update | 2026-12-15 |
| Versionen und Unterstützung (Archiv) | frühere Desktop-Updates | https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-latest-update-archive | 2026-12-15 |
| Sicherheitshinweise (Security Update Guide) | offene Sicherheitshinweise zu Microsoft-Produkten | https://msrc.microsoft.com/update-guide | 2026-12-15 |
| Sicherheitshinweise (Sicherheits-Whitepaper) | Sicherheitsarchitektur des Dienstes | https://learn.microsoft.com/en-us/power-bi/guidance/whitepaper-powerbi-security | 2026-12-15 |
| Power BI (Einstieg) | Überblick | https://learn.microsoft.com/en-us/power-bi/ | 2026-12-14 |
| Entwicklerdokumentation | APIs, Entwicklung | https://learn.microsoft.com/en-us/power-bi/developer/ | 2026-12-14 |
| Einbettung | Embedded-Szenarien | https://learn.microsoft.com/en-us/power-bi/developer/embedded/ | 2026-12-14 |
| Power BI Projects (PBIP) | textbasierte Projektdateien, Git | https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview | 2026-12-14 |
| Zeilenebenensicherheit (RLS), Fabric | Rollen, Wirkungsbereich | https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security | 2026-12-14 |
| RLS (Power BI Enterprise) | ältere Adresse derselben Themen | https://learn.microsoft.com/en-us/power-bi/enterprise/service-admin-rls | 2026-12-14 |
| Rollen in Arbeitsbereichen | Workspace-Rollen | https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-roles-new-workspaces | 2026-12-14 |
| Berichtsvorlagen | `.pbit`-Vorlagen | https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-templates | 2026-12-14 |
| Leitfäden (Modellierung, Leistung) | Sternschema, Leistung | https://learn.microsoft.com/en-us/power-bi/guidance/ | 2026-12-14 |
| Bereitstellungspipelines | Stufen, Regeln, Voraussetzungen | https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines | 2026-12-14 |
| Speichermodus von Tabellen | Import, DirectQuery, Direct Lake | https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-storage-mode | 2026-12-14 |

## 3. Zugangsprüfung

Zu Beginn abfragen (nie die Werte festhalten):
* Lizenz des Entwicklers und der Betrachter (Lizenzquellen in Abschnitt 2); Power BI Desktop verfügbar?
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
* **Versionsverwaltung:** Power BI Projects (PBIP): textbasierte Projektdateien (Modell als TMDL, Bericht im PBIR-Format), Git-tauglich. Reifegrad einzelner Teile (allgemein verfügbar oder Vorschau) aktuell über die Projects-Seite und die Desktop-Updates (Abschnitt 2) prüfen. Beim Bearbeiten im Service werden Berichte ins PBIR-Format konvertiert (Projects-Seite).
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
* **Wirkungsbereich** (laut Dokumentation, aktuell prüfen; Quellen: RLS-Seiten und Rollen-Seite in Abschnitt 2): RLS schränkt nur Nutzer mit der Betrachterrolle (Viewer) ein. Admin, Member und Contributor haben Bearbeitungsrecht am semantischen Modell, RLS gilt für sie nicht. Build-Berechtigung für Betrachter ändert daran nichts (RLS gilt dann weiter); höhere Berechtigungen als Build zeigen alle Daten. Empfehlung der Dokumentation: Nutzer, die gefiltert werden müssen, als Viewer ohne Build; Verteilung über eine Power-BI-App erzwingt RLS für Konsumenten mit Nur-Lese-Recht. Verhalten bei Export, Analyse in Excel, Einbettung und Direktzugriff auf das Modell ist beim Bau mit Quelle festzuhalten.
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
* **Bereitstellungspipelines** (Entwicklung, Test, Produktion): setzen einen Workspace mit passender Lizenz bzw. Kapazität voraus (Voraussetzungen aktuell über die Pipelines-Seite in Abschnitt 2 prüfen); Parameter- und Datenquellenregeln je Stufe; bei Direct Lake sind Datenquellenregeln nicht unterstützt (Parameterregeln verwenden).
* **Versionsverwaltung:** PBIP in Git; Änderung per Pull Request.
* **Rollback:** frühere Version aus der Versionsverwaltung wiederherstellen und veröffentlichen bzw. Vorgängerversion über Pipeline zurückspielen; Berichte, die auf das Modell zeigen, bleiben lauffähig, wenn das Modell rückwärtsverträglich war.
* **Grenzen** (Versionsverlauf im Service, Wiederherstellung gelöschter Elemente, Aufbewahrung): beim Bau über Abschnitt 2 belegen.

## 8. Fallstricke, Beispiele, Prüffragen

**Fallstricke.**
* RLS und Workspace-Rollen: Bearbeiter sehen alle Daten (Abschnitt 6); Export kann Zeilen umgehen, wenn Rechte zu weit sind.
* Aktualisierungsfehler (abgelaufene Anmeldeinformationen, Quelle nicht erreichbar, Gateway offline).
* Gateway: lokale Quellen brauchen ein Gateway mit gepflegtem Betrieb.
* Berichte im Service bearbeitet konvertieren ins PBIR-Format (Versionsverwaltung beachten).
* Lizenz- und Kapazitätsstufen ändern sich; Dokumentation kann zwischen Power-BI- und Fabric-Bereich umziehen: Adressen in Abschnitt 2 prüfen.

**Beispiel (neutral, erfunden).** Zentrales Modell „Aufgaben“ mit Tabelle `Aufgabe`, Dimension `Bereich`, Measure `Offene Aufgaben`; RLS-Rolle „Bereich“ filtert `Bereich[Name]` auf Benutzer-Zuordnung; Bericht „Übersicht“ ist ein dünner Bericht mit dem Projektthema; Nutzer sind Viewer, Entwickler Contributor.

**Prüffragen für den `technology-expert`.**
1. Wer erstellt, wer betrachtet, und welche Lizenzarten sind nötig (aktuell über Abschnitt 2)?
2. Welcher Speichermodus passt, und ist dafür Kapazität nötig?
3. Wie sehen RLS-Rollen aus, und sind die Nutzer Viewer?
4. Gibt es Export-/Weitergabebeschränkungen, und wer legt sie fest?
5. Wie läuft die Versionsverwaltung und Bereitstellung (Pipeline, PBIP)?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-05 |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
