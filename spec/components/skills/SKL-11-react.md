---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-11 Technologie-Skill React

Ziel in `plugin/`: `skills/tech-react/SKILL.md` (Skill-Name `tech-react`)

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

Fachwissen zu React als Bibliothek für Benutzeroberflächen: Einsatzgebiet, Werkzeugkette, Entwicklung und Oberflächentest, Komponentenbibliothek als Baustein-Katalog, Zugriff auf Daten über eine serverseitige Zugriffsschicht, Schemaänderungen. Server und Laufzeit behandelt `tech-nodejs` (SKL-09), Typisierung `tech-typescript` (SKL-10).

## Quellen

* KI-Umsetzung: 3.5 (Inhalt eines Technologie-Skills, Nutzung, Lebenszyklus), 3.5.1 (Initiale Ausstattung: React), 3.4 (`technology-expert`, `drift-checker`), 3.6 (Projektklassen).
* Konzept: Phase 2 „Architektur und Technologie“; Baustein-Katalog (Einheitlichkeit durch Bauweise); Rechtemodell (Zugriffsschicht); Projektklassen H, T, E.
* Andere Bestandteile: TPL-09 (Vorlage und Liste der initialen Skills, Nr. 11), AGT-06 (`technology-expert`), CMD-15 (`tech-add`).

## Auslöser und Voraussetzungen

* Der Skill wird geladen, wenn der Koordinator ihn einem Fachexperten übergibt, weil die Technologie für das Projekt infrage kommt oder gewählt ist (KI-Umsetzung 3.5, Nutzung), und vom `technology-expert` für die Bewertung. Die Beschreibung im Frontmatter steuert das Laden: Sie nennt die Technologie, React, Komponente, Oberfläche im Browser, Frontend, Formular, Zustand, Routing.
* Voraussetzung für die Nutzung im Projekt: Die Zugangsprüfung (Pflichtabschnitt 3) ist durchgeführt; ohne Zugang meldet der Fachexperte das im Rückbericht.
* Voraussetzung für den Bau: Zugriff auf die offizielle Dokumentation (Abschnitt „Eingaben“).

## Eingaben

Pflichtlektüre beim Bau („muss vollständig gelesen werden“): TPL-09 (Vorlage), KI-Umsetzung 3.5 und 3.5.1, diese Spezifikation, `rules/core-rules.md`, `rules/security-baseline.md`.

Nachschlagen: Konzept (Baustein-Katalog, Rechtemodell, Projektklassen), `platforms.md`, ein bereits gebauter Technologie-Skill als Beispiel.

Offizielle Einstiegsseiten der Hersteller-Dokumentation (Einstieg für die Recherche; der Skill führt sie mit Abrufdatum auf und vertieft sie durch Unterseiten):

| Thema | URL | Stand |
|---|---|---|
| React Dokumentation (Einstieg, Quick Start) | <https://react.dev/learn> | geprüft 2026-12-14 |
| React Referenz | <https://react.dev/reference/react> | nicht geprüft (Annahme) |
| React: Neues Projekt beginnen (Werkzeugkette) | <https://react.dev/learn/start-a-new-react-project> | nicht geprüft (Annahme) |


## Abgrenzung

* Node.js: `tech-nodejs` (SKL-09) für Server, Zugriffsschicht, Paketverwaltung und Betrieb. Dieser Skill behandelt Code, der im Browser läuft (und serverseitiges Rendern nur, soweit er die Oberfläche betrifft).
* TypeScript: `tech-typescript` (SKL-10) für Typsystem und Compiler-Einstellungen; typisierte Komponenten und Eigenschaften sind hier nur als Verweis behandelt.
* Gestaltung (Design-Grundlage, Mockups): nicht Gegenstand; der Skill beschreibt nur, wie der Baustein-Katalog in Komponenten umgesetzt wird.
* Auslieferung: `tech-docker` (SKL-13).

## Ergebnisse

Datei `skills/tech-react/SKILL.md` im Format der Plattform (Frontmatter mit `name: tech-react` und Beschreibung, wann der Skill zu laden ist), Kopf nach TPL-02 (Status, Version, Datum, Änderungsprotokoll). Unterdateien (z.B. `reference.md` für lange Referenzen) nur, wo die `SKILL.md` sonst unübersichtlich wird; die `SKILL.md` verweist darauf. Die sieben Pflichtabschnitte in der Reihenfolge von TPL-09 behandeln mindestens folgende Themen:

### 1. Einsatzgebiet

