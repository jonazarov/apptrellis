---
name: tech-power-automate
description: "Fachwissen zu Microsoft Power Automate: Cloud-Flows, Trigger, Konnektoren, Genehmigungen, Child Flows, Lösungen; Abläufe, Benachrichtigungen, Synchronisation, Integration. Desktop-Flows nur abgegrenzt."
status: draft
version: 0.2.0
date: 2026-12-15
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
* **Anfrage-Kontingente:** Je Lizenz gilt ein Tageskontingent an Power-Platform-Anfragen (Aktionen); die Höhe hängt vom Lizenzplan ab und ändert sich. Für den Entwurf zählt: Das Gesamtvolumen (Aktionen je Durchlauf mal Durchläufe) ist hochzurechnen und gegen das aktuelle Kontingent zu prüfen (Quellen „Anfrage-Limits“ und „Plattform-Limits“ in Abschnitt 2).
* Ausführungszeit, Schleifen- und Aufruflimits, Durchsatz und Datenmengen je Aktion: Seite „Limits und Konfiguration“ (Abschnitt 2), beim Bau aktuell prüfen.
* Konnektor-Beschränkungen (Standard/Premium, DLP-Richtlinien), Komplexität großer Flows, Fehlerbehandlung muss ausgebaut werden.
* Keine Eingabeoberfläche; Flows sind kein Ersatz für eine Anwendung.

**Lizenzmodell und Kostentreiber** (Beträge, Pläne und Kontingente stehen nicht im Skill; aktuell über die Quellen „Preise und Lizenzbedingungen“ in Abschnitt 2 abrufen):
* Art: Abonnement je Nutzer (Premium-Konnektoren), Abonnement je Bot (Process) oder je Flow; in Microsoft-365- und Power-Apps-Lizenzen sind eingeschränkte Flow-Rechte (Standard-Konnektoren, im Kontext der App) enthalten.
* Kostentreiber: Premium-Konnektoren, Anzahl der Nutzer bzw. Flows, Anfragevolumen über das Kontingent hinaus, Child-Flow-Aufrufe im selben Lizenzkontext.
* Eignung nach Projektklasse: Klasse H (Betriebskosten nahe null) nur, wenn vorhandene Lizenzen die benötigten Konnektoren abdecken; Premium-Konnektoren sind kostenpflichtig (Betriebskosten dann nicht nahe null, deutlich benennen).

## 2. Dokumentation

Quellenverzeichnis. Tagesaktuelle Angaben (Preise, Kontingente, Versionen, Sicherheitshinweise) stehen nicht im Skill, sondern werden über die Pflichtzeilen abgerufen und in der Projektdokumentation mit Abrufdatum festgehalten.

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| Preise und Lizenzbedingungen (Lizenzierung FAQ) | Lizenzbedingungen, Planarten, Rechte in M365-/Power-Apps-Lizenzen | https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq | 2026-12-15 |
| Preise und Lizenzbedingungen (Preisseite) | aktuelle Preise der Power-Automate-Pläne | https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing | 2026-12-15 (automatisierter Abruf: 403, nicht geprüft) |
| Versionen und Unterstützung (Neuerungen) | Neuerungen, Änderungen, Veralten von Funktionen | https://learn.microsoft.com/en-us/power-automate/whats-new | 2026-12-15 |
| Versionen und Unterstützung (Release-Pläne) | geplante Änderungen der Power Platform | https://learn.microsoft.com/en-us/power-platform/release-plan/ | 2026-12-15 |
| Sicherheitshinweise (Security Update Guide) | offene Sicherheitshinweise zu Microsoft-Produkten | https://msrc.microsoft.com/update-guide | 2026-12-15 |
| Sicherheitshinweise (Power-Platform-Sicherheit) | Sicherheitsüberblick der Plattform | https://learn.microsoft.com/en-us/power-platform/admin/security/ | 2026-12-15 |
| Power Automate (Einstieg) | Überblick | https://learn.microsoft.com/en-us/power-automate/ | 2026-12-14 |
| Erste Schritte mit Flows | Flow-Arten, Aufbau | https://learn.microsoft.com/en-us/power-automate/getting-started | 2026-12-14 |
| Flows in Lösungen | solution-aware Flows | https://learn.microsoft.com/en-us/power-automate/overview-solution-flows | 2026-12-14 |
| Limits und Konfiguration | Laufzeit-, Schleifen-, Durchsatzlimits | https://learn.microsoft.com/en-us/power-automate/limits-and-config | 2026-12-14 |
| Plattform-Limits verstehen (Anfragen/Aktionen) | Aktionskontingent, Hochrechnung | https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/understand-limits | 2026-12-14 |
| Anfrage-Limits und Zuteilungen | Kontingente je Lizenz | https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations | 2026-12-14 |
| Entwicklungsrichtlinien | Muster, Fehlerbehandlung | https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/ | 2026-12-14 |
| Besitz und Zugriff auf Flows | Besitzer, Mitbesitzer, Run-only | https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/understand-access-to-flows | 2026-12-14 |
| Cloud-Flow freigeben (Run-only) | Freigabe, Identität der Verbindung | https://learn.microsoft.com/en-us/power-automate/create-team-flows | 2026-12-14 |
| ALM und Lösungen (Power Platform) | Lösungen, Umgebungen | https://learn.microsoft.com/en-us/power-platform/alm/ | 2026-12-14 |
| Umgebungsvariablen (Geheimnisse, Key Vault) | Secrets in Flows | https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables-azure-key-vault-secrets | 2026-12-14 |

