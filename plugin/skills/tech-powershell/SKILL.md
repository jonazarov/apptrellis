---
name: tech-powershell
description: Fachwissen zu PowerShell (Windows PowerShell 5.1 und PowerShell 7) als Skript- und Automatisierungssprache für Windows-Administration, Microsoft-Dienste, Dateiverarbeitung, Betriebs-, Migrations- und Installationsskripte, Module und Cmdlets. Laden bei Plattformvergleich, Prototyp, Entwicklung, Test oder Rechtefragen für PowerShell-Skripte. Abgrenzung zu tech-python, tech-power-automate und zur Shell des Plugins.
status: draft
version: 0.1.0
date: 2026-12-14
---
<!-- spec: SKL-02 -->

# PowerShell

PowerShell als Skript- und Automatisierungssprache im Projekt (Windows-Administration, Microsoft-Dienste, Dateiverarbeitung, Betriebsskripte). Der Skill zeigt, wo PowerShell ein Projekt trägt und wo nicht, und wie Bausteine, Rechte und Änderungen für Skripte aussehen. PowerShell ist eine Skriptsprache ohne eigene Datenhaltung und ohne Oberfläche für Endnutzer: Abschnitte 5 bis 7 sind deshalb abgewandelt (TPL-09), enthalten aber Erkennungsmerkmale für den `drift-checker`.

Abgrenzung:
* `tech-python`: plattformübergreifende Anwendungen und Datenverarbeitung. `tech-power-automate`: Cloud-Abläufe ohne Skripte (Low-Code). `tech-docker`: Paketierung und Betrieb.
* Das Plugin selbst nutzt Python, nicht PowerShell, für seine Werkzeuge. Unter Windows kann PowerShell aber die Shell der Sitzung sein (Hinweis zu Quoting in Abschnitt 8).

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

**Zwei Produkte.**
* **Windows PowerShell 5.1:** Teil des Windows-Betriebssystems, auf .NET Framework aufgebaut, nur Windows, Programm `powershell.exe`. Support über die Windows-Support-Kanäle (Quelle: PowerShell Support Lifecycle, Abruf 2026-12-14).
* **PowerShell 7.x:** getrennt installierbar, auf .NET aufgebaut, plattformübergreifend (Windows, Linux, macOS), Programm `pwsh.exe`; läuft nebeneinander mit 5.1. Quelle: Differences between Windows PowerShell 5.1 and PowerShell 7.x, Abruf 2026-12-14.