* Einsatzgebiet: interaktive Oberflächen im Browser; Eignung je Oberfläche (datenintensive Formulare, Listen, Auswertungen) und wann ein einfacher Server-Rendering-Ansatz genügt.
* Stärken und Grenzen: Bibliothek statt vollständigem Rahmenwerk (Routing, Datenabruf, Build kommen aus der gewählten Werkzeugkette), Zustandsverwaltung, Barrierefreiheit, Pflege der Abhängigkeiten, Unterschied zwischen Code im Client und auf dem Server.
* Art des Lizenzmodells und Kostentreiber (Laufzeit, Pakete, Hosting; keine Preise, keine Versionsstände); Eignung nach Projektklasse (H: Betriebskosten nahe null).

### 2. Dokumentation

* Quellenverzeichnis: Einstiegsseiten und Unterseiten (Anleitung, Referenz, Werkzeugketten, Hinweise zu Server-Komponenten), je Quelle die Frage, die sie beantwortet, mit Abrufdatum; Pflichtquellen für Preise und Lizenzbedingungen, Versionen und Unterstützung, Sicherheitshinweise.

### 3. Zugangsprüfung

* Zu Beginn abzufragen: Node.js-Version und Paketverwaltung (siehe `tech-nodejs`), Wahl der Werkzeugkette (Rahmenwerk oder Build-Werkzeug), Browserziele, Zugang zum Paketregister.
* Bei fehlendem Zugang: Prototyp mit festen, synthetischen Daten; Meldung im Rückbericht.
* Keine Zugangsdaten oder Schlüssel im Skill oder im Client-Code; Eigentümer von Zugängen ist im Projekt festzuhalten.

### 4. Prototyp, Entwicklung, Test

* Prototyp: klickbare Oberfläche aus Katalog-Komponenten mit synthetischen Daten; Entwicklung: Komponentenaufbau, Zustand und Formulare, Fehler- und Ladezustände, Barrierefreiheit, Leistung.
* Test: Komponententests, Oberflächentests im Browser (Ablauf je Rolle, einschließlich Zugriff verweigert), Screenshots als Beleg; Teststrategie und Werkzeuge mit Begründung.

### 5. Bausteine

* Umsetzung: Komponentenbibliothek als Baustein-Katalog (je Baustein eine Komponente mit festgelegten Eigenschaften), Konfiguration je Modul als Daten, die Komponenten der Bibliothek zusammensetzen; Gestaltungswerte zentral (Design-Grundlage).
* Erkennungsmerkmale für den `drift-checker`: eigene Formular-, Tabellen- oder Schaltflächen-Komponenten in Modulordnern statt der Bibliothek; Inline-Gestaltung und fest codierte Farben oder Abstände außerhalb der Gestaltungswerte; Komponenten, die einem Katalog-Baustein im Aufbau gleichen, aber nicht aus der Bibliothek stammen; Eigenschaften oder Einstellungen, die der Katalog nicht kennt.

### 6. Rechtemodell

* Umsetzung: Zugriffsschicht serverseitig, nicht im Client; die Oberfläche blendet Elemente nach Rolle aus (Bedienung), die Durchsetzung geschieht auf dem Server je Objekt. Daten kommen nur über Schnittstellen der Zugriffsschicht in die Oberfläche; Server-Komponenten bzw. Server-Funktionen des gewählten Rahmenwerks prüfen die Berechtigung selbst.
* Erkennungsmerkmale: Datenabrufe (`fetch`, Schnittstellen-Clients, Datenbank-SDK) in Komponenten an der vorgesehenen Schnittstelle vorbei; Schlüssel, Token oder Dienstzugangsdaten im Client-Bündel; Rollenprüfung (`if` auf Rolle) als einzige Prüfung; Server-Funktionen ohne Berechtigungsprüfung.

### 7. Schemaänderungen und Rollback

* Auswirkung von Schemaänderungen auf die Oberfläche: Komponenten tolerieren fehlende und zusätzliche Felder, erst erweitern, später aufräumen; alte Clients im Browser-Zwischenspeicher während der Umstellung.
* Rollback: frühere Auslieferung wiederherstellbar halten (Vorversion des Bündels); Umschalten neuer Funktionen über Konfiguration, wo sinnvoll.

Kann-Abschnitte (TPL-09): Fallstricke (Zustand am falschen Ort, Daten im Client, Abhängigkeitsgröße), neutrale Beispiele, Prüffragen für den `technology-expert`.

Rückbericht beim Bau an den Koordinator: gelesene Pflichtdateien, Quellen mit Abrufdatum, Annahmen, nicht belegte Aussagen.

## Regeln und Grenzen

