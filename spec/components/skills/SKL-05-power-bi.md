---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-05 Technologie-Skill Microsoft Power BI

Ziel in `plugin/`: `skills/tech-power-bi/SKILL.md` (Skill-Name `tech-power-bi`).

## Zweck

Fachwissen zu Microsoft Power BI (semantische Modelle, Berichte, Dashboards, Power BI Service, Einbettung) für Auswertungen und Berichte.

## Quellen

* KI-Umsetzung: 3.5, 3.5.1 (Eintrag Microsoft Power BI). Konzept: Baustein-Katalog, Rechtemodell, Phase 2.
* TPL-09 (Name `tech-power-bi`), AGT-06, CMD-15, SKL-03.

## Auslöser und Voraussetzungen

* Übergabe, wenn Auswertung, Kennzahlen, Dashboards oder Berichte als Power BI umgesetzt werden sollen.
* Frontmatter `description`: Power BI, Bericht, semantisches Modell, DAX, RLS, Workspace; steuert das Laden.
* Abgrenzung: `tech-power-apps` (Erfassung und Bearbeitung, nicht Auswertung), `tech-power-automate` (Datenbewegung, Benachrichtigung), `tech-python`/`tech-react` (selbst gebaute Auswertungen). Plattformthemen (Umgebungen, Lösungen) siehe SKL-03; Power BI hat eigene Konzepte (Workspace, Deployment-Pipeline).

## Eingaben

* Pflichtlektüre beim Bau: TPL-09, KI-Umsetzung 3.5/3.5.1, diese Spezifikation. Nachschlagen: offizielle Dokumentation.

## Zu behandelnde Themen je Inhaltspunkt

1. **Einsatzgebiet.** Auswertung und Visualisierung, Self-Service und verwaltete Berichte, Import-, DirectQuery- und Direct-Lake-Modus (soweit zutreffend), Einbettung in andere Anwendungen; Grenzen (Aktualisierungshäufigkeit, Modellgröße, Datenschutz bei Weitergabe, kein Erfassungswerkzeug). Art des Lizenzmodells (Abonnement je Nutzer, Kapazität, kostenlose Nutzung und deren Grenzen) und Kostentreiber, ohne Beträge und Kapazitätsstufen; Eignung nach Projektklasse (H: Kosten und Freigabemöglichkeiten kritisch prüfen).
2. **Dokumentation.** Einstieg, Entwickler- und Einbettungsdokumentation, Sicherheit (RLS), Power BI Projects, Bereitstellungspipelines, Leitfäden zu Modellierung und Leistung; als Quellenverzeichnis (Quelle, Beantwortet, Link, Abrufdatum) mit Pflichtzeilen für Preise und Lizenzbedingungen, Versionen und Unterstützung (Desktop-Updates) und Sicherheitshinweise.
3. **Zugangsprüfung.** Lizenz des Entwicklers und der Betrachter, Workspace und dessen Rolle, Zugriff auf die Datenquellen (Gateway bei lokalen Quellen), Zugriffsrechte im Mandanten (Freigabe, Export-Einstellungen), Power BI Desktop; Zugang gehört privat oder der Organisation; Zugangsdaten nie im Skill. Werkzeuge zu Power Platform bzw. Power BI sind noch nicht geprüft (KI-Umsetzung 9 Nr. 5).
4. **Prototyp, Entwicklung, Test.** Entwicklung in Power BI Desktop mit Testdaten, Modellierung (Sternschema), DAX-Kennzahlen, Leistungsanalyse, Versionsverwaltung über Power BI Projects (textbasierte Projektdateien, Git), Test: Kennzahlen gegen bekannte Werte, Test der Rechte mit Testkonten, Oberflächenprüfung (Screenshot, Berichtsseiten); Prototyp nie mit echten Daten.
5. **Bausteine.** Wiederverwendbare Elemente: zentrales semantisches Modell mit gemeinsamen Kennzahlen (Berichte als „dünne“ Berichte darauf), Berichtsvorlagen, Design-Grundlage als Themendatei, Visual-Gruppen/Lesezeichen als Muster, Konfiguration je Modul (Seiten/Visuals aus Modell, nicht eigene Logik). Erkennungsmerkmale für den `drift-checker`: Kennzahlen/Berechnungen im Bericht statt im gemeinsamen Modell; mehrere Kopien desselben Modells; Farben/Schriften je Visual statt Thema; Bericht ohne Bezug zu Vorlage/Thema; Visuals mit eigener Formatierung statt Standardformatierung.
6. **Rechtemodell.** Zugriffsschicht = Datenebene: Zeilenebenensicherheit (RLS) im semantischen Modell (Rollen, Filterausdrücke; dynamisch über Benutzeridentität), ggf. Objektebenensicherheit; Workspace-Rollen und Freigabe von Apps/Berichten. Zu belegen: Wirkungsbereich von RLS (gilt laut Dokumentation nicht für Rollen mit Schreibrechten im Workspace; beim Bau prüfen und mit Quelle festhalten), Verhalten bei Export, Analyse in Excel, Einbettung, Direktzugriff auf das Modell. Erkennungsmerkmale für den `drift-checker`: Modell mit sensiblen Daten ohne RLS-Rolle; Berechtigung nur durch Ausblenden von Seiten/Visuals; Nutzer mit Workspace-Rolle jenseits Betrachter; Berichte, die auf die Datenquelle mit gemeinsamen Zugangsdaten zugreifen und so die Rechte der Quelle umgehen; Export- und Weitergabe-Einstellungen offen.
7. **Schemaänderungen und Rollback.** Änderungen am semantischen Modell (Spalten, Kennzahlen, Beziehungen) rückwärtsverträglich: neue Elemente ergänzen, alte erst nach Umstellung der Berichte entfernen; Änderungsfolgen für abhängige Berichte prüfen; Bereitstellungspipelines (Entwicklung/Test/Produktion) und Versionsverwaltung; Rollback durch Wiederherstellung des früheren Stands aus der Versionsverwaltung bzw. Veröffentlichung der Vorgängerversion; Grenzen über das Quellenverzeichnis belegen.

