---
name: tech-power-automate
description: "Fachwissen zu Microsoft Power Automate (Cloud-Flows: automatisiert, sofort, geplant; Trigger, Konnektoren, Genehmigungen, Child Flows, Umgebungsvariablen, Lösungen). Laden bei Plattformvergleich, Prototyp, Entwicklung, Test, Entwurf von Bausteinen (Child Flows) oder Rechtemodell (Identität der Verbindungen) für Abläufe, Benachrichtigungen, Synchronisation oder Integration als Flows. Desktop-Flows nur abgegrenzt."
status: draft
version: 0.1.0
date: 2026-12-14
---
<!-- spec: SKL-04 -->

# Microsoft Power Automate

Power Automate (Cloud-Flows: automatisiert, sofort, geplant) als Automatisierung zwischen Diensten und als Ergänzung zu Power Apps. Desktop-Flows (RPA) werden nur abgegrenzt, nicht vertieft; Business-Process-Flows nur als Verweis.

Abgrenzung:
* `tech-power-apps`: Oberfläche und Dataverse-Sicherheit; Flows werden aus Apps aufgerufen. Umgebungen, Lösungen, Datenverlustprävention (DLP) und Lizenzgrundlagen stehen dort; hier nur Flow-spezifisch.
* `tech-atlassian-automation`: Automatisierung in Atlassian-Produkten.
* `tech-powershell`/`tech-python`: Skripte statt Low-Code.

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

**Flow-Arten.** Automatisiert (Ereignis-Trigger, z.B. Datensatz geändert), sofort (manuell, z.B. Schaltfläche in einer App), geplant (Zeitplan). Business-Process-Flows: Verweis auf `tech-power-apps`/Dataverse.

**Geeignete Aufgaben.** Benachrichtigung, Genehmigung, Synchronisation zwischen Diensten, Integration (HTTP, Konnektoren), zeitgesteuerte Aufräumarbeiten.

**Grenzen.**
* **Anfrage-Kontingente:** Je Lizenz ein Tageskontingent an Power-Platform-Anfragen (Aktionen). Nach der Dokumentation (Suchtreffer-Zusammenfassung, Abruf 2026-12-14): Premium-Nutzer 40.000 Anfragen je 24 Stunden, Power Automate Free/Microsoft 365 6.000; Flow mit Process-Lizenz 250.000 je 24 Stunden (bis 10 Lizenzen stapelbar) und höchstens 100.000 in fünf Minuten; nicht lizenzierte Nutzung mit gepooltem Sockel von 25.000 je 24 Stunden. Die Tabellen enthalten Übergangswerte: Zahlen vor Verwendung an der Seite prüfen (unsicher). Quellen: https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations und https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/understand-limits.
* Ausführungszeit, Schleifen- und Aufruflimits, Durchsatz und Datenmengen je Aktion: Limits-Seite https://learn.microsoft.com/en-us/power-automate/limits-and-config (Einzelwerte hier nicht abgerufen: unsicher).
* Konnektor-Beschränkungen (Standard/Premium, DLP-Richtlinien), Komplexität großer Flows, Fehlerbehandlung muss ausgebaut werden.
* Keine Eingabeoberfläche; Flows sind kein Ersatz für eine Anwendung.

**Lizenzmodell und Kosten** (USD-Listenpreise, jährliche Zahlung, Änderungen vorbehalten; Suchtreffer-Zusammenfassung der Microsoft-Seiten, Abruf 2026-12-14; Einzelwerte vor Verwendung an der Preisseite prüfen):
* Power Automate Premium: etwa 15 USD je Nutzer und Monat (unbegrenzte Cloud-Flows, Premium-Konnektoren).
* Process: etwa 150 USD je Bot und Monat (nach den Preisseiten pro Bot, nicht pro Flow: Abweichung zur gängigen Bezeichnung „je Flow“ beachten).
* Pro Flow („per flow“): etwa 100 USD je Flow und Monat, Mindestabnahme 5; Child Flows brauchen keine zusätzliche Lizenz.
* Zusätzlich sind in Microsoft-365- und Power-Apps-Lizenzen eingeschränkte Flow-Rechte enthalten (Standard-Konnektoren, im Kontext der jeweiligen App). Genauer Umfang: Lizenzierungs-FAQ https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq (nicht im Einzelnen geprüft: unsicher).
* Eignung nach Projektklasse: Klasse H (Betriebskosten nahe null) nur, wenn vorhandene Lizenzen die benötigten Konnektoren abdecken; Premium-Konnektoren sind kostenpflichtig (Betriebskosten dann nicht nahe null, deutlich benennen).

