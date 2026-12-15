---
name: tech-nodejs
description: "Fachwissen zu Node.js: serverseitiges JavaScript für Backend, Schnittstelle, Zugriffsschicht, Skripte; npm, ESM und CommonJS, Versionen. Nicht für TypeScript (tech-typescript), Oberflächen (tech-react), Container (tech-docker)."
status: draft
version: 0.2.0
date: 2026-12-15
---
<!-- spec: SKL-09 -->

# Node.js

Node.js als Laufzeit für Server, Zugriffsschicht, Schnittstellen, Werkzeuge und Skripte in JavaScript.

Abgrenzung an konkreten Aufgaben (was gehört wohin):

| Aufgabe | Skill |
|---|---|
| Laufzeitversion festlegen, Module (ESM/CJS), `package.json`, `npm ci`, Prüfen von Abhängigkeiten, Prozess, Signale, Konfiguration über Umgebung | dieser Skill |
| Zugriffsschicht, Routen, Middleware, Datenbankzugriff auf dem Server | dieser Skill (Abschnitt 5, 6) |
| Typen, `tsconfig.json`, Typprüfung, Build von `.ts`, Typ-Erklärungen | `tech-typescript` |
| Komponenten, Zustand, Darstellung im Browser, Oberflächen-Build (Vite o.Ä.) | `tech-react`; der Build-Lauf selbst nutzt Node.js (dieser Skill nur für die Laufzeit) |
| Image, Compose, Test-System in Containern | `tech-docker` |
| Skripte und Server alternativ in Python | `tech-python` |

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

**Einsatz:** Server und Zugriffsschicht (HTTP-Schnittstellen), Werkzeuge der Kommandozeile, Skripte, Build-Werkzeuge der Oberfläche. Gegenüber Python (`tech-python`) ohne Empfehlung: Node.js bietet eine Sprache für Server und Browser und ein sehr großes Paketangebot (npm); Python bietet für Datenverarbeitung und Skripte ein breiteres Standardwerkzeug. Die Wahl hängt vom vorhandenen Wissen, Typisierung (`tech-typescript`) und Hosting ab.

**Stärken:** ereignisgesteuert, gut für viele gleichzeitige Ein-/Ausgabe-Vorgänge; eingebauter Testläufer (`node:test`, Quelle 5), Umgebungsdateien (`--env-file`, Quelle 6) und Berechtigungsmodell (`--permission`, Quelle 7); ob eine Funktion stabil ist, steht in der jeweiligen Quelle.

**Grenzen:**

* **Ereignisschleife:** rechenintensive oder blockierende Arbeit hält alle Anfragen an; auslagern (Worker, eigener Prozess). Der Artikel „Don't Block the Event Loop“ ist nicht ausgewertet (Annahme: auf nodejs.org vorhanden).
* **Versionen:** Linien enden planmäßig; nur eine unterstützte Linie nutzen (Stand über Quelle 2, 3 und 10 abrufen, Abschnitt 2).
* **Modulsysteme:** ESM und CommonJS nebeneinander (Abschnitt 4).
* **Lieferkettenrisiko:** große Abhängigkeitsmenge; Installationsskripte können Code ausführen (Quelle 4).

**Lizenzmodell und Kostentreiber:** quelloffen unter MIT-ähnlichen Bedingungen (Quelle 8; die Lizenzdatei nennt „MIT“ nicht ausdrücklich). Laufzeit und öffentliche Pakete kosten keine Lizenz. Kostentreiber sind Hosting und Betrieb sowie private Paketregister; Preise werden über Quelle 8 und beim Anbieter abgerufen, nicht hier festgehalten. **Klasse H (Betriebskosten nahe null):** geeignet, wenn kostenloses Hosting oder ein vorhandener Rechner genügt.

## 2. Dokumentation

