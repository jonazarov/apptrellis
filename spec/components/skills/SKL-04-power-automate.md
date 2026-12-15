---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-04 Technologie-Skill Microsoft Power Automate

Ziel in `plugin/`: `skills/tech-power-automate/SKILL.md` (Skill-Name `tech-power-automate`).

## Zweck

Fachwissen zu Microsoft Power Automate (Cloud-Flows: automatisiert, sofort, geplant; Desktop-Flows nur abgrenzend) als Automatisierung zwischen Diensten und als Ergänzung zu Power Apps.

## Quellen

* KI-Umsetzung: 3.5, 3.5.1 (Eintrag Microsoft Power Automate). Konzept: Baustein-Katalog, Rechtemodell, Phase 2.
* TPL-09 (Name `tech-power-automate`), AGT-06, CMD-15, SKL-03 (gemeinsame Plattformthemen).

## Auslöser und Voraussetzungen

* Übergabe, wenn Abläufe, Benachrichtigungen, Genehmigungen, Datenübertragungen oder Zeitpläne als Flows umgesetzt werden sollen.
* Frontmatter `description`: Power Automate, Cloud-Flow, Trigger, Konnektor, Genehmigung, Lösung; steuert das Laden.
* Abgrenzung: `tech-power-apps` (Oberfläche und Dataverse-Sicherheit; Flows werden aus Apps aufgerufen), `tech-atlassian-automation` (Automatisierung in Atlassian-Produkten), `tech-powershell`/`tech-python` (Skripte statt Low-Code). Umgebungen, Lösungen und Datenverlustprävention: Verweis auf SKL-03/`tech-power-apps`, hier nur Flow-spezifisch.

## Eingaben

* Pflichtlektüre beim Bau: TPL-09, KI-Umsetzung 3.5/3.5.1, diese Spezifikation. Nachschlagen: offizielle Dokumentation.

## Zu behandelnde Themen je Inhaltspunkt

1. **Einsatzgebiet.** Flow-Arten (automatisiert, sofort, geplant; Business-Process-Flows nur Verweis), geeignete Aufgaben (Benachrichtigung, Genehmigung, Synchronisation, Integration), Grenzen (Ausführungs- und Aufruflimits, Durchsatz, Laufzeit, Konnektor-Beschränkungen, Fehlerbehandlung, Komplexität großer Flows, Datenmengen). Art des Lizenzmodells (Standard/Premium-Konnektoren, Lizenz je Nutzer, je Flow bzw. je Bot bei Process) und Kostentreiber, ohne Beträge, Pläne und Kontingentzahlen; Eignung nach Projektklasse.
2. **Dokumentation.** Einstieg, Konnektoren, Limits und Konfiguration, Lösungen, Umgebungen, Datenverlustprävention, Ausdrucks- (Workflow-Definitions-)Sprache; als Quellenverzeichnis (Quelle, Beantwortet, Link, Abrufdatum) mit Pflichtzeilen für Preise und Lizenzbedingungen, Versionen und Unterstützung (Neuerungen, Release-Pläne) und Sicherheitshinweise.
3. **Zugangsprüfung.** Umgebung und Lizenz, Besitz und Identität der Verbindungen (persönliche Konten, Dienstkonto, Dienstprinzipal), Rechte für Konnektoren, Datenverlustprävention-Richtlinien, Zugang zu den Zieldiensten; Zugangsdaten nie im Flow oder Skill (Secrets über Umgebungsvariablen vom Typ Secret/Schlüsseltresor, Zulässigkeit je Organisation klären); Zugang gehört privat oder der Organisation. Werkzeuge zu Power Platform sind noch nicht geprüft (KI-Umsetzung 9 Nr. 5).
4. **Prototyp, Entwicklung, Test.** Entwicklung in Lösungen in der Entwicklungsumgebung, Namenskonventionen als Beispiel, Trigger-Bedingungen, Wiederholungsrichtlinien, Bereiche (Scopes) mit Fehlerbehandlung (Konfigurieren von „Ausführen nach“), Protokollierung, Testen mit Testdaten und Testkonten, Ausführungsverlauf, Fehlerfälle gezielt auslösen; Test der Rechte je Rolle; kein Test mit echten Daten im Prototyp.
5. **Bausteine.** Wiederverwendbare Flows (untergeordnete Flows/Child Flows in Lösungen), Konnektor-Verbindungsreferenzen und Umgebungsvariablen als Konfiguration je Modul statt fest eingetragener Werte, einheitliche Fehlerbehandlungs- und Benachrichtigungsmuster. Erkennungsmerkmale für den `drift-checker`: dieselbe Logik in mehreren Flows kopiert statt als Child Flow; fest eingetragene URLs, Adressen, IDs oder Schwellenwerte statt Umgebungsvariablen; Flows außerhalb von Lösungen; Flows ohne die vereinbarte Fehlerbehandlung.
6. **Rechtemodell.** Flows haben keine eigene Datenhaltung; die Zugriffsschicht liegt im Zieldienst (z.B. Dataverse-Sicherheitsrollen). Zu behandeln: unter welcher Identität ein Flow läuft (Verbindung des Besitzers, Dienstkonto, „Ausführen als“), wer einen Flow starten, ändern und einsehen darf (Besitzer, Mitbesitzer, Lösungsrollen), Risiko erweiterter Rechte durch Verbindungen. Regel: Ein Flow darf Daten nicht für einen Aufrufer lesen oder schreiben, den die Zugriffsschicht abweisen würde; Prüfung auf dem Server der Zieldienste. Erkennungsmerkmale: Flow liest/schreibt Fachdaten mit privilegierter oder persönlicher Verbindung ohne Prüfung der Berechtigung des Auslösers; HTTP-Trigger ohne Authentifizierung/Einschränkung; Flows, die Daten an Dritte oder externe Dienste weiterleiten; Verbindungen eines ausgeschiedenen oder privaten Kontos.
7. **Schemaänderungen und Rollback.** Flows nicht in Produktion direkt ändern; Änderung über Lösungsversion; Schnittstellen von Child Flows und Trigger-Eingaben rückwärtsverträglich (neue optionale Parameter, alte erst später entfernen); bei Dataverse-Schemaänderungen Reihenfolge mit SKL-03; Rollback durch Einspielen der früheren Lösungsversion, Flows deaktivieren statt löschen; laufende Instanzen beachten; Möglichkeiten und Grenzen über das Quellenverzeichnis belegen.

