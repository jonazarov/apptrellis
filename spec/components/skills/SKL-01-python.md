---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-01 Technologie-Skill Python

Ziel in `plugin/`: `skills/tech-python/SKILL.md` (Skill-Name `tech-python`; Unterdateien nach TPL-09 nur, wenn der Umfang es verlangt).

## Zweck

Fachwissen zu Python als Sprache für Anwendungen, Skripte und Werkzeuge im Projekt (Web-Backend, Datenverarbeitung, Automatisierung). Der Skill beschreibt, was der `technology-expert` und die Entwickler-Fachexperten über Python wissen müssen, um Bausteine, Rechtemodell und Schemaänderungen dort umzusetzen.

## Quellen

* KI-Umsetzung: 3.5 (Inhalt, Nutzung, Lebenszyklus), 3.5.1 (Eintrag Python), 3.1 (Python-Voraussetzung der Hooks).
* Konzept: Baustein-Katalog, Rechtemodell, Phase 2 (Architektur und Technologie).
* TPL-09 (Vorlage, Abschnitt 5: Name `tech-python`), HOK-08, AGT-06, CMD-15.

## Auslöser und Voraussetzungen

* Der Koordinator übergibt den Skill dem `technology-expert` und den Entwickler-Fachexperten, wenn Python als Technologie infrage kommt oder gewählt ist.
* Frontmatter `description`: nennt Python, Skripte, Backend, Datenverarbeitung, Testen mit Python; steuert das Laden.
* Abgrenzung: Die Python-Werkzeuge und Hook-Skripte des Plugins (TOL-nn, HOK-nn; Interpreter ab 3.10) sind nicht Gegenstand des Skills; er behandelt Python als Technologie des Projekts. Hinweis auf den Unterschied (Plugin-Voraussetzung gilt nicht automatisch für das Projekt) steht im Skill.
* Abgrenzung zu `tech-powershell` (Betriebs- und Windows-Administration), `tech-nodejs`/`tech-typescript` (alternative Backend-/Skriptsprache), `tech-docker` (Paketierung und Betrieb).

## Eingaben

* Pflichtlektüre beim Bau: TPL-09, KI-Umsetzung 3.5/3.5.1, diese Spezifikation.
* Nachschlagen: offizielle Dokumentation (Quellen unten); Rechercheergebnis mit Abrufdatum.

## Zu behandelnde Themen je Inhaltspunkt (TPL-09 Abschnitte 1 bis 7)

1. **Einsatzgebiet.** Eignung: Skripte, Datenverarbeitung, Web-Backends, Werkzeuge; Grenzen (Oberflächen nur über Web-Framework, Laufzeit und Verteilung, begrenzter Unterstützungszeitraum der Interpreterversionen: nur unterstützte Zweige verwenden). Art des Lizenzmodells (quelloffen) und Kostentreiber (Hosting, Datenbank, Betrieb; Lizenzen der üblichen Bibliotheken, Lizenzprüfung der Abhängigkeiten fordern). Eignung nach Projektklasse (H: lokal, Betriebskosten nahe null). Keine Preise, Versionsstände, Release- oder Support-Daten und Sicherheitshinweise.
2. **Dokumentation.** Quellenverzeichnis als Tabelle (Quelle, Beantwortet, Link, Abrufdatum): Referenz, Tutorial, Verpackung/Abhängigkeiten, Teststrategie, Stilrichtlinie; Pflichtzeilen „Preise und Lizenzbedingungen“ (Lizenzseite der Sprache), „Versionen und Unterstützung“ (unterstützte Python-Zweige) und „Sicherheitshinweise“. Keine Zusammenfassung der Dokumentation (KI-Umsetzung 3.5).
3. **Zugangsprüfung.** Interpreter und Version, Paketverwaltung, virtuelle Umgebung, Zugriff auf Paketquellen (öffentlich oder interner Spiegel; Zulässigkeit klären), Zugangsdaten für Dienste nur über Umgebungsvariablen oder Secret-Speicher; nichts im Skill gespeichert. Bei fehlendem Zugang: melden, nicht ausweichen.
4. **Prototyp, Entwicklung, Test.** Projektstruktur, Isolierung der Umgebung, Abhängigkeiten festschreiben (reproduzierbar), Typprüfung und statische Analyse, Formatierung, Tests (Einheits-, Integrationstests), Oberflächentests bei Web-Frontends (Verweis auf Browser-Tests), Prüfung auf bekannte Schwachstellen der Abhängigkeiten, Umgang mit Konfiguration und Secrets (nie im Code). Unterschied Prototyp/Entwicklung (Mindestregeln).
5. **Bausteine.** Wiederverwendbare Komponenten je nach Oberflächenansatz (Template-Makros/-Partials, Komponentenbibliothek des Frameworks, Konfiguration als Daten je Modul: Spalten, Felder, Filter). Erkennungsmerkmale für den `drift-checker`: Markup, Inline-Styles oder eigene Tabellen-/Formular-Ausgabe in Modulcode außerhalb der Baustein-Module; Modul enthält Oberflächencode statt Konfiguration; Einstellungen, die nicht im Katalog stehen. Entfällt für Projekte ohne Oberfläche (mit Begründung).
6. **Rechtemodell.** Zentrale Zugriffsschicht in Python (z.B. Dienstklasse/Repository mit Rollen-, Operations- und Bereichsprüfung, Abhängigkeits-/Decorator-Mechanismus der Routen); Durchsetzung serverseitig je Objekt, Standard „verboten“; Tests aus der Matrix. Erkennungsmerkmale: direkte Datenbankzugriffe (SQL, ORM-Sitzung, Datei-/API-Zugriff auf Fachdaten) außerhalb der Zugriffsschicht; Route/Aktion ohne Verweis auf eine Regel; eigene Rollenabfragen im Modul; Export, Suche, Statistik mit eigenem Zugriffsweg.
7. **Schemaänderungen und Rollback.** Migrationswerkzeug zum gewählten Datenzugriff, erweitern vor aufräumen, Migrationen versioniert und umkehrbar bzw. Vorwärtskorrektur; Sicherung vor Migration; Rollback von Code und Schema getrennt betrachten; bei Skripten ohne Datenhaltung „entfällt“ mit Begründung.