Kann-Abschnitte: Fallstricke (RLS und Export, Aktualisierungsfehler, Gateway), neutrale Beispiele, Prüffragen.

## Offizielle Dokumentation (Einstiegs-URLs)

Einstiegs-URLs für das Quellenverzeichnis, geprüft am 2026-12-14 (HTTP-Abruf erfolgreich, Inhalt nicht im Einzelnen geprüft); Pflichtquellen für Preise, Versionen und Sicherheitshinweise kommen hinzu, geprüft 2026-12-15:

* https://learn.microsoft.com/en-us/power-bi/ (Einstieg)
* https://learn.microsoft.com/en-us/power-bi/developer/ (Entwickler)
* https://learn.microsoft.com/en-us/power-bi/developer/embedded/ (Einbettung)
* https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview (Power BI Projects)
* https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security (Zeilenebenensicherheit, aktueller Ort)
* https://learn.microsoft.com/en-us/power-bi/enterprise/service-admin-rls (Zeilenebenensicherheit, ältere Adresse)
* https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-templates (Vorlagen)
* https://learn.microsoft.com/en-us/power-bi/fundamentals/service-features-license-type (Lizenzarten)
* https://learn.microsoft.com/en-us/power-bi/guidance/ (Leitfäden)
* https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines (Bereitstellungspipelines; liegt unter Fabric)
* https://www.microsoft.com/en-us/microsoft-fabric/features/power-bi (Preise; automatisierter Abruf 2026-12-15: 403, nicht geprüft)
* https://learn.microsoft.com/en-us/fabric/enterprise/licenses (Lizenzbedingungen, Kapazitäten)
* https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-latest-update (Versionen und Unterstützung)
* https://msrc.microsoft.com/update-guide (Sicherheitshinweise)

## Ergebnisse

* `plugin/skills/tech-power-bi/SKILL.md` mit Frontmatter, Kopf nach TPL-02 und den sieben Abschnitten; Status `draft`.

## Regeln und Grenzen

* TPL-09 Abschnitt 6. Keine Mandanten- oder Lizenzangaben einer Organisation. Der Skill fasst die öffentliche Dokumentation nicht zusammen und enthält keine tagesaktuellen Angaben (Preise und Lizenzbedingungen, Versionen und Unterstützungszeiträume, Sicherheitshinweise); sie werden bei Bedarf über das Quellenverzeichnis (Abschnitt 2) abgerufen (KI-Umsetzung 3.5).
* Die Aussage zum Wirkungsbereich von RLS ist beim Bau an der Dokumentation zu belegen, nicht aus dieser Spezifikation zu übernehmen.

## Abnahme

* Alle sieben Abschnitte vorhanden; RLS, semantisches Modell als Baustein, Themen/Vorlagen, Pipelines/Versionsverwaltung werden behandelt.
* Abschnitt 5 und 6 enthalten je mindestens ein konkretes Erkennungsmerkmal für den `drift-checker`.
* Abschnitt 1 nennt Art des Lizenzmodells und Kostentreiber; Abschnitt 2 ist ein Quellenverzeichnis mit Pflichtzeilen für Preise und Lizenzbedingungen, Versionen und Unterstützung, Sicherheitshinweise. Keine Preise, Kapazitätsstufen, Versionsstände oder Sicherheitshinweise im Skill (KI-Umsetzung 3.5); Wirkungsbereich von RLS mit Quelle, Unsicheres gekennzeichnet.
* Abgrenzung zu Power Apps und Power Automate im Skill.
* Keine Secrets oder Organisationsdaten.

## Annahmen und offene Punkte

* Annahme: Power BI ist nur lesend/auswertend; Baustein- und Rechtemodell beziehen sich auf Modell und Berichte, nicht auf Erfassungsformulare.
* Annahme: Fabric-Themen werden nur berührt, soweit sie Power BI betreffen (Pipelines, Kapazität).
* Offen: Zugangsprüfung zu Power BI und Power Platform (KI-Umsetzung 9 Nr. 5).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Adresse RLS |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