Quellenverzeichnis; tagesaktuelle Angaben (Preise und Lizenzbedingungen, Versionen und Support-Zeiträume, Sicherheitshinweise) werden bei Bedarf dort abgerufen.

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| Quelle 1: Node.js API-Dokumentation | Verhalten und Schnittstellen der Laufzeit | https://nodejs.org/docs/latest/api/ | 2026-12-14 |
| Quelle 2: Versionen und Unterstützung (Veröffentlichungen, Support-Zeiträume) | welche Linie aktuell, in Support, in Wartung | https://nodejs.org/en/about/previous-releases | 2026-12-14 |
| Quelle 3: Versionen und Unterstützung (Planung der Linien, Rohdaten) | Termine der Linien | https://raw.githubusercontent.com/nodejs/Release/main/schedule.json | 2026-12-14 |
| Quelle 4: Sicherheitsempfehlungen | Härtung von Server und Abhängigkeiten | https://nodejs.org/en/learn/getting-started/security-best-practices | 2026-12-14 |
| Quelle 5: Testläufer `node:test` | Test ohne Fremdwerkzeug | https://nodejs.org/docs/latest/api/test.html | 2026-12-14 |
| Quelle 6: Kommandozeilenoptionen | Optionen wie `--env-file` | https://nodejs.org/docs/latest/api/cli.html | 2026-12-14 |
| Quelle 7: Berechtigungsmodell | Grenzen und Optionen von `--permission` | https://nodejs.org/docs/latest/api/permissions.html | 2026-12-14 |
| Quelle 8: Preise und Lizenzbedingungen (Lizenzdatei im Repository) | Lizenz der Laufzeit | https://github.com/nodejs/node/blob/main/LICENSE | 2026-12-14 |
| Quelle 9: Module (ESM) | ESM und CommonJS | https://nodejs.org/docs/latest/api/esm.html | 2026-12-14 |
| Quelle 10: Versionen und Unterstützung (Ende der Laufzeit, EOL) | welche Linien keine Korrekturen mehr erhalten | https://nodejs.org/en/about/eol | 2026-12-14 |
| Quelle 11: npm ci | Installation aus der Sperrdatei | https://docs.npmjs.com/cli/v11/commands/npm-ci | 2026-12-14 |
| Quelle 12: npm audit | Prüfung auf Schwachstellen und Signaturen | https://docs.npmjs.com/cli/v11/commands/npm-audit | 2026-12-14 |
| Quelle 13: Node.js Learn (Einstieg) | Einführung und Anleitungen | https://nodejs.org/en/learn/getting-started/introduction-to-nodejs | nicht geprüft |
| Quelle 14: npm Dokumentation (Einstieg) | Paketverwaltung allgemein | https://docs.npmjs.com/ | 2026-12-14 (Unterseiten 11 und 12) |
| Quelle 15: Sicherheitshinweise (Security-Blog, Kategorie Vulnerabilities) | offene Sicherheitshinweise und Sicherheitsversionen | https://nodejs.org/en/blog/vulnerability | 2026-12-15 |

Dauerhafte Vorgaben: Produktive Anwendungen nutzen nur eine unterstützte LTS-Linie (Quelle 2); EOL-Linien erhalten keine Sicherheitskorrekturen (Quelle 10). Welche npm-Version mit welcher Node-Version ausgeliefert wird, ist bei Bedarf zu prüfen.

## 3. Zugangsprüfung

Zu Beginn im Projekt abzufragen:

1. Installierte Node.js-Version (`node --version`) und Paketverwaltung (npm, andere) samt Version.
2. Installationsrechte auf dem Zielsystem (Entwicklerrechner, Server, Container).
3. Zugang zum Paketregister: öffentlich oder privat; Proxy-Vorgaben der Umgebung.
4. Hosting und Ausführung (Server, Container, Dienstanbieter) für das Ergebnis.

**Bei fehlendem Zugang:** Installation nur nach Entscheidung des Projektleiters; ohne Zugang zum Register keine neuen Abhängigkeiten, nur eingebaute Module. Meldung im Rückbericht.

Zugangs-Token für das Register nie im Skill, im Repo oder in `.npmrc` im Repo; Eigentümer des Zugangs (privat oder Organisation) ist im Projekt festzuhalten (`project-profile.md`). Eine Prüfung der Werkzeuge für Node.js steht in KI-Umsetzung 9 Nr. 5 nicht; sie umfasst hier nur die Abfrage oben.

## 4. Prototyp, Entwicklung, Test

**Entwicklung:**