## 2. Dokumentation

| Quelle | Link | Abrufdatum |
|---|---|---|
| Power Automate (Einstieg) | https://learn.microsoft.com/en-us/power-automate/ | 2026-12-14 |
| Erste Schritte mit Flows | https://learn.microsoft.com/en-us/power-automate/getting-started | 2026-12-14 |
| Flows in Lösungen | https://learn.microsoft.com/en-us/power-automate/overview-solution-flows | 2026-12-14 |
| Limits und Konfiguration | https://learn.microsoft.com/en-us/power-automate/limits-and-config | 2026-12-14 |
| Plattform-Limits verstehen (Anfragen/Aktionen) | https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/understand-limits | 2026-12-14 |
| Anfrage-Limits und Zuteilungen | https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations | 2026-12-14 |
| Entwicklungsrichtlinien | https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/ | 2026-12-14 |
| Besitz und Zugriff auf Flows | https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/understand-access-to-flows | 2026-12-14 |
| Cloud-Flow freigeben (Run-only) | https://learn.microsoft.com/en-us/power-automate/create-team-flows | 2026-12-14 |
| ALM und Lösungen (Power Platform) | https://learn.microsoft.com/en-us/power-platform/alm/ | 2026-12-14 |
| Umgebungsvariablen (Geheimnisse, Key Vault) | https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables-azure-key-vault-secrets | 2026-12-14 |
| Lizenzierung (FAQ) | https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq | 2026-12-14 |

Hinweis: Die Adressen `…/power-automate/error-handling`, `…/environments-overview` und `…/dlp-policy-intro` lieferten 404 und sind nicht zu verwenden; Seiten zu Fehlerbehandlung, Umgebungen und DLP beim Bau unter der aktuellen Adresse suchen (Ausdrücke der Workflow-Definitionssprache: Referenz in der Dokumentation zu Ausdrücken suchen).

Stand der Plattform: laufend aktualisiert, ohne feste Versionsnummer; maßgeblich ist der Abrufstand 2026-12-14.

## 3. Zugangsprüfung

Zu Beginn abfragen (nie die Werte festhalten):
* Umgebung und Lizenz (Abschnitt 1; Grundlagen in `tech-power-apps`).
* **Besitz und Identität der Verbindungen:** persönliche Konten, Dienstkonto oder Dienstprinzipal? Ein Flow läuft im Kontext von Hauptbesitzer, Run-only-Nutzer oder Process-Lizenz; Verbindungen sind davon unabhängig (Lizenzierungs-FAQ, Suchtreffer, Abruf 2026-12-14).
* Rechte für die Konnektoren, DLP-Richtlinien der Umgebung, Zugang zu den Zieldiensten.
* **Zugangsdaten nie im Flow oder Skill.** Geheimnisse über Umgebungsvariablen vom Typ „Secret“ mit Azure Key Vault als Speicher (einzig unterstützter Geheimnisspeicher; Tresor im selben Mandanten, Anbieter `PowerPlatform` in der Azure-Subscription registriert). Aus Flows wird der Wert über die Dataverse-Aktion `RetrieveEnvironmentVariableSecretValue` gelesen, nicht über den dynamischen Inhalt. Ein Text-Umgebungsvariable ist nicht verschlüsselt. Quelle: Umgebungsvariablen für Key-Vault-Geheimnisse, Abruf 2026-12-14. Zulässigkeit je Organisation klären.
* Wem gehört der Zugang (privat oder Organisation)? Im Projekt festhalten (`project-profile.md`).

Stand: Die Prüfung der Werkzeuge zu Power Platform steht noch aus (KI-Umsetzung 9 Nr. 5).

## 4. Prototyp, Entwicklung, Test

