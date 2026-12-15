---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-09 Technologie-Skill Node.js

Ziel in `plugin/`: `skills/tech-nodejs/SKILL.md` (Skill-Name `tech-nodejs`)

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

Fachwissen zu Node.js als Laufzeit für serverseitigen Code, Werkzeuge und Skripte: Einsatzgebiet, Versionen, Paketverwaltung, Entwicklung und Test, Baustein-Katalog, Zugriffsschicht, Schemaänderungen. Typsystem und Build von TypeScript behandelt `tech-typescript` (SKL-10), Oberflächen `tech-react` (SKL-11).

## Quellen

* KI-Umsetzung: 3.5 (Inhalt eines Technologie-Skills, Nutzung, Lebenszyklus), 3.5.1 (Initiale Ausstattung: Node.js), 3.4 (`technology-expert`, `drift-checker`), 3.6 (Projektklassen).
* Konzept: Phase 2 „Architektur und Technologie“; Baustein-Katalog (Einheitlichkeit durch Bauweise); Rechtemodell (Zugriffsschicht); Projektklassen H, T, E.
* Andere Bestandteile: TPL-09 (Vorlage und Liste der initialen Skills, Nr. 9), AGT-06 (`technology-expert`), CMD-15 (`tech-add`).

## Auslöser und Voraussetzungen

* Der Skill wird geladen, wenn der Koordinator ihn einem Fachexperten übergibt, weil die Technologie für das Projekt infrage kommt oder gewählt ist (KI-Umsetzung 3.5, Nutzung), und vom `technology-expert` für die Bewertung. Die Beschreibung im Frontmatter steuert das Laden: Sie nennt die Technologie, Node.js, npm, Paketverwaltung, serverseitiges JavaScript, Backend, Schnittstelle, Skripte mit JavaScript.
* Voraussetzung für die Nutzung im Projekt: Die Zugangsprüfung (Pflichtabschnitt 3) ist durchgeführt; ohne Zugang meldet der Fachexperte das im Rückbericht.
* Voraussetzung für den Bau: Zugriff auf die offizielle Dokumentation (Abschnitt „Eingaben“).

## Eingaben

Pflichtlektüre beim Bau („muss vollständig gelesen werden“): TPL-09 (Vorlage), KI-Umsetzung 3.5 und 3.5.1, diese Spezifikation, `rules/core-rules.md`, `rules/security-baseline.md`.

Nachschlagen: Konzept (Baustein-Katalog, Rechtemodell, Projektklassen), `platforms.md`, ein bereits gebauter Technologie-Skill als Beispiel.

Offizielle Einstiegsseiten der Hersteller-Dokumentation (Einstieg für die Recherche; der Skill führt sie mit Abrufdatum auf und vertieft sie durch Unterseiten):

| Thema | URL | Stand |
|---|---|---|
| Node.js API-Dokumentation | <https://nodejs.org/docs/latest/api/> | geprüft 2026-12-14 |
| Node.js Veröffentlichungen und Support-Zeiträume | <https://nodejs.org/en/about/previous-releases> | geprüft 2026-12-14 |
| Node.js Learn (Anleitungen) | <https://nodejs.org/en/learn/getting-started/introduction-to-nodejs> | nicht geprüft (Annahme) |
| npm Dokumentation | <https://docs.npmjs.com/> | nicht geprüft (Annahme) |


## Abgrenzung

* TypeScript (Sprache, Typen, `tsconfig`, Build): `tech-typescript` (SKL-10). Dieser Skill behandelt Laufzeit, Module, Paketverwaltung und Betrieb; Typisierung verweist er dorthin.
* React und andere Oberflächen: `tech-react` (SKL-11). Dieser Skill behandelt den Server, nicht den Browser-Code; er grenzt ab, was auf dem Server (Zugriffsschicht) und was im Client läuft.
* Auslieferung und Test-System in Containern: `tech-docker` (SKL-13).
* Python als Alternative für Skripte und Server: `tech-python` (SKL-01).

## Ergebnisse

Datei `skills/tech-nodejs/SKILL.md` im Format der Plattform (Frontmatter mit `name: tech-nodejs` und Beschreibung, wann der Skill zu laden ist), Kopf nach TPL-02 (Status, Version, Datum, Änderungsprotokoll). Unterdateien (z.B. `reference.md` für lange Referenzen) nur, wo die `SKILL.md` sonst unübersichtlich wird; die `SKILL.md` verweist darauf. Die sieben Pflichtabschnitte in der Reihenfolge von TPL-09 behandeln mindestens folgende Themen:

### 1. Einsatzgebiet

* Einsatzgebiet: Server und Zugriffsschicht, Schnittstellen, Werkzeuge, Skripte, Build-Werkzeuge der Oberfläche; Eignung im Vergleich zu Python (neutral, ohne Empfehlung).
* Stärken und Grenzen: Ereignisschleife und rechenintensive Aufgaben, Versionslinien mit begrenztem Support (Stand über die Quelle abrufen), Modulsysteme (ESM, CommonJS), Abhängigkeitsmenge und Lieferkettenrisiko.
* Art des Lizenzmodells und Kostentreiber (Laufzeit, Pakete, Hosting; keine Preise, keine Versionsstände); Eignung nach Projektklasse (H: Betriebskosten nahe null).