**Wichtige Unterschiede** (gleiche Quelle):
* Einige Module und Cmdlets fehlen in 7 (z.B. `Get-WmiObject` (CIM-Cmdlets sind Ersatz), `*-EventLog`, PowerShell Workflow, ISE). Windows-PowerShell-Module, die das volle .NET Framework brauchen, laufen über die Kompatibilitätsschicht (`Import-Module -UseWindowsPowerShell`); Modulkompatibilität je Modul prüfen (Tabelle über https://aka.ms/PSModuleCompat).
* Standardkodierung von `$OutputEncoding` ist in 7 UTF-8 ohne BOM (in 5.1 ASCII); `Export-Csv` schreibt in 7 standardmäßig ohne Typinformation.
* `pwsh -File` ist der erste positionale Parameter (bei `powershell.exe` war es `-Command`).
* Neu in 7: `ForEach-Object -Parallel`, `??`, `?.` (Quelle wie oben).

**Versionen und Support** (Quelle: PowerShell Support Lifecycle, Seite aktualisiert 2026-09-09, Abruf 2026-12-14):

| Version | Art | Erschienen | Ende des Supports |
|---|---|---|---|
| 7.6 | LTS (.NET 10) | 2026-03-18 | 2028-11-14 |
| 7.5 | Stable (.NET 9) | 2025-01-23 | 2026-11-10 (laut Seite; Stichtag liegt vor dem Abrufdatum, Stand deshalb unsicher) |
| 7.4 | LTS (.NET 8) | 2023-11-16 | 2026-11-10 (wie vorige Zeile) |
| 7.7 | Preview | | nicht unterstützt |

Für neue Skripte: PowerShell 7.6 (LTS) als Ziel, 5.1 nur wenn Zielrechner nur diese haben oder Module nur dort laufen. Mindestversion im Skript erklären (`#Requires -Version 7.0`).

**Stärken.** Objekt-Pipeline, tiefe Integration in Windows und Microsoft-Dienste, ausgereifte Administrationsmodule, Skripte ohne Kompilierung.
**Grenzen.** Keine Oberfläche für Endnutzer; Leistung bei großen Datenmengen schwach; Fehlerbehandlung und Quoting haben Besonderheiten (Abschnitt 8); Skripte werden in manchen Organisationen eingeschränkt (Ausführungsrichtlinie, Abschnitt 3).

**Lizenz und Kosten.** PowerShell (7.x) ist unter der MIT-Lizenz veröffentlicht; ohne bezahlte Support-Vereinbarung gilt Community-Support (Quelle: Support Lifecycle, Abruf 2026-12-14). Windows PowerShell 5.1 ist Windows-Bestandteil; Kosten ergeben sich über die Windows-Lizenz. Betriebskosten nahe null. Eignung nach Projektklasse: H gut geeignet für Automatisierung auf dem eigenen Windows-Rechner; höhere Klassen: geeignet für Betriebs- und Administrationsaufgaben, nicht als Anwendungsplattform.

## 2. Dokumentation

| Quelle | Link | Abrufdatum |
|---|---|---|
| PowerShell-Dokumentation (Einstieg) | https://learn.microsoft.com/en-us/powershell/ | 2026-12-14 |
| Skripting-Überblick | https://learn.microsoft.com/en-us/powershell/scripting/overview | 2026-12-14 |
| Support-Lebenszyklus | https://learn.microsoft.com/en-us/powershell/scripting/install/powershell-support-lifecycle | 2026-12-14 |
| Unterschiede 5.1 und 7.x | https://learn.microsoft.com/en-us/powershell/scripting/whats-new/differences-from-windows-powershell | 2026-12-14 |
| Ausführungsrichtlinien (about_Execution_Policies) | https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies | 2026-12-14 |
| ShouldProcess, -WhatIf, -Confirm | https://learn.microsoft.com/en-us/powershell/scripting/learn/deep-dives/everything-about-shouldprocess | 2026-12-14 |
| PSScriptAnalyzer | https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/overview | 2026-12-14 |
| SecretManagement und SecretStore | https://learn.microsoft.com/en-us/powershell/utility-modules/secretmanagement/overview | 2026-12-14 |
| Pester (Projekt-Dokumentation, nicht Microsoft; als Beispiel) | https://pester.dev/docs/quick-start | 2026-12-14 |

Bezogene Version(en): Windows PowerShell 5.1; PowerShell 7.4 bis 7.6 (Stand 2026-12-14). Pester: laut Schnellstart aktuell Hauptversion 6 (Abruf 2026-12-14). Cmdlet-Referenz und Gallery-Dokumentation werden über die Einstiegsseite gefunden.

## 3. Zugangsprüfung

Zu Beginn abfragen:
* Installierte Version (`$PSVersionTable.PSVersion`, `$PSVersionTable.PSEdition`); ist 7.x vorhanden oder nur 5.1?
* **Ausführungsrichtlinie** (`Get-ExecutionPolicy -List`). Standard unter Windows ist `RemoteSigned`; sie ist laut Dokumentation keine Sicherheitsgrenze, sondern Schutz gegen versehentliches Ausführen. Per Gruppenrichtlinie gesetzte Werte (`MachinePolicy`, `UserPolicy`) lassen sich nicht lokal ändern. Quelle: about_Execution_Policies, Abruf 2026-12-14. Nicht per `Bypass` umgehen, wenn die Organisation sie vorgibt.
* **Rechte des ausführenden Kontos:** Ist Administrator wirklich nötig? Minimal nötige Rechte klären.
* Zugriff auf PowerShell-Katalog/Paketquellen (öffentlich oder intern); Zulässigkeit klären; Modulquellen als vertrauenswürdig festlegen.
* Zugangsdaten für Dienste nur über Secret-Speicher oder interaktive Anmeldung, nie im Skript. Das Modul SecretManagement ist laut Hersteller „feature complete“ und wird nur noch für Sicherheits- und kritische Fehlerkorrekturen gepflegt; das Repository ist archiviert (Abruf 2026-12-14): Alternative je Projekt prüfen (z.B. Azure Key Vault als Vault-Erweiterung, passwortlose Anmeldung).
* Ist ein Skript in der Zielumgebung zulässig? Wem gehört der Zugang (privat oder Organisation)? Im Projekt festhalten (`project-profile.md`).
* Bei fehlendem Zugang: melden, nicht ausweichen.

Stand: Die Prüfung der Werkzeuge zu Produktionsservern steht noch aus (KI-Umsetzung 9 Nr. 5); ohne Freigabe nur in Testumgebungen arbeiten.

## 4. Prototyp, Entwicklung, Test

* **Struktur:** Wiederverwendbare Logik in Modulen (`.psm1` mit Manifest `.psd1`), Skripte rufen Modulfunktionen auf; ein Skript je Aufgabe. Fortgeschrittene Funktionen mit `[CmdletBinding()]`.
* **Parameter statt fest verdrahteter Werte** (`param(...)` mit Typen und Validierung); Konfiguration aus Datei, nie im Skript.
* **Änderndes Verhalten absichern:** `[CmdletBinding(SupportsShouldProcess)]` und `$PSCmdlet.ShouldProcess(<Ziel>, <Operation>)` unmittelbar vor jeder Änderung (je Element in der Schleife); dadurch gehen `-WhatIf` und `-Confirm`. `ConfirmImpact = 'High'` für zerstörerische Aktionen. Hinweis der Quelle: Skript-Module erben `-WhatIf`/`-Confirm` nicht zuverlässig voneinander, explizit weitergeben (`-WhatIf:$WhatIfPreference`). Quelle: ShouldProcess-Artikel, Abruf 2026-12-14.
* **Fehlerbehandlung:** `$ErrorActionPreference = 'Stop'` zu Skriptbeginn, `try/catch/finally`, aussagekräftige Meldungen und Ausgangscode; native Programme über `$LASTEXITCODE` prüfen (in PowerShell 7 setzt Schreiben auf stderr `$?` nicht auf `$false`, Quelle: Differences-Artikel).
* **Protokollierung** ohne Secrets (`Write-Verbose`, `Write-Information`, `Start-Transcript` mit Vorsicht, da Transkripte Eingaben enthalten können).
* **Idempotenz:** Mehrfaches Ausführen führt zum gleichen Ergebnis (prüfen, ob etwas schon vorhanden ist, bevor es angelegt wird).
* **Statische Analyse:** PSScriptAnalyzer (`Invoke-ScriptAnalyzer`; installierbar mit `Install-PSResource -Name PSScriptAnalyzer` bzw. `Install-Module`; unterstützt Windows PowerShell 5.1 und PowerShell 7.2.11 oder neuer; prüft u.a. `Invoke-Expression`, PSCredential-Nutzung, nicht initialisierte Variablen; Abruf 2026-12-14).
* **Tests:** Einheitstests mit Pester (Dateien `*.Tests.ps1`, Aufruf `Invoke-Pester`); Funktionen mit `-WhatIf` testbar. Tests gegen Testumgebung, nie gegen Produktion; für Rechte mit Testkonto.
* **Signieren und Ausführungsrichtlinie:** Wo `AllSigned` gilt, Skripte signieren. Im Skript nie die Richtlinie dauerhaft ändern. Heruntergeladene Skripte tragen eine Internet-Markierung (`Unblock-File` nur nach Prüfung).
* **Prototyp gegenüber Entwicklung:** Prototyp: Einzelskript in Testumgebung mit Testdaten, `-WhatIf` immer an; Entwicklung zusätzlich: Modul, Analyse, Pester-Tests, Protokollierung, Signierung falls verlangt.

## 5. Bausteine

Entfällt für Oberflächen: PowerShell hat keine Oberfläche für Endnutzer, also keine Oberflächen-Bausteine. Statt dessen gilt:
* Wiederverwendbare Funktionen und Module statt kopierter Skriptteile; ein gemeinsames Modul für Anmeldung, Protokollierung, Fehlerbehandlung.
* Konfiguration als Datei je Aufgabe (z.B. `.psd1` oder JSON, `Import-PowerShellDataFile`) (Annahme), nicht im Skript.
* Soll ein Skript eine Oberfläche für andere bedienen, übernimmt dies eine andere Technologie (z.B. `tech-power-apps`, `tech-react`).

**Erkennungsmerkmale für den `drift-checker`:**
1. Derselbe Logikblock (z.B. Anmeldefolge, Protokollierung, Wiederholungslogik) als kopierter Text in mehreren `.ps1`-Dateien statt einer Modulfunktion (Suche nach identischen mehrzeiligen Blöcken).
2. Fest verdrahtete Werte (Servernamen, Pfade, Adressen, Schwellenwerte, Konten) im Skriptkörper statt in `param(...)` oder Konfigurationsdatei.
3. Skript definiert dieselbe Hilfsfunktion (`function Name`) wie ein vorhandenes Modul.

## 6. Rechtemodell

Entfällt als eigene Zugriffsschicht: PowerShell hat keine Datenhaltung. Die Zugriffsschicht liegt in der Technologie, deren Daten das Skript bearbeitet (z.B. `tech-power-apps`/Dataverse, Datenbank, Verzeichnisdienst); Verweis auf deren Skill.

**Verbindliche Aussagen:**
* Das Skript läuft mit den minimalen Rechten eines dafür vorgesehenen Kontos (Dienstkonto/Dienstprinzipal mit nur den nötigen Berechtigungen).
* Keine Umgehung der Rechte der Zielplattform: keine fremden Zugangsdaten, kein Ausweiten per Administratorkonto, kein Zugriff mit weitergehenden Rechten, als der Aufrufer hat.
* Zugangsdaten nur über Secret-Speicher oder interaktive Anmeldung (Abschnitt 3).

**Erkennungsmerkmale für den `drift-checker`:**
1. Eingebettete Zugangsdaten oder Tokens: `ConvertTo-SecureString ... -AsPlainText`, `-Password "..."`, `New-Object PSCredential` mit Klartext, Zeichenfolgen wie `Bearer `/`token`/`apikey` mit Literal, Kennwörter in Argumentlisten.
2. Ausführung mit Administratorrechten ohne Notwendigkeit: `#Requires -RunAsAdministrator` ohne Begründung, `Start-Process -Verb RunAs`, `Set-ExecutionPolicy -Scope LocalMachine`/`Bypass` im Skript.
3. Direkter Zugriff auf Datenquellen mit weitergehenden Rechten als der Aufrufer (z.B. gemeinsames Dienstkonto statt Identität des Aufrufers, Datenbank-Verbindungszeichenfolge mit `sa`/Admin-Konto).
4. `Invoke-Expression` mit Eingaben von außen (Einschleusung).

## 7. Schemaänderungen und Rollback

Datenhaltung entfällt (kein Schema). Für Skripte gilt:
* **Versionierte Skripte im Repo**; Versionsnummer im Modulmanifest; Änderungen rückwärtsverträglich: Parameter ergänzen statt ändern oder entfernen, alte Parameter erst nach Umstellung der Aufrufer entfernen.
* **Sicherung vor ändernden Läufen** (Export des Ist-Zustands, Sicherung der Zieldaten) und `-WhatIf`-Trockenlauf.
* **Umkehr:** Umkehrskript oder dokumentierte Wiederherstellung je ändernder Aufgabe; Rollback des Skripts selbst durch Einspielen der früheren Version aus dem Repo.
* **Skripte, die fremde Schemata ändern** (Verzeichnisdienst, Datenbank, Power Platform): Reihenfolge und Rollback richten sich nach dem Skill der jeweiligen Technologie (z.B. `tech-power-apps`).

## 8. Fallstricke, Beispiele, Prüffragen

**Fallstricke.**
* Kodierung: 5.1 schreibt mit `>` UTF-16 (allgemeines Fachwissen, nicht quellenbelegt), `Set-Content` nutzt die System-Codepage; `-Encoding utf8` explizit angeben; in 7 ist UTF-8 ohne BOM Standard (Differences-Artikel).
* Quoting: Ist PowerShell die Shell der Sitzung (unter Windows ohne Git Bash heißt das Shell-Werkzeug „PowerShell“), gelten andere Regeln für Anführungszeichen, `&&`/`||` (nur in 7), Here-Strings und Escape-Zeichen (Backtick) als in bash. Befehle des Plugins und Hooks sind darauf zu prüfen. `&&` gibt es in Windows PowerShell 5.1 nicht (allgemeines Fachwissen, nicht quellenbelegt).
* Pfade: Leerzeichen und Sonderzeichen; `-LiteralPath` statt `-Path` bei Platzhaltern.
* 5.1 gegenüber 7: Module, Cmdlets, `Split()`-Überladungen, Web-Cmdlets (z.B. keine `ParsedHtml`), Standardkodierungen unterscheiden sich.
* `-WhatIf` wird zwischen Skript-Modulen nicht zuverlässig vererbt (ShouldProcess-Artikel).
* Ausführungsrichtlinie ist keine Sicherheitsgrenze: nicht darauf als Schutzmaßnahme verlassen.

**Beispiel (neutral, erfunden).** `Remove-OldExports` löscht Exportdateien älter als N Tage: `[CmdletBinding(SupportsShouldProcess, ConfirmImpact='High')]`, Parameter `-Path` und `-OlderThanDays`, je Datei `if ($PSCmdlet.ShouldProcess($file.FullName, 'Remove')) { Remove-Item -LiteralPath $file.FullName }`; Test mit Pester und `-WhatIf` in einem Ordner mit Testdateien.

**Prüffragen für den `technology-expert`.**
1. Reicht 7.6 (LTS) oder braucht ein Zielrechner/Modul 5.1?
2. Welche Rechte hat das ausführende Konto, und braucht es wirklich Administratorrechte?
3. Wo liegen Zugangsdaten (Secret-Speicher, Anmeldung), und ist das zulässig?
4. Welche Technologie trägt die Daten und deren Zugriffsschicht?
5. Wie wird gesichert und zurückgerollt, und wie sieht der Trockenlauf aus?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-02 |
