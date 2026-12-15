---
name: tech-powershell
description: "Fachwissen zu PowerShell (5.1 und 7): Skripte für Windows-Automatisierung und -Administration, Microsoft-Dienste, Betrieb, Migration, Installation; Module, Cmdlets. Abgrenzung zu tech-python und tech-power-automate."
status: draft
version: 0.2.0
date: 2026-12-15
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

**Zwei Produkte** (Quelle „Unterschiede 5.1 und 7.x“, Abschnitt 2).
* **Windows PowerShell 5.1:** Teil des Windows-Betriebssystems, nur Windows, Programm `powershell.exe`; Support über die Windows-Support-Kanäle.
* **PowerShell 7.x:** getrennt installierbar, plattformübergreifend (Windows, Linux, macOS), Programm `pwsh.exe`; läuft nebeneinander mit 5.1.

Welche 7.x-Linien aktuell unterstützt werden, steht über die Quelle „Versionen und Unterstützung“ (Abschnitt 2). Für neue Skripte: die aktuelle LTS-Linie von 7.x als Ziel, 5.1 nur, wenn der Zielrechner nur diese hat oder Module nur dort laufen. Nicht mehr unterstützte Linien werden nicht verwendet. Mindestversion im Skript erklären (`#Requires -Version`).

Windows-PowerShell-Module, die das volle .NET Framework brauchen, laufen in 7 über die Kompatibilitätsschicht (`Import-Module -UseWindowsPowerShell`); die Modulkompatibilität ist je Modul zu prüfen. Weitere Unterschiede, soweit sie Fallstricke bilden, stehen in Abschnitt 8.

**Stärken.** Objekt-Pipeline, tiefe Integration in Windows und Microsoft-Dienste, ausgereifte Administrationsmodule, Skripte ohne Kompilierung.

**Grenzen.** Keine Oberfläche für Endnutzer; Leistung bei großen Datenmengen schwach; Fehlerbehandlung und Quoting haben Besonderheiten (Abschnitt 8); Skripte werden in manchen Organisationen eingeschränkt (Ausführungsrichtlinie, Abschnitt 3).

**Lizenzmodell und Kostentreiber.** PowerShell 7.x ist quelloffen (MIT-Lizenz, Quelle „Preise und Lizenzbedingungen“, Abschnitt 2); ohne bezahlte Support-Vereinbarung gilt Community-Support. Windows PowerShell 5.1 ist Windows-Bestandteil; Kosten ergeben sich allenfalls über die Windows-Lizenz. Kostentreiber sind nicht PowerShell selbst, sondern die Zielplattformen und Dienste, die das Skript steuert.

**Eignung nach Projektklasse.** H: gut geeignet für Automatisierung auf dem eigenen Windows-Rechner, Betriebskosten nahe null. Höhere Klassen: geeignet für Betriebs- und Administrationsaufgaben, nicht als Anwendungsplattform.

## 2. Dokumentation