### 2. Dokumentation

* Quellenverzeichnis: Einstiegsseiten und Unterseiten (API, Sicherheitsempfehlungen, Paketverwaltung), je Quelle die Frage, die sie beantwortet, mit Abrufdatum; Pflichtquellen für Preise und Lizenzbedingungen, Versionen und Unterstützungszeiträume (Veröffentlichungsplan), Sicherheitshinweise.

### 3. Zugangsprüfung

* Zu Beginn abzufragen: installierte Node.js-Version und Paketverwaltung, Installationsrechte, Zugang zum Paketregister (öffentlich/privat), Proxy-Vorgaben.
* Bei fehlendem Zugang: Installation nur nach Entscheidung des Projektleiters; ohne Register keine neuen Abhängigkeiten.
* Zugangs-Token für Register nie im Skill oder im Repo; Eigentümer des Zugangs ist im Projekt festzuhalten.

### 4. Prototyp, Entwicklung, Test

* Entwicklung: Versionsfestlegung, Sperrdatei der Abhängigkeiten, Konfiguration über Umgebung bzw. Dateien ohne Secrets, Protokollierung, Fehlerbehandlung, Prozessende und Signale.
* Neue Abhängigkeiten werden gemeldet und von einem Menschen geprüft (KI-Umsetzung 6); der Skill nennt die Prüfschritte (Herkunft, Pflege, bekannte Schwachstellen über das Prüfwerkzeug der Paketverwaltung).
* Prototyp: schlanker Server mit synthetischen Daten. Test: Teststrategie und Testwerkzeug (eingebaut oder Fremdwerkzeug, Wahl mit Begründung), Schnittstellentests, Tests der Zugriffsschicht je Rolle und Objekt.

### 5. Bausteine

* Umsetzung: gemeinsame Module/Pakete für wiederkehrende Funktionen, Konfiguration je Modul als Dateien, die gegen das Schema des Baustein-Katalogs geprüft werden.
* Erkennungsmerkmale für den `drift-checker`: Routen- oder Handler-Dateien mit eigener Logik statt Aufruf des Bausteins; kopierte Hilfsfunktionen in mehreren Modulen; hartkodierte Einstellungen im Modulcode, die der Katalog als Konfiguration vorsieht; Abhängigkeiten im Modul, die der Katalog nicht kennt.

### 6. Rechtemodell

* Umsetzung: Zugriffsschicht als zentrales Modul bzw. Middleware, die Matrix und Sichtbarkeitsbereiche je Anfrage und je Objekt durchsetzt; Standard verboten; Identität nur aus geprüfter Sitzung, nie aus Anfragedaten.
* Erkennungsmerkmale: Importe von Datenbank- oder Schnittstellen-Clients außerhalb des Moduls der Zugriffsschicht; Routen ohne Einbindung der Zugriffsschicht; Prüfung von Rollen nur im Client; Zugangsdaten im Code statt in der Umgebung.

### 7. Schemaänderungen und Rollback

* Schemaänderungen über ein Migrationswerkzeug (Wahl mit Begründung): erst erweitern (neue Spalte/Feld, Code liest beides), später aufräumen; Versionen der Anwendung während der Umstellung gleichzeitig lauffähig.
* Rollback: Rückkehr zur Vorversion der Anwendung samt Sperrdatei; Rückwärtsmigration oder Sicherung vor der Migration; was nicht rückgängig zu machen ist, wird vor der Migration benannt.

Kann-Abschnitte (TPL-09): Fallstricke (Modulsysteme, Zeitzonen, unbehandelte Zusagen, Abhängigkeitsketten), neutrale Beispiele, Prüffragen für den `technology-expert`.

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
* Die Abgrenzung zu TypeScript und React ist im Skill an konkreten Aufgaben ablesbar (was gehört wohin).
* Aussagen zu Laufzeitversionen nennen nur dauerhafte Vorgaben (z.B. nur unterstützte Linien) und verweisen für den Stand auf die Quelle aus Abschnitt 2.
* Der Skill enthält keine Secrets, Zugangsdaten, Projekt-, Personen- oder Organisationsdaten (Prüfung durch den `independent-reviewer` mit leerem Kontext).
* Die Zugangsprüfung nennt, wem der Zugang gehört (privat oder Organisation) als im Projekt festzuhaltende Angabe und was bei fehlendem Zugang geschieht.

## Annahmen und offene Punkte

* Annahme: Learn-Seite und npm-Dokumentation sind nicht geprüft; beim Bau zu bestätigen.
* Annahme: Ob der Skill Web-Framework, Test- und Migrationswerkzeug empfiehlt oder nur vergleicht, entscheidet der Bau; Empfehlung nur mit Begründung und Quelle.
* Annahme: Skill-Name `tech-nodejs` laut TPL-09 Abschnitt 5 (dort als Annahme geführt).
* Offen: Wie der Skill auf Plattformen ohne Skill-Format (Codex) abgebildet wird, regelt `platforms.md`.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