* **Version festlegen:** eine unterstützte LTS-Linie wählen (Stand über Quelle 2 abrufen), im Projekt festhalten (`engines` in `package.json`, Versionsdatei des Werkzeugs); Aktualisierung vor dem Ende der Linie planen.
* **Module:** `.mjs` oder `"type": "module"` in `package.json` für ESM, `.cjs` oder `"type": "commonjs"` für CommonJS; ohne Markierung erkennt Node.js ESM-Syntax selbst (Quelle 9). `require()` lädt nur ESM ohne Top-Level-`await`. `import.meta.dirname` ersetzt `__dirname` in ESM (Verfügbarkeit je Linie in Quelle 9 prüfen). Empfehlung für Neues: ESM mit ausdrücklichem `"type"`.
* **Sperrdatei:** `package-lock.json` im Repo; Installation in CI und beim Ausliefern mit `npm ci` (bricht bei Abweichung ab, löscht `node_modules`, ändert keine Dateien; Quelle 11).
* **Konfiguration** über Umgebung oder Dateien ohne Secrets: `--env-file=.env` (Umgebungswerte haben Vorrang, fehlende Datei ist ein Fehler; `--env-file-if-exists` ohne Fehler; Quelle 6); `.env` nicht ins Repo, nur eine Beispieldatei mit leeren Werten.
* **Protokollierung** ohne personenbezogene Daten und Secrets; **Fehlerbehandlung:** Rückgaben von Zusagen (`Promise`) behandeln, nie verwerfen; zentrale Fehlerbehandlung; **Prozessende und Signale:** auf `SIGTERM`/`SIGINT` Verbindungen ordnungsgemäß beenden.
* **HTTP-Server absichern** (Quelle 4): Socket-Fehler abfangen, Zeitgrenzen (`headersTimeout`, `requestTimeout`, `timeout`, `keepAliveTimeout`), Begrenzung von Verbindungen, Reverse-Proxy davor; Inspector (`--inspect`) nie in Produktion.
* **Berechtigungsmodell** (`--permission`, `--allow-fs-read`, `--allow-fs-write`, `--allow-net`, `--allow-child-process` u.a.): schützt vor Versehen vertrauenswürdigen Codes, **nicht** vor bösartigem Code; für Isolierung Betriebssystem-Mittel oder Container (Quelle 7).
* **Neue Abhängigkeiten werden gemeldet und von einem Menschen geprüft** (KI-Umsetzung 6). Prüfschritte: Herkunft und Pflege (Autor, letzte Veröffentlichung, Name auf Tippfehler prüfen, Quelle 4), Lizenz, bekannte Schwachstellen mit `npm audit` (Schwelle mit `--audit-level`, Quelle 12), Signaturen und Herkunftsnachweise mit `npm audit signatures` (Quelle 12), Installationsskripte (`--ignore-scripts`, Quelle 4), eigene Abhängigkeiten der Abhängigkeit, Alternative aus der Standardbibliothek.

**Prototyp:** schlanker Server mit synthetischen Daten, nur eingebaute Module wo möglich, ohne Zugangsdaten.

**Test:**

* **Testwerkzeug:** eingebauter Testläufer `node --test` (`node:test`, Quelle 5; Status der Abdeckungsfunktion dort prüfen) oder Fremdwerkzeug. Wahl mit Begründung im Projekt; Annahme: eingebauter Läufer, solange er genügt (weniger Abhängigkeiten).
* **Schnittstellentests:** Server auf freiem Port starten, Anfragen senden, Antworten und Statuscodes prüfen, einschließlich Fehlerfälle.
* **Tests der Zugriffsschicht je Rolle und je Objekt:** Matrix als Testdaten; für jede Rolle erlaubte und verbotene Zugriffe; Standard verboten; fehlende Sitzung.
* Oberflächentests: `tech-react`. Schwachstellenprüfung (`npm audit`) in der Test-Pipeline.

## 5. Bausteine

**Umsetzung:**

* **Gemeinsame Module oder Pakete** (Arbeitsbereiche/Workspaces) für wiederkehrende Funktionen (Zugriffsschicht, Protokollierung, Fehlerbehandlung, Anbindung externer Dienste); Module rufen den Baustein auf und enthalten keine eigene Fassung.
* **Konfiguration je Modul** als Dateien (JSON/YAML), die beim Start gegen das Schema des Baustein-Katalogs geprüft werden (JSON Schema, Quelle 4 empfiehlt JSON-Schema-Prüfung für Eingaben); Start bricht bei ungültiger Konfiguration ab.
* Routen-Dateien enthalten nur Zuordnung von Pfad zu Baustein, keine Geschäftslogik.

**Erkennungsmerkmale für den `drift-checker`:**

1. Routen- oder Handler-Dateien (`routes/`, `app.get(`, `router.post(`, `fastify.route(`) mit eigener Logik (mehr als Aufruf des Bausteins, etwa SQL, Schleifen, Berechnungen) statt Aufruf des Bausteins.
2. Kopierte Hilfsfunktionen: gleiche oder nahezu gleiche Funktionskörper in mehreren Modulordnern (gleiche Namen wie `formatDate`, `parseId`, `sendMail` mehrfach definiert).
3. Hartkodierte Einstellungen im Modulcode (Ports, URLs, Limits, Schwellenwerte, Feld- oder Tabellennamen als Literale), die der Katalog als Konfiguration vorsieht.
4. Abhängigkeiten im `package.json` eines Moduls (`dependencies`), die der Katalog nicht kennt, oder gleiche Aufgabe mit zwei verschiedenen Paketen (zwei HTTP-Clients, zwei Datumsbibliotheken).

## 6. Rechtemodell

**Umsetzung:**