Kann-Abschnitte: Fallstricke (z.B. Interpreter-Versionen, Abhängigkeitskonflikte, Zeitzonen), erfundene neutrale Beispiele, Prüffragen für den `technology-expert`.

## Offizielle Dokumentation (Einstiegs-URLs)

Einstiegsseiten für das Quellenverzeichnis (im Skill mit Abrufdatum, Frage und Pflichtzeilen geführt):

* https://docs.python.org/3/ (Referenz und Tutorial)
* https://docs.python.org/3/library/venv.html (virtuelle Umgebungen)
* https://packaging.python.org/ (Verpackung, Abhängigkeiten)
* https://peps.python.org/pep-0008/ (Stilrichtlinie)
* https://docs.python.org/3/license.html (Preise und Lizenzbedingungen)
* https://devguide.python.org/versions/ (Versionen und Unterstützung)
* https://www.python.org/dev/security/ (Sicherheitshinweise)
* https://docs.pytest.org/ (Testwerkzeug; Projekt-Dokumentation, kein Hersteller der Sprache; Verwendung als Beispiel Annahme)

## Ergebnisse

* `plugin/skills/tech-python/SKILL.md` mit Frontmatter (Name, Beschreibung), Kopf nach TPL-02, den sieben Pflichtabschnitten in TPL-09-Reihenfolge; Status `draft`, später `approved`.

## Regeln und Grenzen

* Regeln aus TPL-09 Abschnitt 6: keine Zugangsdaten, Secrets, Projekt- oder Organisationsinhalte; Aussagen aus der Dokumentation nennen ihre Quelle aus Abschnitt 2.
* Tagesaktuelle Angaben (Preise, Lizenzbedingungen, Versionsstände, Release-/Support-Daten, Sicherheitshinweise) stehen weder in dieser Spezifikation noch im Skill; der Skill nennt die Art des Lizenzmodells und die Kostentreiber und verweist für das Übrige auf das Quellenverzeichnis (KI-Umsetzung 3.5).
* Der Skill fasst die öffentliche Dokumentation nicht zusammen; Kern sind die Abschnitte 3 bis 7.
* Der Skill beschreibt keine Werkzeuge des Plugins.

## Abnahme

* Alle sieben Abschnitte vorhanden und in TPL-09-Reihenfolge; Abschnitt 7 und 5/6 nur mit „entfällt“, wenn begründet.
* Abschnitt 5 und 6 nennen je mindestens ein konkretes, prüfbares Erkennungsmerkmal für den `drift-checker` (s.o.).
* Abschnitt 2 ist ein Quellenverzeichnis (Quelle, Beantwortet, Link, Abrufdatum) mit den Pflichtzeilen „Preise und Lizenzbedingungen“, „Versionen und Unterstützung“ und „Sicherheitshinweise“; Abschnitt 1 nennt Art des Lizenzmodells und Kostentreiber. Keine Preise, Versionsstände, Release-/Support-Daten oder Sicherheitshinweise im Skill und keine Zusammenfassung der verlinkten Dokumentation (KI-Umsetzung 3.5).
* Frontmatter-Beschreibung steuert das Laden und nennt die Abgrenzung zu den Plugin-Werkzeugen.
* Keine Secrets, keine Organisations- oder Projektdaten (Prüfung durch `independent-reviewer`, CMD-15 Schritt 6).

## Annahmen und offene Punkte

* Annahme: Der Skill behandelt Python als Projekttechnologie (Backend, Skripte), nicht die Plugin-Werkzeuge.
* Annahme: Ob Python eine Oberfläche trägt, hängt vom Framework ab; Abschnitt 5 behandelt das bedingt.
* Annahme: Konkrete Bibliotheken (Web-Framework, ORM) werden beim Bau als Beispiele gewählt, nicht vorgeschrieben.
* Offen: Zugangsprüfung für Paketquellen hinter Zugangsdaten (KI-Umsetzung 9 Nr. 5).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