* **Entwicklung in Lösungen** in der Entwicklungsumgebung (Flows in Lösungen sind „solution-aware“: Umgebungsvariablen, Verbindungsreferenzen, Child Flows nutzbar). Flows nie direkt in Produktion ändern.
* **Namenskonventionen** (Beispiel): `<Modul> - <Auslöser> - <Zweck>`; Aktionen sprechend benennen.
* **Trigger-Bedingungen** setzen, damit Flows nicht unnötig laufen (Schleifenschutz, Filter auf Änderungen).
* **Wiederholungsrichtlinien** je Aktion bewusst wählen.
* **Fehlerbehandlung:** Bereiche (Scopes) „Try/Catch/Finally“ mit „Konfigurieren von Ausführen nach“ (Erfolg, Fehler, Zeitüberschreitung, übersprungen); einheitliches Fehlermuster mit Benachrichtigung und Protokolleintrag ohne Secrets.
* **Protokollierung:** Ausführungsverlauf, ggf. zentrale Protokolltabelle; Eingaben/Ausgaben sensibler Aktionen schützen (sichere Ein-/Ausgaben).
* **Test:** Testdaten und Testkonten; Ausführungsverlauf prüfen; Fehlerfälle gezielt auslösen (ungültige Eingabe, fehlende Rechte, Ziel nicht erreichbar); Rechte je Rolle testen (Abschnitt 6). Kein Test mit echten Daten im Prototyp.
* **Prototyp:** nur in der Entwicklungsumgebung, mit Testverbindungen; Dauer- und Mengenlimits (Abschnitt 1) vor Produktion mit realistischem Volumen abschätzen.

## 5. Bausteine

**Umsetzung.**
* **Wiederverwendbare Flows:** untergeordnete Flows (Child Flows) in Lösungen für wiederkehrende Aufgaben (Benachrichtigung, Protokollierung, Datenprüfung); Aufrufer übergeben Parameter. Eigenschaften der Child-Flow-Einbindung (Lösungspflicht, Aufrufidentität) sind beim Bau an der Dokumentation zu belegen: unsicher.
* **Konfiguration je Modul** über Umgebungsvariablen und Verbindungsreferenzen (je Umgebung austauschbar) statt fest eingetragener Werte.
* **Einheitliche Muster** für Fehlerbehandlung und Benachrichtigung (ein gemeinsamer Fehler-Bereich bzw. Child Flow).

**Erkennungsmerkmale für den `drift-checker`** (in der entpackten Lösung, `Workflows/*.json`, prüfbar):
1. Dieselbe Aktionsfolge (gleiche Aktionstypen und Ausdrücke) in mehreren Flows kopiert statt als Aufruf eines Child Flows (Aktion „Run a Child Flow“ fehlt).
2. Fest eingetragene URLs, E-Mail-Adressen, IDs (GUIDs), Listen-/Tabellennamen oder Schwellenwerte in Aktionseingaben statt `@parameters('...')`/Umgebungsvariable.
3. Flows außerhalb von Lösungen (Flow-Datei liegt nicht in der Lösung; in der Umgebung unter „Meine Flows“).
4. Flows ohne die vereinbarte Fehlerbehandlung (kein Scope mit `runAfter` auf `Failed`/`TimedOut`).

## 6. Rechtemodell

Flows haben keine eigene Datenhaltung. Die Zugriffsschicht liegt im Zieldienst (z.B. Dataverse-Sicherheitsrollen, siehe `tech-power-apps`); diese Annahme der Spezifikation entspricht TPL-09 (Verweis erlaubt).

**Zu klären und festzuhalten:**
* **Unter welcher Identität läuft der Flow?** Verbindung des Besitzers, Dienstkonto/Dienstprinzipal, oder „Bereitgestellt vom Run-only-Nutzer“ (nutzt die Verbindung des Aufrufers; eingebettete Verbindung nutzt das hinterlegte Konto und kann Daten erreichen, die der Aufrufer nicht direkt erreicht). Quelle: Run-only-Freigabe/Lizenzierungs-FAQ, Abruf 2026-12-14 (Suchtreffer). Run-only-Freigabe gilt für unterstützte Sofort-Flows; Run-only-Nutzer sehen keinen Ausführungsverlauf.
* **Wer darf starten, ändern, einsehen?** Besitzer, Mitbesitzer, Run-only-Nutzer, Lösungsrollen.
* **Risiko erweiterter Rechte durch Verbindungen:** Ein Flow mit privilegierter Verbindung kann mehr als jeder Aufrufer.

