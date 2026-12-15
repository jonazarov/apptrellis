---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-02 Technologie-Skill PowerShell

Ziel in `plugin/`: `skills/tech-powershell/SKILL.md` (Skill-Name `tech-powershell`).

## Zweck

Fachwissen zu PowerShell als Skript- und Automatisierungssprache (Windows-Administration, Microsoft-Dienste, Dateiverarbeitung, Betriebsskripte). Der Skill zeigt, wo PowerShell ein Projekt trägt und wo nicht, und wie Bausteine, Rechte und Änderungen für Skripte aussehen.

## Quellen

* KI-Umsetzung: 3.5, 3.5.1 (Eintrag PowerShell). Konzept: Baustein-Katalog, Rechtemodell, Phase 2.
* TPL-09 (Abschnitt 4 letzter Absatz: Abschnitte 5 bis 7 bei Skriptsprachen „entfällt“ mit Begründung oder Verweis; Name `tech-powershell`), AGT-06, CMD-15.

## Auslöser und Voraussetzungen

* Der Koordinator übergibt den Skill bei Aufgaben mit Windows-/Microsoft-Administration, Betriebsskripten, Migrations- und Datenskripten oder Installationsroutinen.
* Frontmatter `description`: PowerShell, Skripte, Windows-Automatisierung, Modul, Cmdlet; steuert das Laden.
* Abgrenzung: `tech-python` (plattformübergreifende Anwendungen/Datenverarbeitung), `tech-power-automate` (Cloud-Abläufe ohne Skripte), `tech-docker`. Das Plugin selbst nutzt Python, nicht PowerShell, für seine Werkzeuge; ein Hinweis, dass PowerShell unter Windows die Shell der Sitzung sein kann (Quoting-Besonderheiten beim Aufruf von Hook- und Werkzeugbefehlen), gehört in die Fallstricke.

## Eingaben

* Pflichtlektüre beim Bau: TPL-09, KI-Umsetzung 3.5/3.5.1, diese Spezifikation. Nachschlagen: offizielle Dokumentation.

## Zu behandelnde Themen je Inhaltspunkt

1. **Einsatzgebiet.** Windows PowerShell 5.1 gegenüber PowerShell 7 (plattformübergreifend, Unterschiede, Modulkompatibilität); Stärken (Objekt-Pipeline, Integration in Windows und Microsoft-Dienste), Grenzen (keine Oberfläche für Endnutzer, Leistung, Fehlerbehandlung). Art des Lizenzmodells (quelloffen bzw. Windows-Bestandteil) und Kostentreiber; Eignung nach Projektklasse. Keine Preise, Versionsstände, Release-/Support-Daten und Sicherheitshinweise.
2. **Dokumentation.** Quellenverzeichnis als Tabelle (Quelle, Beantwortet, Link, Abrufdatum): Referenz der Sprache, Cmdlet-Referenz, Modul-/Gallery-Dokumentation, Stilrichtlinien; Pflichtzeilen „Preise und Lizenzbedingungen“ (Lizenzseite), „Versionen und Unterstützung“ (Support-Lebenszyklus) und „Sicherheitshinweise“. Keine Zusammenfassung der Dokumentation (KI-Umsetzung 3.5).
3. **Zugangsprüfung.** Installierte Version, Ausführungsrichtlinie, Rechte des ausführenden Kontos (Administrator nötig?), Zugriff auf PowerShell-Katalog/Paketquellen, Zugangsdaten für Dienste nur über Secret-Speicher oder interaktive Anmeldung, nie im Skript; Zulässigkeit von Skripten in der Zielumgebung klären (Zugang gehört privat oder der Organisation: im Projekt festhalten).
4. **Prototyp, Entwicklung, Test.** Struktur von Skripten und Modulen, Parameter statt fest verdrahteter Werte, `-WhatIf`/`-Confirm` für ändernde Skripte, Fehlerbehandlung, Protokollierung ohne Secrets, Idempotenz, Analyse (statische Prüfung) und Tests (Einheitstests mit dem üblichen Testframework), Test in Testumgebung statt Produktion, Signieren/Ausführungsrichtlinie.
5. **Bausteine.** Entfällt für Oberflächen mit Begründung (keine Oberfläche). Stattdessen: wiederverwendbare Funktionen und Module statt kopierter Skriptteile, Konfiguration als Datei je Aufgabe (Annahme). Erkennungsmerkmal für den `drift-checker`: dieselbe Logik als kopierter Block in mehreren Skripten statt Modulfunktion; fest verdrahtete Werte statt Konfiguration.
6. **Rechtemodell.** Entfällt als eigene Zugriffsschicht (PowerShell hat keine Datenhaltung); Verweis auf die Technologie, deren Daten das Skript bearbeitet. Verbindliche Aussagen: Skript läuft mit minimalen Rechten eines dafür vorgesehenen Kontos; keine Umgehung der Rechte der Zielplattform (kein Verwenden fremder Zugangsdaten, kein Ausweiten per Administratorkonto). Erkennungsmerkmale: eingebettete Zugangsdaten oder Tokens, Ausführung mit Administratorrechten ohne Notwendigkeit, direkter Zugriff auf Datenquellen mit weitergehenden Rechten als der Aufrufer hat.
7. **Schemaänderungen und Rollback.** Datenhaltung entfällt; für Skripte: versionierte Skripte im Repo, Änderungen rückwärtsverträglich (Parameter ergänzen statt ändern), Sicherung vor ändernden Läufen, Umkehrskript oder Wiederherstellung dokumentieren; bei Skripten, die fremde Schemata ändern (z.B. Verzeichnisdienst, Datenbank), Verweis auf die jeweilige Technologie.