Quellenverzeichnis. Tagesaktuelle Angaben (Lizenzbedingungen, Versionen, Unterstützungszeiträume, Sicherheitshinweise) werden über die Pflichtzeilen bei Bedarf abgerufen und in der Projektdokumentation festgehalten. Cmdlet-Referenz und Gallery-Dokumentation werden über die Einstiegsseite gefunden.

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| PowerShell-Dokumentation (Einstieg) | Cmdlet-Referenz, Module, Gallery | https://learn.microsoft.com/en-us/powershell/ | 2026-12-14 |
| Skripting-Überblick | Sprache und Skripting | https://learn.microsoft.com/en-us/powershell/scripting/overview | 2026-12-14 |
| Preise und Lizenzbedingungen | Lizenz von PowerShell 7.x (MIT) | https://github.com/PowerShell/PowerShell/blob/master/LICENSE.txt | 2026-12-15 |
| Versionen und Unterstützung | aktuelle Versionen, Unterstützungszeiträume, Support-Kanäle | https://learn.microsoft.com/en-us/powershell/scripting/install/powershell-support-lifecycle | 2026-12-14 |
| Sicherheitshinweise | Meldeweg und Hinweise zu Schwachstellen von PowerShell | https://github.com/PowerShell/PowerShell/security/policy | 2026-12-15 |
| Unterschiede 5.1 und 7.x | Verhalten und Module je Produkt | https://learn.microsoft.com/en-us/powershell/scripting/whats-new/differences-from-windows-powershell | 2026-12-14 |
| Ausführungsrichtlinien (about_Execution_Policies) | Wirkung und Setzen der Richtlinie | https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies | 2026-12-14 |
| ShouldProcess, -WhatIf, -Confirm | Absicherung ändernder Funktionen | https://learn.microsoft.com/en-us/powershell/scripting/learn/deep-dives/everything-about-shouldprocess | 2026-12-14 |
| PSScriptAnalyzer | statische Analyse, Regeln, Installation | https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/overview | 2026-12-14 |
| SecretManagement und SecretStore | Ablage von Zugangsdaten | https://learn.microsoft.com/en-us/powershell/utility-modules/secretmanagement/overview | 2026-12-14 |
| Pester (Projekt-Dokumentation, nicht Microsoft; als Beispiel) | Einheitstests | https://pester.dev/docs/quick-start | 2026-12-14 |

## 3. Zugangsprüfung

Zu Beginn abfragen:
* Installierte Version (`$PSVersionTable.PSVersion`, `$PSVersionTable.PSEdition`); ist 7.x vorhanden oder nur 5.1?
* **Ausführungsrichtlinie** (`Get-ExecutionPolicy -List`). Sie ist laut Dokumentation keine Sicherheitsgrenze, sondern Schutz gegen versehentliches Ausführen. Per Gruppenrichtlinie gesetzte Werte (`MachinePolicy`, `UserPolicy`) lassen sich nicht lokal ändern. Quelle: about_Execution_Policies (Abschnitt 2). Nicht per `Bypass` umgehen, wenn die Organisation sie vorgibt.
* **Rechte des ausführenden Kontos:** Ist Administrator wirklich nötig? Minimal nötige Rechte klären.
* Zugriff auf PowerShell-Katalog/Paketquellen (öffentlich oder intern); Zulässigkeit klären; Modulquellen als vertrauenswürdig festlegen.
* Zugangsdaten für Dienste nur über Secret-Speicher oder interaktive Anmeldung, nie im Skript. Den Pflegestand des Moduls SecretManagement vor der Verwendung über die Quelle in Abschnitt 2 prüfen; Alternative je Projekt abwägen (z.B. Azure Key Vault als Vault-Erweiterung, passwortlose Anmeldung).
* Ist ein Skript in der Zielumgebung zulässig? Wem gehört der Zugang (privat oder Organisation)? Im Projekt festhalten (`project-profile.md`).
* Bei fehlendem Zugang: melden, nicht ausweichen.

Stand: Die Prüfung der Werkzeuge zu Produktionsservern steht noch aus (KI-Umsetzung 9 Nr. 5); ohne Freigabe nur in Testumgebungen arbeiten.

## 4. Prototyp, Entwicklung, Test