Kann-Abschnitte: Fallstricke (Schleifen und Limits, Triggerschleifen, Ablauf von Verbindungen, Besitzerwechsel), neutrale Beispiele, Prüffragen.

## Offizielle Dokumentation (Einstiegs-URLs)

Einstiegs-URLs für das Quellenverzeichnis, geprüft am 2026-12-14 (HTTP-Abruf erfolgreich, Inhalt nicht im Einzelnen geprüft); Pflichtquellen für Preise, Versionen und Sicherheitshinweise kommen hinzu, geprüft 2026-12-15:

* https://learn.microsoft.com/en-us/power-automate/ (Einstieg)
* https://learn.microsoft.com/en-us/power-automate/getting-started (Einstieg Flows)
* https://learn.microsoft.com/en-us/power-automate/overview-solution-flows (Flows in Lösungen)
* https://learn.microsoft.com/en-us/power-automate/limits-and-config (Limits)
* https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/ (Entwicklungsrichtlinien)
* https://learn.microsoft.com/en-us/power-platform/alm/ (ALM, Lösungen)
* https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq (Lizenzierung)
* https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing (Preise; automatisierter Abruf 2026-12-15: 403, nicht geprüft)
* https://learn.microsoft.com/en-us/power-automate/whats-new (Versionen und Unterstützung)
* https://msrc.microsoft.com/update-guide (Sicherheitshinweise)

Nicht geprüft bzw. nicht auffindbar (Annahme: Seiten zu Fehlerbehandlung, Umgebungen und Datenverlustprävention beim Bau unter der aktuellen Adresse suchen): die Adressen `…/power-automate/error-handling`, `…/power-automate/environments-overview` und `…/power-automate/dlp-policy-intro` lieferten Fehler 404 und sind nicht zu verwenden.

## Ergebnisse

* `plugin/skills/tech-power-automate/SKILL.md` mit Frontmatter, Kopf nach TPL-02 und den sieben Abschnitten; Status `draft`.

## Regeln und Grenzen

* TPL-09 Abschnitt 6. Keine Mandanten-, Umgebungs- oder Lizenzangaben einer Organisation. Der Skill fasst die öffentliche Dokumentation nicht zusammen und enthält keine tagesaktuellen Angaben (Preise und Lizenzbedingungen, Versionen und Unterstützungszeiträume, Sicherheitshinweise); sie werden bei Bedarf über das Quellenverzeichnis (Abschnitt 2) abgerufen (KI-Umsetzung 3.5).

## Abnahme

* Alle sieben Abschnitte vorhanden; Identität der Verbindungen, Child Flows, Umgebungsvariablen und Lösungen werden behandelt.
* Abschnitt 5 und 6 enthalten je mindestens ein konkretes Erkennungsmerkmal für den `drift-checker`.
* Abschnitt 1 nennt Art des Lizenzmodells und Kostentreiber; Abschnitt 2 ist ein Quellenverzeichnis mit Pflichtzeilen für Preise und Lizenzbedingungen, Versionen und Unterstützung, Sicherheitshinweise. Keine Preise, Kontingent- oder Limitzahlen aus Lizenzplänen, Versionsstände oder Sicherheitshinweise im Skill (KI-Umsetzung 3.5).
* Abgrenzung zu Power Apps und Atlassian-Automatisierung im Skill.
* Keine Secrets oder Organisationsdaten.

## Annahmen und offene Punkte

* Annahme: Desktop-Flows (RPA) werden nur abgegrenzt, nicht vertieft.
* Annahme: Abschnitt 6 nennt die Zugriffsschicht des Zieldienstes statt einer eigenen (TPL-09 erlaubt Verweis).
* Offen: Zugangsprüfung zu Power Platform (KI-Umsetzung 9 Nr. 5).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Lizenzarten |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
