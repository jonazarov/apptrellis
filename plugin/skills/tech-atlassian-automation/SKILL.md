---
name: tech-atlassian-automation
description: "Fachwissen zu Automatisierungsregeln in Jira und Confluence ohne eigenen Code: Trigger, Bedingung, Aktion, Smart Value, Web-Anfrage, eingehender Webhook. Nicht für REST aus eigenem Code (tech-atlassian-rest-api)."
status: draft
version: 0.2.0
date: 2026-12-15
---
<!-- spec: SKL-08 -->

# Atlassian Automatisierungen

Automatisierungsregeln („Flows“, früher „Rules“) in Jira und Confluence: Trigger, Bedingung, Aktion, ohne eigenen Code. Schwerpunkt **Atlassian Cloud**; Data Center nur, soweit belegt.

Abgrenzung:

* Zugriff aus eigenem Code über REST: `tech-atlassian-rest-api`.
* Programmiersprachen: nicht Gegenstand; Smart-Value-Ausdrücke gehören zu diesem Skill.

**Entscheidungshilfe „Regel in Atlassian oder Code über REST“:**

| Frage | Ja: Regel in Atlassian | Ja: Code über REST (`tech-atlassian-rest-api`) |
|---|---|---|
| Läuft der Ablauf nur innerhalb von Jira/Confluence (Status, Zuweisung, Verknüpfung, Benachrichtigung)? | Regel | |
| Braucht der Ablauf Berechnung, Schleifen über viele Objekte, Zustand, Fremdsysteme mit Logik? | | Code |
| Soll der Ablauf versioniert, getestet und per Pipeline ausgerollt werden? | | Code (Regeln: nur Export, Abschnitt 7) |
| Grenzen (Schritte, Laufzeit, Komponenten je Regel) reichen? | Regel | sonst Code |
| Soll ein eigener Dienst angestoßen werden? | Regel mit Web-Anfrage → Dienst | oder Webhook von Jira |

Faustregel: Was als kleine Regel abbildbar ist, wird in Atlassian gebaut; Logik, die Berechnung, Test oder Versionierung braucht, wird im Code über REST gebaut. Übergabe: Regel sendet „Web-Anfrage“ an den eigenen Dienst oder der Dienst löst eine Regel über den eingehenden Webhook aus (Abschnitt 4, 6).

## Inhalt