* **Struktur:** Wiederverwendbare Logik in Modulen (`.psm1` mit Manifest `.psd1`), Skripte rufen Modulfunktionen auf; ein Skript je Aufgabe. Fortgeschrittene Funktionen mit `[CmdletBinding()]`.
* **Parameter statt fest verdrahteter Werte** (`param(...)` mit Typen und Validierung); Konfiguration aus Datei, nie im Skript.
* **Änderndes Verhalten absichern:** `[CmdletBinding(SupportsShouldProcess)]` und `$PSCmdlet.ShouldProcess(<Ziel>, <Operation>)` unmittelbar vor jeder Änderung (je Element in der Schleife); dadurch gehen `-WhatIf` und `-Confirm`. `ConfirmImpact = 'High'` für zerstörerische Aktionen. Hinweis der Quelle: Skript-Module erben `-WhatIf`/`-Confirm` nicht zuverlässig voneinander, explizit weitergeben (`-WhatIf:$WhatIfPreference`). Quelle: ShouldProcess-Artikel (Abschnitt 2).
* **Fehlerbehandlung:** `$ErrorActionPreference = 'Stop'` zu Skriptbeginn, `try/catch/finally`, aussagekräftige Meldungen und Ausgangscode; native Programme über `$LASTEXITCODE` prüfen (in PowerShell 7 setzt Schreiben auf stderr `$?` nicht auf `$false`, Quelle „Unterschiede 5.1 und 7.x“).
* **Protokollierung** ohne Secrets (`Write-Verbose`, `Write-Information`, `Start-Transcript` mit Vorsicht, da Transkripte Eingaben enthalten können).
* **Idempotenz:** Mehrfaches Ausführen führt zum gleichen Ergebnis (prüfen, ob etwas schon vorhanden ist, bevor es angelegt wird).
* **Statische Analyse:** PSScriptAnalyzer (`Invoke-ScriptAnalyzer`; installierbar mit `Install-PSResource -Name PSScriptAnalyzer` bzw. `Install-Module`; prüft u.a. `Invoke-Expression`, PSCredential-Nutzung, nicht initialisierte Variablen).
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
* Kodierung: 5.1 schreibt mit `>` UTF-16 (allgemeines Fachwissen, nicht quellenbelegt), `Set-Content` nutzt die System-Codepage; `-Encoding utf8` explizit angeben; in 7 ist UTF-8 ohne BOM Standard, `$OutputEncoding` in 5.1 ASCII (Quelle „Unterschiede 5.1 und 7.x“). `Export-Csv` schreibt in 7 standardmäßig ohne Typinformation.
* Quoting: Ist PowerShell die Shell der Sitzung (unter Windows ohne Git Bash heißt das Shell-Werkzeug „PowerShell“), gelten andere Regeln für Anführungszeichen, `&&`/`||` (nur in 7), Here-Strings und Escape-Zeichen (Backtick) als in bash. Befehle des Plugins und Hooks sind darauf zu prüfen. `&&` gibt es in Windows PowerShell 5.1 nicht (allgemeines Fachwissen, nicht quellenbelegt).
* Pfade: Leerzeichen und Sonderzeichen; `-LiteralPath` statt `-Path` bei Platzhaltern.
* 5.1 gegenüber 7: Module und Cmdlets fehlen teils in 7 (z.B. `Get-WmiObject`, `*-EventLog`, Workflow, ISE; CIM-Cmdlets als Ersatz), `Split()`-Überladungen, Web-Cmdlets (z.B. keine `ParsedHtml`) und Standardkodierungen unterscheiden sich; `pwsh -File` ist der erste positionale Parameter (bei `powershell.exe` `-Command`). `ForEach-Object -Parallel`, `??` und `?.` gibt es nur in 7.
* `-WhatIf` wird zwischen Skript-Modulen nicht zuverlässig vererbt (ShouldProcess-Artikel).
* Ausführungsrichtlinie ist keine Sicherheitsgrenze: nicht darauf als Schutzmaßnahme verlassen.

**Beispiel (neutral, erfunden).** `Remove-OldExports` löscht Exportdateien älter als N Tage: `[CmdletBinding(SupportsShouldProcess, ConfirmImpact='High')]`, Parameter `-Path` und `-OlderThanDays`, je Datei `if ($PSCmdlet.ShouldProcess($file.FullName, 'Remove')) { Remove-Item -LiteralPath $file.FullName }`; Test mit Pester und `-WhatIf` in einem Ordner mit Testdateien.

**Prüffragen für den `technology-expert`.**
1. Reicht die aktuelle LTS-Linie von 7.x oder braucht ein Zielrechner/Modul 5.1?
2. Welche Rechte hat das ausführende Konto, und braucht es wirklich Administratorrechte?
3. Wo liegen Zugangsdaten (Secret-Speicher, Anmeldung), und ist das zulässig?
4. Welche Technologie trägt die Daten und deren Zugriffsschicht?
5. Wie wird gesichert und zurückgerollt, und wie sieht der Trockenlauf aus?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-02 |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
