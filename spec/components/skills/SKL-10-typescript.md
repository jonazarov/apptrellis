---
status: approved
version: 1.0.0
date: 2026-12-14
---

# SKL-10 Technologie-Skill TypeScript

Ziel in `plugin/`: `skills/tech-typescript/SKILL.md` (Skill-Name `tech-typescript`)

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

Fachwissen zu TypeScript als typisierte Sprache für Server und Oberfläche: Einsatzgebiet, Compiler-Einstellungen, Entwicklung und Test, typisierte Bausteine, typisierte Zugriffsschicht, Schemaänderungen. Laufzeit und Paketverwaltung behandelt `tech-nodejs` (SKL-09), Oberflächen `tech-react` (SKL-11).

## Quellen

* KI-Umsetzung: 3.5 (Inhalt eines Technologie-Skills, Nutzung, Lebenszyklus), 3.5.1 (Initiale Ausstattung: TypeScript), 3.4 (`technology-expert`, `drift-checker`), 3.6 (Projektklassen).
* Konzept: Phase 2 „Architektur und Technologie“; Baustein-Katalog (Einheitlichkeit durch Bauweise); Rechtemodell (Zugriffsschicht); Projektklassen H, T, E.
* Andere Bestandteile: TPL-09 (Vorlage und Liste der initialen Skills, Nr. 10), AGT-06 (`technology-expert`), CMD-15 (`tech-add`).

## Auslöser und Voraussetzungen

* Der Skill wird geladen, wenn der Koordinator ihn einem Fachexperten übergibt, weil die Technologie für das Projekt infrage kommt oder gewählt ist (KI-Umsetzung 3.5, Nutzung), und vom `technology-expert` für die Bewertung. Die Beschreibung im Frontmatter steuert das Laden: Sie nennt die Technologie, TypeScript, Typen, `tsconfig`, Compiler, typisierte Schnittstellen.
* Voraussetzung für die Nutzung im Projekt: Die Zugangsprüfung (Pflichtabschnitt 3) ist durchgeführt; ohne Zugang meldet der Fachexperte das im Rückbericht.
* Voraussetzung für den Bau: Zugriff auf die offizielle Dokumentation (Abschnitt „Eingaben“).

## Eingaben

Pflichtlektüre beim Bau („muss vollständig gelesen werden“): TPL-09 (Vorlage), KI-Umsetzung 3.5 und 3.5.1, diese Spezifikation, `rules/core-rules.md`, `rules/security-baseline.md`.

Nachschlagen: Konzept (Baustein-Katalog, Rechtemodell, Projektklassen), `platforms.md`, ein bereits gebauter Technologie-Skill als Beispiel.

Offizielle Einstiegsseiten der Hersteller-Dokumentation (Einstieg für die Recherche; der Skill führt sie mit Abrufdatum auf und vertieft sie durch Unterseiten):

| Thema | URL | Stand |
|---|---|---|
| TypeScript Dokumentation (Einstieg) | <https://www.typescriptlang.org/docs/> | geprüft 2026-12-14 |
| TSConfig-Referenz | <https://www.typescriptlang.org/tsconfig/> | geprüft 2026-12-14 |
| TypeScript Handbuch | <https://www.typescriptlang.org/docs/handbook/intro.html> | nicht geprüft (Annahme) |


## Abgrenzung

* Node.js (Laufzeit, Module, Paketverwaltung, Server): `tech-nodejs` (SKL-09). Dieser Skill behandelt Sprache, Typsystem und Build-Einstellungen, nicht den Betrieb.
* React (Komponenten, Zustand, Oberfläche): `tech-react` (SKL-11). Dieser Skill behandelt Typisierung allgemein; typisierte Komponenten gehören zu SKL-11, soweit sie React-spezifisch sind.
* Typen prüfen nur zur Übersetzungszeit; Laufzeitprüfung an Systemgrenzen gehört als Anforderung zu diesem Skill, die Umsetzung je Laufzeit zu `tech-nodejs`.

## Ergebnisse

