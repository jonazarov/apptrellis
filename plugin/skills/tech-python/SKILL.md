---
name: tech-python
description: Fachwissen zu Python als Projekttechnologie (Skripte, Datenverarbeitung, Web-Backend, Werkzeuge, Testen mit Python). Laden bei Plattformvergleich, Prototyp, Entwicklung, Test, Entwurf von Bausteinen oder Rechtemodell oder Schemaänderungen in Python. Nicht für die Python-Werkzeuge und Hook-Skripte des Plugins selbst.
status: draft
version: 0.1.0
date: 2026-12-14
---
<!-- spec: SKL-01 -->

# Python

Python als Technologie des Projekts (Web-Backend, Datenverarbeitung, Automatisierung, Werkzeuge). Dieser Skill beschreibt, was der `technology-expert` und die Entwickler-Fachexperten wissen müssen, um Bausteine, Rechtemodell und Schemaänderungen in Python umzusetzen.

Abgrenzung:
* Die Python-Werkzeuge und Hook-Skripte des Plugins (TOL-nn, HOK-nn; Interpreter ab 3.10) sind nicht Gegenstand dieses Skills. Die Voraussetzung des Plugins gilt nicht automatisch für das Projekt: Die Python-Version des Projekts wird je Projekt gewählt (Abschnitt 1) und kann von der des Plugins abweichen.
* `tech-powershell`: Betriebs- und Windows-Administration. `tech-nodejs`/`tech-typescript`: alternative Backend-/Skriptsprache. `tech-docker`: Paketierung und Betrieb. `tech-power-bi`/`tech-react`: Auswertung bzw. Oberfläche, wenn sie nicht in Python gebaut werden.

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

**Eignung.** Skripte und Automatisierung, Datenverarbeitung (Import, Transformation, Auswertung), Web-Backends (Framework nach Wahl), Kommandozeilenwerkzeuge, Tests anderer Systeme. Plattformübergreifend (Windows, Linux, macOS).

**Stärken.** Große Standardbibliothek, riesiges Bibliotheksangebot, schnelle Entwicklung, gut lesbar, breite Verfügbarkeit von Fachwissen.

**Grenzen.**
* Oberflächen für Endnutzer nur über ein Web-Framework (serverseitige Templates oder getrenntes Frontend, z.B. `tech-react`) oder ein GUI-Toolkit; Python liefert selbst keine Oberfläche.
* Laufzeit und Verteilung: Der Zielrechner braucht einen Interpreter oder ein Paket/Container (`tech-docker`); Einzeldatei-Programme sind mit Zusatzwerkzeugen möglich, aber aufwendiger.
* Rechenintensive Schleifen sind langsam gegenüber kompilierten Sprachen (Annahme aus allgemeinem Fachwissen, nicht quellenbelegt).
* Interpreterversionen haben einen begrenzten Support-Zeitraum (siehe unten); veraltete Versionen erhalten keine Sicherheitskorrekturen.

