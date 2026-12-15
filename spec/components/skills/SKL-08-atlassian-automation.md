---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-08 Technologie-Skill Atlassian Automatisierungen

Ziel in `plugin/`: `skills/tech-atlassian-automation/SKILL.md` (Skill-Name `tech-atlassian-automation`)

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Abgrenzung](#abgrenzung)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Abnahme](#abnahme)
9. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)
10. [Änderungsprotokoll](#änderungsprotokoll)

## Zweck

Fachwissen zu Automatisierungsregeln in Atlassian-Produkten (Trigger, Bedingung, Aktion), die ohne eigenen Code innerhalb von Jira bzw. Confluence laufen: Einsatzgebiet, Zugang, Entwicklung und Test von Regeln, Baustein-Katalog, Rechtemodell, Änderungen und Rollback. Der Zugriff aus eigenem Code behandelt `tech-atlassian-rest-api` (SKL-07).

## Quellen

* KI-Umsetzung: 3.5 (Inhalt eines Technologie-Skills, Nutzung, Lebenszyklus), 3.5.1 (Initiale Ausstattung: Atlassian Automatisierungen), 3.4 (`technology-expert`, `drift-checker`), 3.6 (Projektklassen).
* Konzept: Phase 2 „Architektur und Technologie“; Baustein-Katalog (Einheitlichkeit durch Bauweise); Rechtemodell (Zugriffsschicht); Projektklassen H, T, E.
* Andere Bestandteile: TPL-09 (Vorlage und Liste der initialen Skills, Nr. 8), AGT-06 (`technology-expert`), CMD-15 (`tech-add`).

## Auslöser und Voraussetzungen

* Der Skill wird geladen, wenn der Koordinator ihn einem Fachexperten übergibt, weil die Technologie für das Projekt infrage kommt oder gewählt ist (KI-Umsetzung 3.5, Nutzung), und vom `technology-expert` für die Bewertung. Die Beschreibung im Frontmatter steuert das Laden: Sie nennt die Technologie, Automatisierungsregel, Trigger, Aktion, Smart Value, Web-Anfrage, eingehender Webhook, Jira- oder Confluence-Automatisierung.
* Voraussetzung für die Nutzung im Projekt: Die Zugangsprüfung (Pflichtabschnitt 3) ist durchgeführt; ohne Zugang meldet der Fachexperte das im Rückbericht.
* Voraussetzung für den Bau: Zugriff auf die offizielle Dokumentation (Abschnitt „Eingaben“).

## Eingaben

Pflichtlektüre beim Bau („muss vollständig gelesen werden“): TPL-09 (Vorlage), KI-Umsetzung 3.5 und 3.5.1, diese Spezifikation, `rules/core-rules.md`, `rules/security-baseline.md`.

Nachschlagen: Konzept (Baustein-Katalog, Rechtemodell, Projektklassen), `platforms.md`, ein bereits gebauter Technologie-Skill als Beispiel.

Offizielle Einstiegsseiten der Hersteller-Dokumentation (Einstieg für die Recherche; der Skill führt sie im Quellenverzeichnis mit Frage und Abrufdatum auf und vertieft sie durch Unterseiten):

| Thema | URL | Stand |
|---|---|---|
| Atlassian Cloud Automation (Einstieg) | <https://support.atlassian.com/cloud-automation/> | geprüft 2026-12-14 |
| Jira Automation Einstieg (Administration) | <https://support.atlassian.com/jira-cloud-administration/docs/get-started-with-jira-automation/> | nicht geprüft (Annahme) |
| Automation Data Center | <https://confluence.atlassian.com/automation> | nicht geprüft (Annahme) |


## Abgrenzung

* Zugriff aus eigenem Code über REST: `tech-atlassian-rest-api` (SKL-07). Faustregel im Skill: was als Regel innerhalb von Atlassian abbildbar ist, wird dort gebaut; Logik, die Berechnung, Test oder Versionierung im Code braucht, wird über SKL-07 gebaut. Der Skill beschreibt die Übergabe zwischen beiden (Web-Anfrage einer Regel an einen eigenen Dienst, eingehender Webhook).
* Programmiersprachen: nicht Gegenstand; Smart-Value-Ausdrücke gehören zu diesem Skill.

## Ergebnisse

Datei `skills/tech-atlassian-automation/SKILL.md` im Format der Plattform (Frontmatter mit `name: tech-atlassian-automation` und Beschreibung, wann der Skill zu laden ist), Kopf nach TPL-02 (Status, Version, Datum, Änderungsprotokoll). Unterdateien (z.B. `reference.md` für lange Referenzen) nur, wo die `SKILL.md` sonst unübersichtlich wird; die `SKILL.md` verweist darauf. Die sieben Pflichtabschnitte in der Reihenfolge von TPL-09 behandeln mindestens folgende Themen:

### 1. Einsatzgebiet

* Einsatzgebiet: wiederkehrende Abläufe in Jira/Confluence ohne eigenen Code (Statusübergänge, Zuweisungen, Benachrichtigungen, Verknüpfungen, Web-Anfragen); Eignung gegenüber eigenem Code.
* Stärken und Grenzen: grundsätzliche Ausführungs-, Nutzungs- und Laufzeitgrenzen (ohne Zahlen je Plan), Fehlersuche, Verfügbarkeit je Cloud/Data Center, keine Versionsverwaltung im Sinne von Code, eingeschränkter Test.
* Art des Lizenzmodells (Abrechnung nach Ausführungen, Stufen) und Kostentreiber, ohne Preise und Kontingentzahlen je Plan (diese über Abschnitt 2); Eignung nach Projektklasse (H: Betriebskosten nahe null).

### 2. Dokumentation

* Quellenverzeichnis: Einstiegsseiten und Unterseiten (Komponenten: Trigger, Bedingungen, Aktionen; Smart Values; Regelvorlagen; Audit-Protokoll; Grenzen) mit Frage und Abrufdatum; Pflichtquellen für Preise und Lizenzbedingungen, Versionen und Änderungen, Sicherheitshinweise.
* Produktvariante, auf die sich der Skill bezieht (Cloud; Data Center getrennt ausgewiesen).

### 3. Zugangsprüfung

* Zu Beginn abzufragen: Cloud oder Data Center; Berechtigung zum Anlegen von Regeln (Projekt-/Site-Administration); Testprojekt getrennt von Produktion; Plan und seine Grenzen (aktuell über Abschnitt 2 abzurufen).
* Bei fehlendem Zugang: Regeln werden als Beschreibung (Trigger, Bedingung, Aktion, Parameter) entworfen, nicht angelegt; Meldung im Rückbericht.
* Zugangsdaten nie im Skill; Eigentümer des Zugangs ist im Projekt festzuhalten. Werkzeuge: Prüfung offen (als offen kennzeichnen).

### 4. Prototyp, Entwicklung, Test

* Prototyp: Regel im Testprojekt, nur synthetische Vorgänge.
* Entwicklung: Regeln beschreiben (Auslöser, Bedingung, Aktion, Parameter, Akteur), kleine Regeln statt großer, Verhalten bei Schleifen und Mehrfachauslösung, Behandlung von Fehlern.
* Test: Testlauf im Testprojekt, Prüfung über das Audit-Protokoll der Regel, Grenzfälle (Mehrfachauslösung, fehlende Felder); eigene Oberflächentests entfallen.

### 5. Bausteine

* Umsetzung: Regelvorlagen und Parameter als wiederverwendbare Bausteine; Konfiguration je Modul über Variablen und Smart Values statt kopierter Regeln.
* Erkennungsmerkmale für den `drift-checker`: Regeln mit hartkodierten Projektschlüsseln, Feldkennungen oder Adressen statt Parametern; nahezu identische kopierte Regeln statt einer Vorlage; Regeln, die nicht im dokumentierten Katalog bzw. Export stehen.

### 6. Rechtemodell

* Umsetzung: Regeln laufen mit einem Akteur und können Rechte der Benutzer umgehen; der Skill beschreibt, wie der Akteur gewählt wird und was das für die Matrix des Projekts heißt (Regeln gewähren nichts, was die Matrix verbietet; Standard verboten).
* Erkennungsmerkmale: Regeln, die Berechtigungen, Sichtbarkeit oder Mitgliedschaften ändern; Regeln mit weitreichendem Akteur, die Daten per Web-Anfrage an externe Adressen senden (Zugriff an der Zugriffsschicht vorbei); eingehende Webhooks ohne Geheimnis bzw. Prüfung.

### 7. Schemaänderungen und Rollback

* Änderungen an Regeln erfolgen schrittweise: neue Regel zunächst deaktiviert bzw. im Testprojekt, alte erst nach Bestätigung deaktivieren statt löschen; Änderungen an Feldern und Workflows und ihre Wirkung auf Regeln.
* Rollback: Export bzw. Dokumentation des letzten Stands, Wiederherstellung durch Rückspielen; bereits ausgeführte Aktionen (Statuswechsel, Nachrichten, Massenänderungen) sind nicht automatisch rückgängig; was Atlassian an Versionsverlauf bietet, mit Verweis auf die Quelle in Abschnitt 2.

Kann-Abschnitte (TPL-09): Fallstricke (Endlosschleifen, Mehrfachauslösung, Grenzen), neutrale Beispiele (erfundene Regeln), Prüffragen für den `technology-expert`.

Rückbericht beim Bau an den Koordinator: gelesene Pflichtdateien, Quellen mit Abrufdatum, Annahmen, nicht belegte Aussagen.

## Regeln und Grenzen

* Geltende Regeldateien beim Bau: `rules/core-rules.md`, `rules/security-baseline.md`; Konventionen KI-Umsetzung 5.
* Der Skill enthält keine Zugangsdaten, Secrets, Projektinhalte, Personendaten und keine Angaben einer Organisation (Umgebungen, Konventionen, vorhandene Lizenzen: Regelwerk-Profil; projektbezogene Angaben: Projektdokumentation). Namen von Herstellern und Produkten sind zulässig.
* Der Skill fasst die öffentliche Dokumentation nicht zusammen (KI-Umsetzung 3.5); Kern sind die Abschnitte 3 bis 7. Tagesaktuelle Angaben (Preise, Lizenzbedingungen, Versionsstände, Sicherheitshinweise, Kontingent- und Limitzahlen je Plan) stehen nicht im Skill; er verweist dafür auf die Quellen in Abschnitt 2. Unsicheres ist gekennzeichnet.
* Der Skill beschreibt nur diese Technologie; für Angrenzendes verweist er auf den zuständigen Skill (Abschnitt „Abgrenzung“).
* Die Fachinhalte werden beim Bau aus der offiziellen Dokumentation recherchiert und belegt; diese Spezifikation legt nur fest, welche Themen der Skill behandelt.
* Erstellt wird der Skill nach TPL-09; Ablage in `plugin/` wie im Kopf angegeben. Er entsteht im Plugin-Repo über `spec/` → `plugin/` → `plugin/CHANGELOG.md` (KI-Umsetzung 3.8), nicht über `tech-add`.

## Abnahme

* Der Skill enthält die sieben Pflichtabschnitte in der Reihenfolge von TPL-09; ein Abschnitt, der nicht zutrifft, nennt „entfällt“ mit Begründung oder verweist auf den zuständigen Skill.
* Das Frontmatter enthält `name` und eine Beschreibung, die Technologie und Auslöser nennt; sie unterscheidet den Skill erkennbar von den Nachbar-Skills (Abschnitt „Abgrenzung“).
* Jedes unter „Ergebnisse“ genannte Thema ist behandelt oder ausdrücklich als nicht zutreffend bzw. offen vermerkt.
* Abschnitt 2 ist ein Quellenverzeichnis mit Frage und Abrufdatum je Quelle und enthält die Pflichtquellen für Preise und Lizenzbedingungen, Versionen und Unterstützung (Änderungsprotokoll, Abkündigungen) und Sicherheitshinweise.
* Der Skill enthält keine tagesaktuellen Angaben (Preise, Versionsstände, Sicherheitshinweise, Kontingent- und Limitzahlen je Plan); Abschnitt 1 nennt die Art des Lizenzmodells und die Kostentreiber.
* Abschnitt 5 enthält mindestens ein konkretes, am Code oder an Konfigurationsdateien prüfbares Erkennungsmerkmal für Einzelstücke, Abschnitt 6 mindestens eines für Zugriffe an der Zugriffsschicht vorbei; der `drift-checker` kann danach suchen, ohne Annahmen zu treffen.
* Der Skill nennt eine klare Entscheidungshilfe „Regel in Atlassian oder Code über REST“ mit Verweis auf SKL-07.
* Der Skill trennt Cloud und Data Center.
* Der Skill enthält keine Secrets, Zugangsdaten, Projekt-, Personen- oder Organisationsdaten (Prüfung durch den `independent-reviewer` mit leerem Kontext).
* Die Zugangsprüfung nennt, wem der Zugang gehört (privat oder Organisation) als im Projekt festzuhaltende Angabe und was bei fehlendem Zugang geschieht.

## Annahmen und offene Punkte

* Annahme: Schwerpunkt Atlassian Cloud; Data Center nur, soweit die Dokumentation es ausweist.
* Annahme: Zwei der drei Einstiegs-URLs sind nicht geprüft und beim Bau zu bestätigen.
* Offen: Ob Regeln über eine Schnittstelle (Export/Import, API) versionierbar sind, ist beim Bau zu klären; der Skill kennzeichnet das als Ergebnis der Recherche.
* Offen: Werkzeuge für Atlassian und ihre Prüfung (KI-Umsetzung 9 Nr. 5 nennt Atlassian nicht).
* Annahme: Skill-Name `tech-atlassian-automation` laut TPL-09 Abschnitt 5 (dort als Annahme geführt).
* Offen: Wie der Skill auf Plattformen ohne Skill-Format (Codex) abgebildet wird, regelt `platforms.md`.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