Datei `skills/tech-typescript/SKILL.md` im Format der Plattform (Frontmatter mit `name: tech-typescript` und Beschreibung, wann der Skill zu laden ist), Kopf nach TPL-02 (Status, Version, Datum, Änderungsprotokoll). Unterdateien (z.B. `reference.md` für lange Referenzen) nur, wo die `SKILL.md` sonst unübersichtlich wird; die `SKILL.md` verweist darauf. Die sieben Pflichtabschnitte in der Reihenfolge von TPL-09 behandeln mindestens folgende Themen:

### 1. Einsatzgebiet

* Einsatzgebiet: typisierter Code für Server und Oberfläche; Eignung gegenüber reinem JavaScript.
* Stärken und Grenzen: Typen gelten nur zur Übersetzungszeit; Lernaufwand, Build-Schritt oder Ausführung ohne Übersetzung (Möglichkeiten und Einschränkungen laut Dokumentation, Stand zum Abrufdatum), Kompatibilität mit Bibliotheken ohne Typen.
* Lizenzmodell und Betriebskosten mit Datum und Quelle (nicht hier festgeschrieben); Eignung nach Projektklasse (H: Betriebskosten nahe null).

### 2. Dokumentation

* Einstiegsseiten und Unterseiten (Handbuch, `tsconfig`-Referenz, Versionshinweise) mit Abrufdatum.
* Version(en) von TypeScript, auf die sich der Skill bezieht, und Mindestversion der Laufzeit.

### 3. Zugangsprüfung

* Zu Beginn abzufragen: installierter Compiler bzw. Paketverwaltung, vorgegebene TypeScript-Version, Zugang zum Paketregister.
* Bei fehlendem Zugang: wie bei `tech-nodejs`; Verweis statt Wiederholung.
* Keine Zugangsdaten im Skill; Eigentümer des Zugangs ist im Projekt festzuhalten.

### 4. Prototyp, Entwicklung, Test

* Entwicklung: strenger Modus als Standard mit Begründung, Compiler-Einstellungen und ihre Wirkung, Umgang mit `any`, Unterdrückungskommentaren und Typzusicherungen, Trennung von Typen und Werten, Typen an Systemgrenzen (Eingaben validieren statt behaupten).
* Prototyp: Typen zuerst für Datenmodell und Schnittstellen. Test: Typprüfung als Teil des Tests, Tests der Laufzeitvalidierung, Typtests, wo sinnvoll; Prüfung in der laufenden Integration.

### 5. Bausteine

* Umsetzung: Schnittstellen der Bausteine als Typen; Konfiguration je Modul als typisiertes Objekt, das dem Schema des Baustein-Katalogs entspricht; Katalogtypen an einer Stelle.
* Erkennungsmerkmale für den `drift-checker`: `any`, `as`-Zusicherungen oder `@ts-ignore`/`@ts-expect-error` in Modulcode zur Umgehung von Baustein-Typen; modullokale Kopien von Typen, die der Katalog definiert; Konfigurationsobjekte ohne Katalogtyp.

### 6. Rechtemodell

* Umsetzung: Berechtigungen (Aktion, Objekt, Rolle) als Typen; Daten werden nur über die exportierte Schnittstelle der Zugriffsschicht erreicht; Typen allein setzen nichts durch, die Prüfung läuft zur Laufzeit auf dem Server.
* Erkennungsmerkmale: Typzusicherungen, die eine Berechtigungsprüfung überspringen; Importe von Datenzugriffen außerhalb der Zugriffsschicht; Typen für Datenobjekte, die nicht aus dem Datenmodell stammen.

### 7. Schemaänderungen und Rollback

* Typen aus dem Datenmodell oder Schema ableiten bzw. erzeugen; Schemaänderung erst erweitern (optionale Felder, tolerante Auswertung), später aufräumen; Übersetzungsfehler als Hinweis auf betroffene Stellen nutzen.
* Rollback: Rückkehr zur Vorversion von Typen und Code gemeinsam; Typen veröffentlichter Schnittstellen nur rückwärtsverträglich ändern.

Kann-Abschnitte (TPL-09): Fallstricke (Typzusicherung statt Prüfung, Typen für Fremddaten), neutrale Beispiele, Prüffragen für den `technology-expert`.