Kann-Abschnitte: Fallstricke (Kodierung, Quoting, Pfade, Version 5.1 gegenüber 7), neutrale Beispiele, Prüffragen.

## Offizielle Dokumentation (Einstiegs-URLs)

Einstiegsseiten für das Quellenverzeichnis (im Skill mit Abrufdatum, Frage und Pflichtzeilen geführt):

* https://learn.microsoft.com/en-us/powershell/ (Einstieg)
* https://learn.microsoft.com/en-us/powershell/scripting/overview (Skripting)
* https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/overview (statische Analyse)
* https://github.com/PowerShell/PowerShell/blob/master/LICENSE.txt (Preise und Lizenzbedingungen)
* https://learn.microsoft.com/en-us/powershell/scripting/install/powershell-support-lifecycle (Versionen und Unterstützung)
* https://github.com/PowerShell/PowerShell/security/policy (Sicherheitshinweise)
* https://pester.dev/docs/quick-start (Pester, Testframework; Projekt-Dokumentation, kein Microsoft-Hersteller; Verwendung als Beispiel Annahme)

## Ergebnisse

* `plugin/skills/tech-powershell/SKILL.md` mit Frontmatter, Kopf nach TPL-02 und den sieben Abschnitten (5 bis 7 wie oben, teils „entfällt“ mit Begründung/Verweis); Status `draft`.

## Regeln und Grenzen

* TPL-09 Abschnitt 6 gilt. Keine Zugangsdaten, keine Organisationsangaben (Umgebungen, Servernamen, Konventionen). Tagesaktuelle Angaben (Preise, Lizenzbedingungen, Versionsstände, Release-/Support-Daten, Sicherheitshinweise) stehen weder hier noch im Skill; der Skill verweist dafür auf sein Quellenverzeichnis (KI-Umsetzung 3.5). Der Skill fasst die öffentliche Dokumentation nicht zusammen.
* Prüfung der Werkzeuge zu Produktionsservern steht aus (KI-Umsetzung 9 Nr. 5); die Zugangsprüfung nennt das ausdrücklich.

## Abnahme

* Alle sieben Abschnitte vorhanden; „entfällt“ nur mit Begründung oder Verweis.
* Abschnitt 5 und 6 enthalten je mindestens ein konkretes Erkennungsmerkmal für den `drift-checker` (kopierte Blöcke, eingebettete Zugangsdaten, überhöhte Rechte), auch wenn sie als „entfällt“ für Oberfläche/Datenhaltung begründet sind.
* Abschnitt 2 ist ein Quellenverzeichnis (Quelle, Beantwortet, Link, Abrufdatum) mit den Pflichtzeilen „Preise und Lizenzbedingungen“, „Versionen und Unterstützung“ und „Sicherheitshinweise“; Abschnitt 1 nennt Art des Lizenzmodells und Kostentreiber und unterscheidet Windows PowerShell 5.1 und PowerShell 7. Keine Preise, Versionsstände, Release-/Support-Daten oder Sicherheitshinweise im Skill und keine Zusammenfassung der verlinkten Dokumentation (KI-Umsetzung 3.5).
* Abgrenzung zu Python, Power Automate und Plugin-Shell in Frontmatter oder Einsatzgebiet.
* Keine Secrets oder Organisationsdaten.

## Annahmen und offene Punkte

* Annahme: Abschnitte 5 bis 7 gelten nach TPL-09 abgewandelt (Funktions-/Modulwiederverwendung, Rechte des ausführenden Kontos, Versionierung statt Schema).
* Annahme: Pester und PSScriptAnalyzer werden als übliche Werkzeuge benannt, nicht vorgeschrieben.
* Offen: Zugangsprüfung für Produktionsserver (KI-Umsetzung 9 Nr. 5).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