1. [Einsatzgebiet](#1-einsatzgebiet)
2. [Dokumentation](#2-dokumentation)
3. [Zugangsprüfung](#3-zugangsprüfung)
4. [Prototyp, Entwicklung, Test](#4-prototyp-entwicklung-test)
5. [Bausteine](#5-bausteine)
6. [Rechtemodell](#6-rechtemodell)
7. [Schemaänderungen und Rollback](#7-schemaänderungen-und-rollback)
8. [Fallstricke, Beispiel, Prüffragen](#8-fallstricke-beispiel-prüffragen)
9. [Änderungsprotokoll](#9-änderungsprotokoll)

## 1. Einsatzgebiet

**Einsatz:** wiederkehrende Abläufe ohne eigenen Code: Statusübergänge, Zuweisungen, Kommentare, Verknüpfungen, Benachrichtigungen (E-Mail, Slack, Microsoft Teams), Anlegen von Vorgängen, Unteraufgaben, Seiten, Versionen, Web-Anfragen (Quelle 4). Geeignet gegenüber Code, wenn die Entscheidungsfragen oben für „Regel“ sprechen.

**Stärken:** keine eigene Laufzeit, Bearbeitung durch Projektverantwortliche, Vorlagen, Smart Values für dynamische Werte (Quelle 5).

**Grenzen (Cloud, Quelle 3):**

* Begrenzte Zahl von Komponenten (Bedingungen, Verzweigungen, Aktionen) je Regel, in der Größenordnung von 65; größere Abläufe in kleine Regeln teilen.
* Grenzen für Verarbeitungszeit, Objekte je Regellauf, Abruf je Verzweigung und gleichzeitige Regeln (je Plan verschieden); bei Überschreitung wird die Regel gedrosselt oder deaktiviert. Aktuelle Werte über Quelle 3.
* Schleifenerkennung: Nach mehreren schnellen Selbst- oder Fremdauslösungen stoppt der Lauf mit Status `LOOP`.
* Nicht auf der Grenzenseite genannt: Grenzen und Zeitüberschreitung der Web-Anfrage, Audit-Aufbewahrung, Grenzen des eingehenden Webhooks (nicht verifiziert).
* Keine Versionsverwaltung im Sinne von Code; eingeschränkter Test (Abschnitt 4); Verfügbarkeit von Auslösern und Aktionen je Variante (Cloud, Data Center) verschieden (Quelle 6).

**Data Center:** Automatisierung für Data Center besitzt eigene Dokumentation und teilweise andere Regeln, etwa die Einschränkung der Akteurwahl in neueren Versionen von Automation for Jira (Quelle 8, nur Suchergebnis). Ende der Laufzeit von Data Center: siehe `tech-atlassian-rest-api`, Quelle 12. Aussagen unten gelten für Cloud, wenn nicht anders vermerkt.

**Lizenzmodell und Kostentreiber:**

* Abrechnung nach Ausführungen („Schritte“): ausgeführte Trigger, Bedingungen, Aktionen, Verzweigungen und Schleifen zählen; Systemschritte und manche Läufe zählen nicht (Quelle 2). Je Plan ist ein monatliches Kontingent enthalten, das in der Organisation gebündelt gilt; bei aktivierter Mehrverbrauch-Abrechnung wird darüber hinaus berechnet, sonst stoppen Regeln bis zum Monatsende. Kontingente, Preise und Zählregeln ändern sich: aktuell über Quellen 2, 7 und 14.
* Kostentreiber: Benutzerzahl und Plan (bestimmen das Kontingent), Häufigkeit der Trigger, Zahl der Schritte je Lauf (auch Bedingungen, die „false“ ergeben, zählen als Schritt), Mehrfachauslösung und Schleifen.
* Eignung: Klasse H (Betriebskosten nahe null) nur, wenn das Kontingent des kostenlosen Plans für die erwartete Zahl der Läufe reicht; bei Regeln mit häufigem Trigger gering. Audit-Protokolle sind in niedrigen Plänen eingeschränkt oder fehlen (Quelle 7), das erschwert die Fehlersuche; Eignung für H daher eingeschränkt.

## 2. Dokumentation

Quellenverzeichnis. Preise, Kontingente, Versionen und Sicherheitshinweise stehen nicht im Skill; sie werden bei Bedarf über die Pflichtzeilen abgerufen. Bezug der Bauweise: Atlassian Cloud; Data Center nur als Hinweis, nicht geprüft.

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| Quelle 2: Preise und Lizenzbedingungen: Wie die Nutzung berechnet wird | Zählregeln, Kontingente je Plan, Mehrverbrauch | https://support.atlassian.com/cloud-automation/docs/how-is-my-usage-calculated/ | 2026-12-14 |
| Quelle 7: Preise und Lizenzbedingungen: Jira-Cloud-Pläne | Planumfang, Funktionen je Plan | https://support.atlassian.com/jira-cloud-administration/docs/explore-jira-cloud-plans/ | 2026-12-14 |
| Quelle 14: Preise und Lizenzbedingungen: Jira Preisseite | Preise je Benutzer und Stufe | https://www.atlassian.com/software/jira/pricing | 2026-12-15 (Titel abrufbar, Inhalt gekürzt) |
| Quelle 15: Versionen und Unterstützung: Jira Cloud Änderungsprotokoll | Änderungen und Abkündigungen (auch zur Automation-REST-API) | https://developer.atlassian.com/cloud/jira/platform/changelog/ | 2026-12-14 |
| Quelle 16: Sicherheitshinweise: Atlassian Security Advisories | offene Sicherheitshinweise | https://www.atlassian.com/trust/security/advisories | 2026-12-15 (abrufbar, Inhalt gekürzt) |
| Quelle 1: Atlassian Cloud Automation, Einstieg | Überblick, Unterseiten | https://support.atlassian.com/cloud-automation/ | aus SKL-08 übernommen, nicht geprüft |
| Quelle 3: Dienstgrenzen der Automatisierung | Grenzen je Regel und Plan | https://support.atlassian.com/cloud-automation/docs/automation-service-limits/ | 2026-12-14 |
| Quelle 4: Aktionen (u.a. Web-Anfrage) | Aktionen, Web-Anfrage | https://support.atlassian.com/cloud-automation/docs/jira-automation-actions/ | 2026-12-14 |
| Quelle 5: Smart Values | Syntax und Funktionen | https://support.atlassian.com/cloud-automation/docs/what-are-smart-values/ | 2026-12-14 |
| Quelle 6: Unterschiede Jira Server und Cloud | Unterschiede der Varianten | https://support.atlassian.com/cloud-automation/docs/differences-between-automation-in-jira-server-and-jira-cloud/ | nicht geprüft |
| Quelle 8: Akteur und Rechte | Akteur, Berechtigungsfehler | https://support.atlassian.com/jira/kb/automation-error-actor-does-not-have-permission-to-view/ | 2026-12-14 (nur Suchzusammenfassung) |
| Quelle 9: Regeln importieren und exportieren | Export, Import, Grenzen | https://support.atlassian.com/cloud-automation/docs/import-and-export-jira-automation-rules/ | 2026-12-14 |
| Quelle 10: Eingehenden Webhook prüfen | Prüfung des Webhook-Triggers | https://support.atlassian.com/automation/kb/check-if-the-incoming-webhook-trigger-in-an-automation-rule-is-correct/ | 2026-12-14 (nur Suchzusammenfassung) |
| Quelle 11: Auslöser (Trigger) | Verfügbare Trigger | https://support.atlassian.com/cloud-automation/docs/jira-automation-triggers/ | nicht geprüft |
| Quelle 12: Jira-Automation-Einstieg (Administration) | Einstieg für Administratoren | https://support.atlassian.com/jira-cloud-administration/docs/get-started-with-jira-automation/ | nicht geprüft |
| Quelle 13: Automation Data Center | Dokumentation Data Center | https://confluence.atlassian.com/automation | nicht geprüft |

Fehlgeschlagene Seiten (404 am 2026-12-14): `…/cloud-automation/docs/configure-the-incoming-webhook-trigger/`, `…/cloud-automation/docs/understand-the-automation-rule-actor/`. Nicht verwenden.

## 3. Zugangsprüfung

Zu Beginn im Projekt abzufragen:

1. Cloud oder Data Center.
2. Berechtigung zum Anlegen von Regeln: Projektadministration für projektbezogene, Site-Administration für globale Regeln; Rechte für Import und Export: nur globale Administratoren (Quelle 9).
3. Testprojekt getrennt von Produktion.
4. Plan und seine Grenzen (Schritte je Monat, gleichzeitige Regeln; aktuell über Quellen 2 und 3 abzurufen) und ob Mehrverbrauch zugelassen ist.
5. Werkzeuge: **Prüfung offen** (KI-Umsetzung 9 Nr. 5 nennt Atlassian nicht); im Rückbericht als offen kennzeichnen.

Wem Zugang und Plan gehören (privat oder Organisation), ist im Projekt festzuhalten (`project-profile.md`). Keine Zugangsdaten im Skill.

**Bei fehlendem Zugang:** Regeln werden als Beschreibung entworfen (Trigger, Bedingung, Aktion, Parameter, Akteur, Grenzen), nicht angelegt; Meldung im Rückbericht.

## 4. Prototyp, Entwicklung, Test

**Prototyp:** Regel im Testprojekt, nur synthetische Vorgänge.

**Entwicklung:**

* Jede Regel beschreiben mit: Auslöser, Bedingung, Aktion, Parameter, Akteur, erwartete Schritte je Lauf (Kosten, Abschnitt 1).
* Kleine Regeln statt einer großen (Grenze der Komponenten je Regel, Fehlersuche).
* **Schleifen und Mehrfachauslösung:** Regel löst durch eigene Änderung sich selbst aus; Atlassian stoppt nach mehreren schnellen Auslösungen (`LOOP`, wird als Schritt berechnet, Quelle 2); Bedingung „nur wenn Feld sich ändert“ und Regel-Option zur Verhinderung der Selbstauslösung verwenden (Option nicht verifiziert, Name in der Oberfläche prüfen).
* **Fehlerbehandlung:** Wenn eine Aktion scheitert, endet der Lauf mit Status `FAILURE` oder `SOME_ERRORS`; Benachrichtigung bei Fehlern einrichten.
* **Smart Values:** Schreibweise `{{issue.summary}}`, Funktionen mit Klammern (`{{now.plusDays(5)}}`), Listenschleifen `{{#issue.comments}}…{{/}}`, Vorgabewert `{{wert|"Standard"}}` (Quelle 5). Variablen über die Aktion „Create variable“.
* **Web-Anfrage:** sendet eine Anfrage an ein anderes System; nur bestimmte Ports erlaubt (Liste in Quelle 4); Datenformate Jira, Automation oder eigen; Werte können als versteckt markiert werden und gehen beim Duplizieren, Export und Import verloren; wer die Regel bearbeiten darf, kann sie umstellen (Quelle 4). Das Netz des Ziels muss Anfragen von Atlassian zulassen; globale Administratoren können Domänen einschränken.
* **Eingehender Webhook:** Geheimnis im Header `X-Automation-Webhook-Token` oder als letztes Pfadsegment, wenn der Absender keinen Header setzen kann; die Antwort ist laut Zusammenfassung von Atlassian unabhängig von Fehlern 200, daher Prüfung im Audit-Protokoll (Quelle 10, nur Suchzusammenfassung, nicht verifiziert).

**Test:**

* Testlauf im Testprojekt mit synthetischen Vorgängen, Prüfung über das **Audit-Protokoll** der Regel (Schritte, Status). In niedrigen Plänen können Audit-Protokolle des Produkts fehlen (Quelle 7; ob das auch das Regel-Protokoll betrifft: nicht verifiziert).
* Grenzfälle: Mehrfachauslösung, fehlende Felder, leere Smart Values, nicht berechtigter Akteur, Grenzwert Schritte.
* Eigene Oberflächentests entfallen.

## 5. Bausteine

**Umsetzung:**

* **Regelvorlagen** (Aufbau je Anwendungsfall) und **Parameter** als wiederverwendbare Bausteine: Projektschlüssel, Feldnamen, Adressen, Empfänger über Variablen und Smart Values oder über Lookup-Tabellen, nicht in jeder Regel neu eingetragen.
* Konfiguration je Modul über **Variablen, Lookup-Tabellen und Smart Values** (z.B. Tabelle „Kanal je Projekt“), statt kopierter Regeln je Projekt.
* Katalog der Regeln: Liste mit Name, Zweck, Trigger, Parametern; sie entspricht dem **Export** (Quelle 9).

**Erkennungsmerkmale für den `drift-checker`** (an Exportdatei oder Dokumentation der Regeln prüfbar):

1. In der JSON-Exportdatei Regeln mit hartkodierten Projektschlüsseln, Feldkennungen (`customfield_`) oder Adressen (`https://`) in Komponenten statt Parametern (Suche nach `"customfield_`, `"project": {` mit Literal, `"url"`).
2. Nahezu identische Regeln mit gleichem Aufbau (gleiche Komponentenfolge, verschiedene Literale) statt einer Vorlage mit Parametern.
3. Regeln im Export, die nicht im dokumentierten Katalog stehen, und Katalogeinträge ohne Regel.
4. Regeln mit dem Namensmuster „Copy of …“ (Standardname beim Import bei Namensgleichheit, Quelle 9).

## 6. Rechtemodell

**Umsetzung:** Regeln laufen mit einem **Akteur** und können Rechte der auslösenden Benutzer umgehen: Der Standard-Akteur „Automation for Jira“ erhält Rechte über die Projektrolle `atlassian-addons-project-access`; ein benannter Benutzer als Akteur braucht die entsprechenden Projektrechte (Quelle 8, nur Suchzusammenfassung). Im Data Center ist die Akteurwahl ab Automation for Jira 9.1 für neue Regeln auf die eigene Person beschränkt, Änderung braucht ein eigenes Recht (Quelle 8).

Für die Matrix des Projekts: Regeln gewähren nichts, was die Matrix verbietet; Standard verboten. Der Akteur ist ein Konto mit möglichst wenigen Rechten, im Projekt zu begründen; Vorgänge aus Projekten mit unterschiedlicher Sichtbarkeit nicht in Meldungen an größere Empfängerkreise (Kanäle, E-Mail) kopieren. Bearbeitungsrecht an Regeln auf vertrauenswürdige Personen begrenzen (Quelle 4: Bearbeiter können Web-Anfragen umstellen).

**Erkennungsmerkmale für den `drift-checker`:**

1. Regeln mit Aktionen, die Berechtigungen, Sichtbarkeit (Sicherheitsstufe), Rollen oder Gruppenmitgliedschaften ändern (im Export Komponententypen zur Gruppen-, Rollen- oder Sicherheitsstufen-Änderung).
2. Regeln mit weitreichendem Akteur (Administrator-Konto), die per „Send web request“ Vorgangsdaten (`{{issue}}`-Smart-Values, Format „Jira“) an externe Adressen senden (Zugriff an der Zugriffsschicht vorbei).
3. Eingehende Webhooks (Trigger „Incoming webhook“) ohne Geheimnis oder ohne Prüfung des Inhalts in der Regel, oder Geheimnis im Klartext in der Regel/URL.
4. Web-Anfragen mit Zugangsdaten als Klartext im Regeltext statt versteckter Werte.

## 7. Schemaänderungen und Rollback

* **Änderungen an Regeln schrittweise:** neue Regel zunächst deaktiviert bzw. im Testprojekt; Testlauf; alte Regel erst nach Bestätigung **deaktivieren statt löschen**, später aufräumen. Importierte Regeln starten deaktiviert (Quelle 9).
* **Änderungen an Feldern, Workflows, Vorgangstypen:** wirken auf Regeln (gelöschte Felder, geänderte Status); vor der Änderung Regeln nach Verwendung durchsuchen (Export, Suche in JSON); erst erweitern, später aufräumen.
* **Rollback:** letzter Stand als Export (JSON, Größe je Datei begrenzt; eine Datei enthält alle globalen und projektbezogenen Regeln; nur Globaladministratoren; Quelle 9) und Dokumentation. Wiederherstellung durch Rückspielen: Besitzer werden nur bei gesetzter Option übernommen, gleiche Namen werden zu „Copy of …“, versteckte Werte (Web-Anfrage) gehen verloren und sind neu einzugeben (Quellen 4, 9).
* **Offene Frage aus SKL-08:** Ob Regeln über eine Schnittstelle (API) versionierbar sind, ist nach der Recherche **nicht geklärt**: gefunden wurden Export/Import über die Oberfläche (Quelle 9) und Hinweise auf eine Automation-REST-API im Jira-Änderungsprotokoll (Quelle 15); Umfang und Eignung zur Versionierung nicht verifiziert.
* Bereits ausgeführte Aktionen (Statuswechsel, Nachrichten, Massenänderungen) sind nicht automatisch rückgängig; vor Massenläufen Testlauf mit kleiner Menge und Sicherung der betroffenen Daten.
* Versionsverlauf einer einzelnen Regel in Atlassian: nicht belegt, keine Annahme treffen.
* Export von Server/Data Center nach Cloud: Besitzer-Konten und Zuordnung von Status, Typen und Feldern manuell anpassen; nur Eins-zu-eins-Migration (Quelle 9).

## 8. Fallstricke, Beispiel, Prüffragen

**Fallstricke:** Endlosschleifen und Mehrfachauslösung; Grenzen für Schritte und gleichzeitige Regeln; Regel stoppt bei verbrauchtem Kontingent, wenn Mehrverbrauch nicht erlaubt ist; Regeln mit häufigem Trigger verbrauchen kleine Kontingente schnell (Bedingung „false“ zählt als Schritt, Quelle 2); versteckte Werte gehen bei Kopie verloren; Zählweise und Kontingente ändern sich (Quelle 2 prüfen).

**Beispiel (erfunden):** Regel „Eskalation“: Trigger „Vorgang erstellt“ im Projekt `DEMO`, Bedingung Priorität = „Hoch“, Aktion „Web-Anfrage“ an `https://dienst.example/hook` mit Format „Custom“ und nur Vorgangsschlüssel und Titel; der Dienst prüft anschließend selbst die Berechtigung und liest weitere Daten über REST (`tech-atlassian-rest-api`).

**Prüffragen für den `technology-expert`:**

1. Passt der Ablauf in die Komponentengrenze einer Regel, oder ist Code nötig?
2. Reichen die Schritte je Monat des Plans (Quelle 2), auch bei Mehrfachauslösung?
3. Mit welchem Akteur läuft die Regel, und was darf er?
4. Welche Daten verlassen Atlassian per Web-Anfrage?
5. Wie wird gesichert (Export) und wer darf zurückspielen?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-08 |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