Hinweis: Die Adressen `…/power-automate/error-handling`, `…/environments-overview` und `…/dlp-policy-intro` lieferten 404 und sind nicht zu verwenden; Seiten zu Fehlerbehandlung, Umgebungen und DLP beim Bau unter der aktuellen Adresse suchen (Ausdrücke der Workflow-Definitionssprache: Referenz in der Dokumentation zu Ausdrücken suchen).

## 3. Zugangsprüfung

Zu Beginn abfragen (nie die Werte festhalten):
* Umgebung und Lizenz (Lizenzquellen in Abschnitt 2; Grundlagen in `tech-power-apps`).
* **Besitz und Identität der Verbindungen:** persönliche Konten, Dienstkonto oder Dienstprinzipal? Ein Flow läuft im Kontext von Hauptbesitzer, Run-only-Nutzer oder Process-Lizenz; Verbindungen sind davon unabhängig (Lizenzierung FAQ, Abschnitt 2).
* Rechte für die Konnektoren, DLP-Richtlinien der Umgebung, Zugang zu den Zieldiensten.
* **Zugangsdaten nie im Flow oder Skill.** Geheimnisse über Umgebungsvariablen vom Typ „Secret“ mit Azure Key Vault als Speicher (einzig unterstützter Geheimnisspeicher; Tresor im selben Mandanten, Anbieter `PowerPlatform` in der Azure-Subscription registriert). Aus Flows wird der Wert über die Dataverse-Aktion `RetrieveEnvironmentVariableSecretValue` gelesen, nicht über den dynamischen Inhalt. Ein Text-Umgebungsvariable ist nicht verschlüsselt. Quelle: Umgebungsvariablen für Key-Vault-Geheimnisse (Abschnitt 2). Zulässigkeit je Organisation klären.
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
* **Prototyp:** nur in der Entwicklungsumgebung, mit Testverbindungen; Dauer- und Mengenlimits (Limits-Quellen in Abschnitt 2) vor Produktion mit realistischem Volumen abschätzen.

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
* **Unter welcher Identität läuft der Flow?** Verbindung des Besitzers, Dienstkonto/Dienstprinzipal, oder „Bereitgestellt vom Run-only-Nutzer“ (nutzt die Verbindung des Aufrufers; eingebettete Verbindung nutzt das hinterlegte Konto und kann Daten erreichen, die der Aufrufer nicht direkt erreicht). Quelle: Run-only-Freigabe und Lizenzierung FAQ (Abschnitt 2). Run-only-Freigabe gilt für unterstützte Sofort-Flows; Run-only-Nutzer sehen keinen Ausführungsverlauf.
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
* **Möglichkeiten und Grenzen** der Wiederherstellung (Versionsverlauf eines Flows, Umgebungssicherung) beim Bau über Abschnitt 2 belegen.

## 8. Fallstricke, Beispiele, Prüffragen

**Fallstricke.**
* Schleifen und Limits: „Apply to each“ verbraucht Aktionskontingent je Durchlauf; Gesamtverbrauch hochrechnen.
* Trigger-Schleifen: Flow ändert den Datensatz, der ihn auslöst; Trigger-Bedingung oder Änderungsfilter.
* Ablauf von Verbindungen (Kennwortwechsel, Konto gesperrt) und Besitzerwechsel: Flow fällt aus.
* Parent und Child nutzen dasselbe Lizenzkontext-Limit (Lizenzierung FAQ, Abschnitt 2).
* Umgebungsvariable vom Typ Secret erscheint nicht im dynamischen Inhalt.
* Ausdrücke der Workflow-Definitionssprache sind typempfindlich (Zeichenfolge/Zahl/Datum).

**Beispiel (neutral, erfunden).** Geplanter Flow „Erinnerung offene Aufgaben“: täglich 07:00, liest über Dienstkonto-Verbindung die Tabelle `Aufgabe` (Filter Status offen, fällig heute), ruft den Child Flow `Benachrichtigung senden` mit Empfänger und Text auf; Fehler-Bereich schreibt in die Protokolltabelle; Absenderadresse und Schwelle liegen in Umgebungsvariablen.

**Prüffragen für den `technology-expert`.**
1. Welche Konnektoren sind nötig, und sind sie Standard oder Premium?
2. Welche Identität nutzen die Verbindungen, und wer besitzt sie?
3. Reichen die aktuellen Anfrage-Kontingente (Abschnitt 2) für das erwartete Volumen?
4. Welche Prüfung der Berechtigung des Auslösers findet statt?
5. Wie wird zurückgerollt, und was geschieht mit laufenden Instanzen?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-04 |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