* Die **Zugriffsschicht** ist ein zentrales Modul bzw. eine Middleware, die für jede Anfrage Sitzung, Rolle, Matrix und Sichtbarkeitsbereich prüft und je Objekt durchsetzt. **Standard verboten**: Eine Route ohne Regel liefert 403.
* Alle Daten- und Fremdsystemzugriffe laufen nur über diese Schicht (nur sie importiert Datenbank- und Schnittstellen-Clients).
* **Identität nur aus der geprüften Sitzung** (signierte Sitzung oder geprüftes Token), nie aus Anfragedaten (Parameter, Header `X-User`, Body).
* Geheimnisvergleiche zeitkonstant (`crypto.timingSafeEqual`), Passwort-Hash mit `scrypt` (Quelle 4); Eingaben gegen Schema prüfen; Schutz vor Prototype Pollution (unsichere rekursive Zusammenführung vermeiden, Quelle 4).
* Zugangsdaten und Schlüssel aus der Umgebung, nie im Code.
* Das Berechtigungsmodell von Node.js (Abschnitt 4) ist Begrenzung der Laufzeit, **kein** Ersatz für die Zugriffsschicht der Anwendung.

**Erkennungsmerkmale für den `drift-checker`:**

1. Importe von Datenbank- oder Schnittstellen-Clients (`pg`, `mysql2`, `mongodb`, `better-sqlite3`, `node:sqlite`, `axios`, `node-fetch`, `fetch(`) außerhalb des Moduls der Zugriffsschicht.
2. Routen (`app.get(`, `router.use(`, …) ohne Einbindung der Zugriffsschicht (Middleware fehlt in der Registrierung der Route).
3. Rollenprüfung nur im Client (Bedingungen auf `user.role` im Browsercode ohne gleiche Prüfung im Server) oder Identität aus `req.body`, `req.query`, `req.headers['x-user']`.
4. Zugangsdaten im Code oder in Dateien des Repos (`password =`, `apiKey:`, `-----BEGIN`, `.env` im Repo, Zeichenketten mit `://user:pass@`) statt `process.env`.
5. Vergleich von Geheimnissen mit `===` statt `crypto.timingSafeEqual`.

## 7. Schemaänderungen und Rollback

**Schemaänderungen** der Datenhaltung (Datenbank, Dateien) über ein **Migrationswerkzeug**; Wahl mit Begründung im Projekt (z.B. ein Werkzeug des gewählten Datenzugriffspakets oder ein einfacher Läufer mit nummerierten SQL-/Skriptdateien). Welches Werkzeug im Skill zu empfehlen ist, wurde nicht geprüft: **Annahme ohne Empfehlung**.

* **Erst erweitern, später aufräumen:** neue Spalte/Feld/Tabelle hinzufügen (nullable oder mit Vorgabewert); Code liest alt und neu; Umschaltung; erst in einer späteren Version die alte Spalte entfernen.
* **Versionen der Anwendung während der Umstellung gleichzeitig lauffähig** (alte und neue Instanz am gleichen Schema).
* Migrationen sind wiederholbar (idempotent) und werden vor der Auslieferung gegen eine Kopie der Daten getestet.

**Rollback:**

* Rückkehr zur Vorversion der Anwendung samt `package-lock.json` (`npm ci`) und Konfiguration.
* Rückwärtsmigration oder Sicherung der Daten vor der Migration; was **nicht** rückgängig zu machen ist (gelöschte Spalten, Datenumwandlung), wird vor der Migration benannt.
* Laufzeitwechsel (Node-Version): Rückkehr auf die vorherige Linie, solange sie im Support ist (Quelle 2).

## 8. Fallstricke, Beispiel, Prüffragen

**Fallstricke:** Modulsysteme (ESM/CommonJS gemischt, `__dirname` in ESM nicht vorhanden); Zeitzonen und `Date`; unbehandelte Zusagen (Prozess kann beenden oder Fehler gehen verloren); Abhängigkeitsketten und Installationsskripte; EOL-Linie im Einsatz; Symbolische Verknüpfungen und bestehende Dateikennungen umgehen das Berechtigungsmodell (Quelle 7); `.env` im Repo.

**Beispiel (erfunden):** Dienst „Auftragsliste“ mit Modul `auftraege`. Die Route `GET /auftraege` ruft nur `zugriff.pruefe(sitzung, 'auftrag', 'lesen')` und dann den Baustein `liste()`. Konfiguration `auftraege.config.json` (Seitengröße, Spalten) wird beim Start gegen das Schema geprüft. Test: je Rolle ein Fall mit erlaubtem und verbotenem Zugriff.

**Prüffragen für den `technology-expert`:**

1. Welche LTS-Linie, und bis wann ist sie unterstützt?
2. Wer prüft neue Abhängigkeiten, und wie?
3. Wo liegt die Zugriffsschicht, und wie wird sie erzwungen?
4. Welches Migrations- und Testwerkzeug, mit welcher Begründung?
5. Was gehört nach `tech-typescript`, `tech-react`, `tech-docker`?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-09 |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