* Geltende Regeldateien beim Bau: `rules/core-rules.md`, `rules/security-baseline.md`; Konventionen KI-Umsetzung 5.
* Der Skill enthält keine Zugangsdaten, Secrets, Projektinhalte, Personendaten und keine Angaben einer Organisation (Umgebungen, Konventionen, vorhandene Lizenzen: Regelwerk-Profil; projektbezogene Angaben: Projektdokumentation). Namen von Herstellern und Produkten sind zulässig.
* Der Skill fasst die öffentliche Dokumentation nicht zusammen (KI-Umsetzung 3.5): Kern sind die Abschnitte 3 bis 7. Tagesaktuelle Angaben (Preise und Lizenzbedingungen, Versionsstände und Unterstützungszeiträume, Sicherheitshinweise) stehen weder in dieser Spezifikation noch im Skill; sie werden bei Bedarf über die Quellen aus Abschnitt 2 abgerufen. Aussagen aus der Dokumentation nennen ihre Quelle; Unsicheres ist gekennzeichnet.
* Der Skill beschreibt nur diese Technologie; für Angrenzendes verweist er auf den zuständigen Skill (Abschnitt „Abgrenzung“).
* Die Fachinhalte werden beim Bau aus der offiziellen Dokumentation recherchiert und belegt; diese Spezifikation legt nur fest, welche Themen der Skill behandelt.
* Erstellt wird der Skill nach TPL-09; Ablage in `plugin/` wie im Kopf angegeben. Er entsteht im Plugin-Repo über `spec/` → `plugin/` → `plugin/CHANGELOG.md` (KI-Umsetzung 3.8), nicht über `tech-add`.

## Abnahme

* Der Skill enthält die sieben Pflichtabschnitte in der Reihenfolge von TPL-09; ein Abschnitt, der nicht zutrifft, nennt „entfällt“ mit Begründung oder verweist auf den zuständigen Skill.
* Das Frontmatter enthält `name` und eine Beschreibung, die Technologie und Auslöser nennt; sie unterscheidet den Skill erkennbar von den Nachbar-Skills (Abschnitt „Abgrenzung“).
* Jedes unter „Ergebnisse“ genannte Thema ist behandelt oder ausdrücklich als nicht zutreffend bzw. offen vermerkt.
* Abschnitt 2 ist ein Quellenverzeichnis (Tabelle Quelle, Beantwortet, Link, Abrufdatum) mit den Pflichtquellen für Preise und Lizenzbedingungen, Versionen und Unterstützung sowie Sicherheitshinweise.
* Abschnitt 1 nennt die Art des Lizenzmodells (mit Quelle) und die Kostentreiber; der Skill enthält keine Preise, keine Versionsstände oder Support-Termine und keine einzelnen datierten Sicherheitshinweise (KI-Umsetzung 3.5).
* Abschnitt 5 enthält mindestens ein konkretes, am Code oder an Konfigurationsdateien prüfbares Erkennungsmerkmal für Einzelstücke, Abschnitt 6 mindestens eines für Zugriffe an der Zugriffsschicht vorbei; der `drift-checker` kann danach suchen, ohne Annahmen zu treffen.
* Der Skill beschreibt die Komponentenbibliothek als Umsetzung des Baustein-Katalogs und die serverseitige Durchsetzung des Rechtemodells; beides ist an Erkennungsmerkmalen im Code festgemacht.
* Die Abgrenzung zu Node.js und TypeScript ist an konkreten Aufgaben ablesbar.
* Der Skill enthält keine Secrets, Zugangsdaten, Projekt-, Personen- oder Organisationsdaten (Prüfung durch den `independent-reviewer` mit leerem Kontext).
* Die Zugangsprüfung nennt, wem der Zugang gehört (privat oder Organisation) als im Projekt festzuhaltende Angabe und was bei fehlendem Zugang geschieht.

## Annahmen und offene Punkte

* Annahme: Referenz- und Werkzeugketten-URLs sind nicht geprüft; beim Bau zu bestätigen.
* Annahme: Welche Werkzeugkette der Skill empfiehlt (Rahmenwerk oder Build-Werkzeug), ergibt sich aus der aktuellen Dokumentation beim Bau und wird dort mit Datum und Quelle begründet; die Spezifikation legt sie nicht fest.
* Offen: Oberflächentests im Browser hängen von den Browser-Werkzeugen der Plattform ab (`platforms.md`: „Browser bedienen, Screenshot“, Codex offen).
* Annahme: Skill-Name `tech-react` laut TPL-09 Abschnitt 5 (dort als Annahme geführt).
* Offen: Wie der Skill auf Plattformen ohne Skill-Format (Codex) abgebildet wird, regelt `platforms.md`.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