Rückbericht beim Bau an den Koordinator: gelesene Pflichtdateien, Quellen mit Abrufdatum, Annahmen, nicht belegte Aussagen.

## Regeln und Grenzen

* Geltende Regeldateien beim Bau: `rules/core-rules.md`, `rules/security-baseline.md`; Konventionen KI-Umsetzung 5.
* Der Skill enthält keine Zugangsdaten, Secrets, Projektinhalte, Personendaten und keine Angaben einer Organisation (Umgebungen, Konventionen, vorhandene Lizenzen: Regelwerk-Profil; projektbezogene Angaben: Projektdokumentation). Namen von Herstellern und Produkten sind zulässig.
* Fakten (Preise, Lizenzen, Grenzen, Versionen) schreibt diese Spezifikation nicht fest. Der Skill nennt sie mit Abrufdatum und Quelle; Unsicheres ist gekennzeichnet.
* Der Skill beschreibt nur diese Technologie; für Angrenzendes verweist er auf den zuständigen Skill (Abschnitt „Abgrenzung“).
* Die Fachinhalte werden beim Bau aus der offiziellen Dokumentation recherchiert und belegt; diese Spezifikation legt nur fest, welche Themen der Skill behandelt.
* Erstellt wird der Skill nach TPL-09; Ablage in `plugin/` wie im Kopf angegeben. Er entsteht im Plugin-Repo über `spec/` → `plugin/` → `plugin/CHANGELOG.md` (KI-Umsetzung 3.8), nicht über `tech-add`.

## Abnahme

* Der Skill enthält die sieben Pflichtabschnitte in der Reihenfolge von TPL-09; ein Abschnitt, der nicht zutrifft, nennt „entfällt“ mit Begründung oder verweist auf den zuständigen Skill.
* Das Frontmatter enthält `name` und eine Beschreibung, die Technologie und Auslöser nennt; sie unterscheidet den Skill erkennbar von den Nachbar-Skills (Abschnitt „Abgrenzung“).
* Jedes unter „Ergebnisse“ genannte Thema ist behandelt oder ausdrücklich als nicht zutreffend bzw. offen vermerkt.
* Die Einstiegsseiten der Dokumentation sind mit Abrufdatum aufgeführt; die Versionen, auf die sich der Skill bezieht, sind genannt.
* Lizenz-, Preis- und Kostenangaben tragen Datum und Quelle; keine Angabe ohne Quelle.
* Abschnitt 5 enthält mindestens ein konkretes, am Code oder an Konfigurationsdateien prüfbares Erkennungsmerkmal für Einzelstücke, Abschnitt 6 mindestens eines für Zugriffe an der Zugriffsschicht vorbei; der `drift-checker` kann danach suchen, ohne Annahmen zu treffen.
* Der Skill behandelt Laufzeitvalidierung an Systemgrenzen ausdrücklich und trennt sie von Typprüfung.
* Die Abgrenzung zu Node.js und React ist an konkreten Aufgaben ablesbar.
* Der Skill enthält keine Secrets, Zugangsdaten, Projekt-, Personen- oder Organisationsdaten (Prüfung durch den `independent-reviewer` mit leerem Kontext).
* Die Zugangsprüfung nennt, wem der Zugang gehört (privat oder Organisation) als im Projekt festzuhaltende Angabe und was bei fehlendem Zugang geschieht.

## Annahmen und offene Punkte

* Annahme: Die Handbuch-URL ist nicht geprüft; beim Bau zu bestätigen.
* Annahme: Ob und wie TypeScript ohne eigenen Übersetzungsschritt ausgeführt werden kann, ist beim Bau aus der Dokumentation von TypeScript und Node.js zu klären; die Spezifikation legt dazu nichts fest.
* Annahme: Skill-Name `tech-typescript` laut TPL-09 Abschnitt 5 (dort als Annahme geführt).
* Offen: Wie der Skill auf Plattformen ohne Skill-Format (Codex) abgebildet wird, regelt `platforms.md`.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