**Unterstützte Python-Versionen** (Quelle: Python Developer's Guide, Abruf 2026-12-14; Termine laut Seite „scheduled“, können sich ändern):

| Zweig | Status | Erstveröffentlichung | Ende (EOL) |
|---|---|---|---|
| 3.15 | Bugfix | 2026-10-09 | 2031-10 |
| 3.14 | Bugfix | 2025-10-07 | 2030-10 |
| 3.13 | Security | 2024-10-07 | 2029-10 |
| 3.12 | Security | 2023-10-02 | 2028-10 |
| 3.11 | Security | 2022-10-24 | 2027-10 |

Zweige älter als 3.11 (z.B. 3.10) stehen nicht mehr in der Liste und gelten damit als nicht mehr unterstützt (Schluss aus der Tabelle; Enddatum von 3.10 nicht gesondert geprüft: unsicher). Empfehlung für neue Projekte: einen Zweig im Bugfix-Status oder den neuesten mit Security-Status wählen, die Wahl und das Enddatum im Projekt festhalten.

**Lizenz.** Python steht unter der Python Software Foundation License Version 2 (GPL-kompatibel, kommerzielle Nutzung erlaubt; Lizenztext und Urheberrechtsvermerk müssen bei Weitergabe erhalten bleiben). Mitgelieferte Drittkomponenten haben eigene Lizenzen (z.B. Apache 2.0 für OpenSSL 3.0+). Quelle: https://docs.python.org/3/license.html (Abruf 2026-12-14; keine Rechtsberatung). Übliche Bibliotheken haben verschiedene Lizenzen (z.B. MIT, BSD, Apache 2.0, aber auch GPL/LGPL): Lizenzprüfung aller Abhängigkeiten ist vor der Aufnahme zu fordern, besonders bei Weitergabe der Anwendung.

**Betriebskosten.** Python selbst kostet nichts; Kosten entstehen durch Hosting, Datenbank und Betrieb. Lokal ausgeführt nahe null.

**Eignung nach Projektklasse.** H (Hobby/privat): gut geeignet, lokal und ohne Hosting, Betriebskosten nahe null. Höhere Klassen: geeignet bei Wahl eines gepflegten Frameworks, Abhängigkeitspflege und Betriebskonzept.

## 2. Dokumentation

| Quelle | Link | Abrufdatum |
|---|---|---|
| Python-Dokumentation (Referenz, Tutorial) | https://docs.python.org/3/ | 2026-12-14 |
| Virtuelle Umgebungen (`venv`) | https://docs.python.org/3/library/venv.html | 2026-12-14 |
| Verpackung und Abhängigkeiten (Python Packaging User Guide) | https://packaging.python.org/ | 2026-12-14 |
| `pyproject.toml` schreiben | https://packaging.python.org/en/latest/guides/writing-pyproject-toml/ | 2026-12-14 |
| Stilrichtlinie PEP 8 | https://peps.python.org/pep-0008/ | 2026-12-14 |
| Unterstützte Versionen (Developer's Guide) | https://devguide.python.org/versions/ | 2026-12-14 |
| Lizenz | https://docs.python.org/3/license.html | 2026-12-14 |
| pytest (Projekt-Dokumentation, nicht Hersteller der Sprache; als Beispiel gewählt) | https://docs.pytest.org/ | 2026-12-14 (Einstiegsseite laut Spezifikation geprüft, Inhalt hier nicht im Einzelnen) |
| pip-audit (PyPA-Werkzeug, Prüfung auf bekannte Schwachstellen; als Beispiel) | https://pypi.org/project/pip-audit | 2026-12-14 |

Bezogene Version(en): Python 3.11 bis 3.15 (Stand der Liste 2026-12-14, Quelle oben). Frameworks, ORM und Testwerkzeuge werden je Projekt gewählt; Namen im Skill sind Beispiele, keine Vorgabe.

## 3. Zugangsprüfung

Zu Beginn abfragen (nie die Werte selbst festhalten):
* Interpreter vorhanden und Version (`python --version`; unter Windows ggf. `py -0`); passt sie zum gewählten Zweig aus Abschnitt 1?
* Paketverwaltung (`python -m pip --version`) und virtuelle Umgebung (`python -m venv` verfügbar).
* Zugriff auf Paketquellen: öffentlicher Index (PyPI) oder interner Spiegel? Ist der öffentliche Bezug in der Zielumgebung zulässig? Klären, bevor Abhängigkeiten gewählt werden.
* Dienste mit Zugangsdaten (Datenbank, APIs): Zugangsdaten nur über Umgebungsvariablen oder einen Secret-Speicher, nie im Code, nie in diesem Skill oder im Repo. Wem gehört der Zugang (privat oder Organisation)? Im Projekt festhalten (`project-profile.md`).
* Bei fehlendem Zugang: melden und den Projektleiter entscheiden lassen, nicht auf andere Wege ausweichen (z.B. Pakete von unbekannten Quellen).

Stand: Die Zugangsprüfung für Paketquellen hinter Zugangsdaten steht noch aus (KI-Umsetzung 9 Nr. 5).

## 4. Prototyp, Entwicklung, Test

**Umgebung und Struktur.**
* Je Projekt eine eigene virtuelle Umgebung (`python -m venv .venv`; Windows-Aktivierung `.venv\Scripts\Activate.ps1`, POSIX `source .venv/bin/activate`; Aktivierung ist optional, der Interpreter der Umgebung kann direkt aufgerufen werden). Die Umgebung ist nicht verschiebbar und wird nicht eingecheckt (`.venv` in `.gitignore`). Quelle: venv-Dokumentation, Abruf 2026-12-14.
* Projektmetadaten und Abhängigkeiten in `pyproject.toml` (Tabellen `[project]`, `dependencies`, `optional-dependencies`, `[dependency-groups]` für Entwicklungsabhängigkeiten, `[build-system]`). Quelle: Packaging User Guide, Abruf 2026-12-14.
* Reproduzierbarkeit: Abhängigkeiten festschreiben (exakte Versionen in einer Sperrdatei, z.B. `requirements.txt` mit Pins oder die Sperrdatei eines Werkzeugs nach Wahl). Der Packaging Guide behandelt Sperrdateien auf der geprüften Seite nicht: Werkzeugwahl ist unsicher und beim Bau des Projekts zu entscheiden.
* Quellcode in einem Paketordner (z.B. `src/<paket>/`), Tests getrennt (`tests/`), Konfiguration getrennt vom Code.

**Qualität.**
* Formatierung und Stil nach PEP 8; einen Formatierer und einen Linter nach Wahl festlegen und in der Pipeline ausführen.
* Typhinweise und statische Typprüfung für Schnittstellen der Zugriffsschicht und der Bausteine.
* Prüfung der Abhängigkeiten auf bekannte Schwachstellen, z.B. mit `pip-audit` (nutzt die Datenbank der Python Packaging Advisory; findet keine noch nicht gemeldeten bösartigen Pakete und nicht in jedem Fall transitive Schwachstellen; Abruf 2026-12-14).
* Konfiguration und Secrets aus Umgebungsvariablen oder Secret-Speicher; nie im Code oder in Testdaten; `.env`-Dateien nicht einchecken.

**Tests.**
* Einheitstests (schnell, ohne Netz und Datenbank), Integrationstests (gegen eine Testdatenbank/Testdienst), Tests der Rechte aus der Rechte-Matrix (Abschnitt 6). Werkzeug nach Wahl, Beispiel pytest.
* Oberflächentests bei Web-Frontends: Verweis auf den Browser-Test des Projekts (Browser-Werkzeug des Projekts), nicht in Python-Einheitstests nachbauen.
* Tests laufen in einer sauberen Umgebung (neue virtuelle Umgebung aus der Sperrdatei), nicht gegen Produktion.

**Prototyp gegenüber Entwicklung.** Prototyp: Einzeldatei oder kleine Struktur, Testdaten, feste Version, aber trotzdem eigene virtuelle Umgebung, keine Secrets im Code, keine echten Daten, Abhängigkeiten notiert. Entwicklung zusätzlich: Paketstruktur, festgeschriebene Abhängigkeiten, Linter und Typprüfung, Tests (auch Rechte), Schwachstellenprüfung, Migrationen (Abschnitt 7).

## 5. Bausteine

Der Baustein-Katalog wird je nach Oberflächenansatz umgesetzt:
* **Serverseitige Templates:** Makros/Partials als Bausteine (z.B. Tabelle, Formular, Filterleiste), je Baustein eine Datei; Module rufen den Baustein mit Konfiguration auf.
* **Getrenntes Frontend:** Komponentenbibliothek des Frontends (siehe `tech-react`); Python liefert Daten und Konfiguration.
* **Konfiguration als Daten je Modul:** Spalten, Felder, Filter, Sortierung als Datenstruktur (Datei oder Datenbank), nicht als Code im Modul. Einstellungen, die der Baustein-Katalog nicht kennt, werden nicht im Modul erfunden, sondern im Katalog ergänzt.
* **Projekte ohne Oberfläche** (reine Skripte, Datenverarbeitung): Bausteine als Modulfunktionen und Klassen in einem gemeinsamen Paket statt kopierter Skriptteile; Abschnitt 5 gilt dann für diese Bibliothek, die Oberflächenmerkmale entfallen (keine Oberfläche).

**Erkennungsmerkmale für den `drift-checker`** (prüfbar per Suche im Quellcode):
1. HTML/Markup, Inline-Styles (`style="`) oder eigene Tabellen-/Formular-Ausgabe (`<table`, `<form`, `<input` in Python-Zeichenketten oder Templates) in Modulcode außerhalb der Baustein-Module.
2. Ein Modul enthält Oberflächencode (Formatierung, Ausgabeaufbau) statt Konfiguration (Spalten, Felder, Filter als Daten).
3. Einstellungen/Optionen in Modulen, die im Baustein-Katalog nicht vorkommen.
4. Kopierte Funktionsblöcke mit gleichem Aufbau in mehreren Modulen statt Aufruf des Bausteins.

## 6. Rechtemodell

**Umsetzung.** Die zentrale Zugriffsschicht ist eine Dienstklasse oder ein Repository, das Rollen-, Operations- und Bereichsprüfung kapselt (z.B. `AccessService.check(user, operation, object)`), und über den Abhängigkeits-/Decorator-Mechanismus des Frameworks an jede Route/Aktion gebunden wird (z.B. ein Decorator `@requires(<regel>)` oder eine Abhängigkeit je Route). Durchsetzung serverseitig je Objekt (nicht nur je Route), Standard „verboten“ (nicht aufgeführte Kombination wird abgewiesen). Tests aus der Rechte-Matrix: je Rolle und Operation erlaubt/verboten, inklusive Objekte anderer Bereiche. Alle Fachdaten-Zugriffe gehen durch diese Schicht, auch Export, Suche und Statistik.

**Erkennungsmerkmale für den `drift-checker`:**
1. Direkte Datenzugriffe außerhalb der Zugriffsschicht: SQL-Zeichenketten (`SELECT`, `INSERT`, `UPDATE`, `DELETE`), ORM-Sitzungsaufrufe (z.B. `session.query`, `session.execute`, `Model.objects`), Datei-/API-Zugriff auf Fachdaten in Routen- oder Modulcode.
2. Route oder Aktion ohne Verweis auf eine Regel (kein Decorator/keine Abhängigkeit der Zugriffsschicht).
3. Eigene Rollenabfragen im Modul (z.B. `if user.role == "admin"`, `is_admin`, Vergleich mit Rollennamen) statt Regel der Zugriffsschicht.
4. Export, Suche, Statistik mit eigenem Datenzugriff (eigene Abfrage statt Dienst der Zugriffsschicht).
5. Standard „erlaubt“: fehlende Regel führt zu Zugriff statt Ablehnung.
6. Zugangsdaten für Datenquellen im Code oder gemeinsame Zugangsdaten, die die Rechte der Quelle umgehen.

## 7. Schemaänderungen und Rollback

* **Migrationswerkzeug** passend zum gewählten Datenzugriff verwenden (z.B. das zum ORM gehörende Werkzeug oder versionierte SQL-Skripte); Schema niemals von Hand in Produktion ändern.
* **Erweitern vor aufräumen:** Zuerst neue Spalten/Tabellen ergänzen (nullable oder mit Standardwert), Code so ändern, dass er alte und neue Struktur verträgt, Daten umstellen, erst in einer späteren Migration alte Elemente entfernen. Zwischen den Schritten liegt mindestens ein Release.
* **Migrationen** versioniert im Repo, reihenfolgetreu, wiederholbar auf einer leeren Testdatenbank; umkehrbar (Abwärtsmigration) oder als Vorwärtskorrektur dokumentiert, wenn Umkehr Datenverlust bedeuten würde.
* **Sicherung vor Migration:** Datenbanksicherung oder Kopie vor jeder Migration; Wiederherstellung einmal geprobt.
* **Rollback** von Code und Schema getrennt betrachten: Code-Rollback (frühere Version einspielen) ist nur möglich, wenn das Schema rückwärtsverträglich ist (Grund für „erweitern vor aufräumen“); Schema-Rollback über Abwärtsmigration oder Wiederherstellung der Sicherung.
* **Bei Skripten ohne Datenhaltung:** entfällt; es genügen versionierte Skripte im Repo und die Wiederherstellung der vorigen Version.

## 8. Fallstricke, Beispiele, Prüffragen

**Fallstricke.**
* Interpreter-Versionen: Plugin-Python (ab 3.10) und Projekt-Python sind getrennt zu betrachten; Versionen laufen aus dem Support (Abschnitt 1).
* Abhängigkeitskonflikte und fehlende Sperrdatei: „funktioniert bei mir“ ohne Pins.
* Virtuelle Umgebung verschoben oder eingecheckt: Skripte enthalten absolute Pfade, Umgebung neu anlegen (venv-Dokumentation).
* Zeitzonen: Zeiten intern in UTC speichern, nur zur Anzeige umrechnen (allgemeines Fachwissen).
* Windows: Aktivierungsskript kann durch die PowerShell-Ausführungsrichtlinie blockiert sein (siehe `tech-powershell`).
* Zeichenkodierung bei Dateizugriffen explizit angeben (`encoding="utf-8"`), Standard hängt vom System ab (allgemeines Fachwissen, nicht quellenbelegt).

**Beispiel (neutral, erfunden).** Eine Liste „Aufgaben“ wird als Modul mit Konfiguration `{"spalten": ["titel", "status"], "filter": ["status"]}` definiert; der Baustein „Tabelle“ gibt sie aus. Die Route trägt `@requires("aufgabe.lesen")`; der Dienst `AccessService` prüft Rolle, Operation und Bereich, bevor das Repository die Zeilen liefert.

**Prüffragen für den `technology-expert`.**
1. Welcher Python-Zweig wird gewählt, und wann endet sein Support?
2. Woher kommen Pakete (öffentlich/intern), und ist das zulässig?
3. Welches Framework und welcher Datenzugriff passen zu Rechtemodell und Migrationen?
4. Wie werden Abhängigkeiten festgeschrieben und auf Schwachstellen und Lizenzen geprüft?
5. Wo laufen die Tests, und woher kommen die Testdaten?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Entwurf) nach SKL-01 |