**Regel:** Ein Flow darf Daten nicht für einen Aufrufer lesen oder schreiben, den die Zugriffsschicht abweisen würde; Prüfung auf dem Server des Zieldienstes. Bei privilegierter Verbindung prüft der Flow die Berechtigung des Auslösers selbst und lehnt sonst ab.

**Erkennungsmerkmale für den `drift-checker`:**
1. Flow liest oder schreibt Fachdaten mit privilegierter oder persönlicher Verbindung (`connectionReferences` auf Besitzerkonto/Dienstkonto) ohne Prüfung der Berechtigung des Auslösers.
2. HTTP-Anfrage-Trigger (`Request`/„When an HTTP request is received“) ohne Authentifizierung oder Einschränkung der Aufrufer.
3. Flows, die Daten an Dritte oder externe Dienste weiterleiten (HTTP-Aktion/Konnektor zu externer Adresse, E-Mail an externe Empfänger, die nicht im Konzept stehen).
4. Verbindungen eines ausgeschiedenen oder privaten Kontos (Besitzer nicht mehr aktiv, persönliche Adresse als Verbindungskonto).

## 7. Schemaänderungen und Rollback

* **Nicht in Produktion direkt ändern:** Änderung über Lösungsversion (Entwicklung, Test, Produktion; siehe `tech-power-apps`, Abschnitt 7).
* **Schnittstellen rückwärtsverträglich:** Trigger-Eingaben und Child-Flow-Parameter nur um optionale Parameter erweitern; alte erst entfernen, wenn alle Aufrufer umgestellt sind.
* **Bei Dataverse-Schemaänderungen** Reihenfolge nach `tech-power-apps` (Spalten ergänzen, Flows/Apps umstellen, alte Spalten später entfernen).
* **Rollback:** frühere Lösungsversion einspielen (Upgrade-Verfahren siehe `tech-power-apps`); Flows deaktivieren statt löschen; laufende Instanzen beachten (sie laufen mit der Definition weiter, mit der sie gestartet wurden: Verhalten beim Bau belegen, unsicher).
* **Möglichkeiten und Grenzen** der Wiederherstellung (Versionsverlauf eines Flows, Umgebungssicherung) mit Datum und Quelle belegen; hier nicht geprüft: unsicher.

## 8. Fallstricke, Beispiele, Prüffragen

**Fallstricke.**
* Schleifen und Limits: „Apply to each“ verbraucht Aktionskontingent je Durchlauf; Gesamtverbrauch hochrechnen.
* Trigger-Schleifen: Flow ändert den Datensatz, der ihn auslöst; Trigger-Bedingung oder Änderungsfilter.
* Ablauf von Verbindungen (Kennwortwechsel, Konto gesperrt) und Besitzerwechsel: Flow fällt aus.
* Parent und Child nutzen dasselbe Lizenzkontext-Limit (Lizenzierungs-FAQ, Suchtreffer).
* Umgebungsvariable vom Typ Secret erscheint nicht im dynamischen Inhalt.
* Ausdrücke der Workflow-Definitionssprache sind typempfindlich (Zeichenfolge/Zahl/Datum).

**Beispiel (neutral, erfunden).** Geplanter Flow „Erinnerung offene Aufgaben“: täglich 07:00, liest über Dienstkonto-Verbindung die Tabelle `Aufgabe` (Filter Status offen, fällig heute), ruft den Child Flow `Benachrichtigung senden` mit Empfänger und Text auf; Fehler-Bereich schreibt in die Protokolltabelle; Absenderadresse und Schwelle liegen in Umgebungsvariablen.

**Prüffragen für den `technology-expert`.**
1. Welche Konnektoren sind nötig, und sind sie Standard oder Premium?
2. Welche Identität nutzen die Verbindungen, und wer besitzt sie?
3. Reichen die Anfrage-Kontingente für das erwartete Volumen?
4. Welche Prüfung der Berechtigung des Auslösers findet statt?
5. Wie wird zurückgerollt, und was geschieht mit laufenden Instanzen?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-04 |
