---
status: approved
version: 1.1.0
date: 2026-12-15
---

# SKL-13 Technologie-Skill Docker

Ziel in `plugin/`: `skills/tech-docker/SKILL.md` (Skill-Name `tech-docker`)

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

Fachwissen zu Docker (Container, Images, Compose) in zwei Rollen: als lokales Test-System bzw. lokale Zielumgebung in Phase 3 und 4 und als Auslieferungsform. Docker ist keine Laufzeit der Anwendung und kein Ersatz für die Zugriffsschicht; Sprachen und Oberflächen behandeln die jeweiligen Skills.

## Quellen

* KI-Umsetzung: 3.5 (Inhalt eines Technologie-Skills, Nutzung, Lebenszyklus), 3.5.1 (Initiale Ausstattung: Docker); TPL-09 Abschnitt 5, 3.4 (`technology-expert`, `drift-checker`), 3.6 (Projektklassen).
* Konzept: Phase 2 „Architektur und Technologie“; Baustein-Katalog (Einheitlichkeit durch Bauweise); Rechtemodell (Zugriffsschicht); Projektklassen H, T, E.
* Andere Bestandteile: TPL-09 (Vorlage und Liste der initialen Skills, Nr. 13), AGT-06 (`technology-expert`), CMD-15 (`tech-add`).

## Auslöser und Voraussetzungen

* Der Skill wird geladen, wenn der Koordinator ihn einem Fachexperten übergibt, weil die Technologie für das Projekt infrage kommt oder gewählt ist (KI-Umsetzung 3.5, Nutzung), und vom `technology-expert` für die Bewertung. Die Beschreibung im Frontmatter steuert das Laden: Sie nennt die Technologie, Docker, Container, Image, Compose, lokale Zielumgebung, Test-System, Auslieferung.
* Voraussetzung für die Nutzung im Projekt: Die Zugangsprüfung (Pflichtabschnitt 3) ist durchgeführt; ohne Zugang meldet der Fachexperte das im Rückbericht.
* Voraussetzung für den Bau: Zugriff auf die offizielle Dokumentation (Abschnitt „Eingaben“).

## Eingaben

Pflichtlektüre beim Bau („muss vollständig gelesen werden“): TPL-09 (Vorlage), KI-Umsetzung 3.5 und 3.5.1, diese Spezifikation, `rules/core-rules.md`, `rules/security-baseline.md`.

Nachschlagen: Konzept (Baustein-Katalog, Rechtemodell, Projektklassen), `platforms.md`, ein bereits gebauter Technologie-Skill als Beispiel.

Offizielle Einstiegsseiten der Hersteller-Dokumentation (Einstieg für die Recherche; der Skill führt sie als Quellenverzeichnis mit Abrufdatum auf und vertieft sie durch Unterseiten):

| Thema | URL | Stand |
|---|---|---|
| Docker Dokumentation (Einstieg) | <https://docs.docker.com/> | geprüft 2026-12-14 |
| Docker Compose | <https://docs.docker.com/compose/> | geprüft 2026-12-14 |
| Docker Preisseite (Preise und Lizenzbedingungen) | <https://www.docker.com/pricing/> | geprüft 2026-12-15 |
| Docker Desktop Versionshinweise (Versionen und Unterstützung) | <https://docs.docker.com/desktop/release-notes/> | geprüft 2026-12-15 |
| Docker Engine Versionshinweise (Versionen und Unterstützung) | <https://docs.docker.com/engine/release-notes/> | geprüft 2026-12-15 |
| Docker Security Announcements (Sicherheitshinweise) | <https://docs.docker.com/security/security-announcements/> | geprüft 2026-12-15 |
| Docker Desktop Lizenzvereinbarung (Quelle für Lizenz und Kosten) | <https://docs.docker.com/subscription/desktop-license/> | geprüft 2026-12-14 |
| Dockerfile-Referenz | <https://docs.docker.com/reference/dockerfile/> | nicht geprüft (Annahme) |
| Bewährte Verfahren für Dockerfiles | <https://docs.docker.com/build/building/best-practices/> | nicht geprüft (Annahme) |


## Abgrenzung

* Laufzeit und Sprache der Anwendung im Container: `tech-nodejs` (SKL-09), `tech-typescript` (SKL-10), `tech-python` (SKL-01); Oberfläche: `tech-react` (SKL-11). Dieser Skill beschreibt die Hülle, nicht den Inhalt.
* Zwei Rollen, im Skill getrennt behandelt: (1) Test-System und lokale Zielumgebung für Entwicklung und Test, (2) Auslieferung als Image bzw. Compose-Beschreibung. Das Deployment auf einen Produktionsserver ist nicht Aufgabe der Agenten (KI-Umsetzung 6: kein Zugriff auf den Produktionsserver); der Skill beschreibt nur das Artefakt, das ein Mensch ausrollt.
* Hosts, die als Test-System gelten, stehen im Projekt (`project-profile.md`, Abschnitt „Umgebungen“), nicht im Skill.

## Ergebnisse

Datei `skills/tech-docker/SKILL.md` im Format der Plattform (Frontmatter mit `name: tech-docker` und Beschreibung, wann der Skill zu laden ist), Kopf nach TPL-02 (Status, Version, Datum, Änderungsprotokoll). Unterdateien (z.B. `reference.md` für lange Referenzen) nur, wo die `SKILL.md` sonst unübersichtlich wird; die `SKILL.md` verweist darauf. Die sieben Pflichtabschnitte in der Reihenfolge von TPL-09 behandeln mindestens folgende Themen:

### 1. Einsatzgebiet

* Einsatzgebiet: reproduzierbare lokale Zielumgebung und Test-System; Paketierung für die Auslieferung; Abbildung von Abhängigkeiten (Datenbank, Dienste) für Prototyp und Test.
* Stärken und Grenzen: Isolation und Reproduzierbarkeit, aber keine Sicherheitsgrenze im Sinne des Rechtemodells; Unterschiede Windows/Linux/Mac, Ressourcenbedarf, Datenhaltung in Volumes, Netzwerke.
* Art des Lizenzmodells und Kostentreiber: Docker Engine und Compose (quelloffen), Docker Desktop (eigene Nutzungsbedingungen, je nach Nutzung und Organisation kostenfrei oder Abonnement je Nutzer) und Alternativen (andere Container-Werkzeuge); Eignung nach Projektklasse (H: Betriebskosten nahe null). Keine Preise, Preisstufen in Beträgen, Versionsstände, Release-/Support-Daten und Sicherheitshinweise.

### 2. Dokumentation

* Quellenverzeichnis als Tabelle (Quelle, Beantwortet, Link, Abrufdatum): Einstiegsseiten und Unterseiten (Installation, Compose, Dockerfile, Sicherheit, Lizenz); Pflichtzeilen „Preise und Lizenzbedingungen“, „Versionen und Unterstützung“ (Docker Engine, Docker Desktop, Compose) und „Sicherheitshinweise“. Keine Zusammenfassung der Dokumentation (KI-Umsetzung 3.5).

### 3. Zugangsprüfung

* Zu Beginn abzufragen: ist Docker installiert und läuft der Dienst, Installationsrechte, Lizenzfrage für Docker Desktop bei Einsatz in einer Organisation (Entscheidung des Projektleiters), Zugang zu Image-Registern (öffentlich/privat), Ressourcen des Rechners.
* Bei fehlendem Docker: Entwicklung ohne Container; Test-System nur nach Entscheidung des Projektleiters.
* Zugangsdaten für Register nie im Skill, Repo oder Image; Zugang zum Produktionsserver wird nicht abgefragt oder genutzt; Eigentümer von Zugängen ist im Projekt festzuhalten.

### 4. Prototyp, Entwicklung, Test

* Prototyp und Entwicklung: lokale Zielumgebung mit Compose, Gesundheitsprüfungen, feste Versionen der Basis-Images (keine unbestimmte `latest`-Kennzeichnung), mehrstufige Builds, Ausführung ohne Administratorrechte im Container, Ausschlussdatei für den Build-Kontext, Umgebungswerte aus Dateien außerhalb des Repos.
* Test: reproduzierbares Test-System mit synthetischen Daten, Aufbau und Abbau per Befehl, Prüfung des Starts, Tests je Rolle gegen das laufende System; Aufräumen von Daten (Volumes) ausdrücklich beschrieben.
* Auslieferung: Aufbau der Images, Kennzeichnung mit Version, Prüfung auf bekannte Schwachstellen, keine Secrets in Images; die Auslieferung selbst führt ein Mensch durch.

### 5. Bausteine

* Umsetzung: gemeinsame Basis-Images und Compose-Abschnitte als wiederverwendbare Bausteine; Konfiguration je Modul über Umgebungsdateien bzw. Parameter.
* Erkennungsmerkmale für den `drift-checker`: Dockerfiles je Modul mit abweichendem Basis-Image oder abweichender Struktur; unbestimmte Image-Kennzeichnung (`:latest`); kopierte Dienstblöcke in Compose-Dateien statt Wiederverwendung; fest codierte Werte, die Konfiguration sein sollen.

### 6. Rechtemodell

* Umsetzung: Container sind keine Zugriffsschicht. Die Netzwerkgestaltung stellt sicher, dass die Datenhaltung nur von der Zugriffsschicht erreichbar ist (eigenes Netzwerk, keine nach außen veröffentlichten Ports der Datenhaltung); Dienste laufen mit geringsten Rechten.
* Erkennungsmerkmale: veröffentlichte Ports der Datenhaltung; Zugangsdaten der Datenhaltung in Diensten der Oberfläche; Einbindung des Docker-Sockets oder erhöhte Rechte (`privileged`, Ausführung als Administrator); Secrets in Image-Schichten, `ENV` der Dockerfile oder in versionierten Compose-Dateien.

### 7. Schemaänderungen und Rollback

* Schemaänderungen: Migrationen beim Start oder als eigener Schritt (Wahl mit Begründung), erst erweitern, später aufräumen; Sicherung des Daten-Volumes vor Änderungen; Vorversion und neue Version zeitweise nebeneinander lauffähig.
* Rollback: frühere Image-Version bleibt verfügbar und startbar; Daten in Volumes werden durch Rückkehr zur Vorversion nicht zurückgesetzt, daher Sicherung und rückwärtsverträgliche Migration; Warnhinweis auf Befehle, die Volumes löschen.

Kann-Abschnitte (TPL-09): Fallstricke (Pfade und Zeilenenden unter Windows, Dateirechte, Datenverlust beim Entfernen von Volumes, Ressourcen), neutrale Beispiele, Prüffragen für den `technology-expert`.

Rückbericht beim Bau an den Koordinator: gelesene Pflichtdateien, Quellen mit Abrufdatum, Annahmen, nicht belegte Aussagen.

## Regeln und Grenzen

* Geltende Regeldateien beim Bau: `rules/core-rules.md`, `rules/security-baseline.md`; Konventionen KI-Umsetzung 5.
* Der Skill enthält keine Zugangsdaten, Secrets, Projektinhalte, Personendaten und keine Angaben einer Organisation (Umgebungen, Konventionen, vorhandene Lizenzen: Regelwerk-Profil; projektbezogene Angaben: Projektdokumentation). Namen von Herstellern und Produkten sind zulässig.
* Tagesaktuelle Angaben (Preise, Lizenzbedingungen, Versionsstände, Release-/Support-Daten, Sicherheitshinweise) schreibt weder diese Spezifikation noch der Skill fest; der Skill verweist dafür auf sein Quellenverzeichnis (KI-Umsetzung 3.5). Aussagen aus der Dokumentation nennen ihre Quelle; Unsicheres ist gekennzeichnet.
* Der Skill beschreibt nur diese Technologie; für Angrenzendes verweist er auf den zuständigen Skill (Abschnitt „Abgrenzung“).
* Die Fachinhalte werden beim Bau aus der offiziellen Dokumentation recherchiert und belegt, aber nicht nacherzählt; diese Spezifikation legt nur fest, welche Themen der Skill behandelt.
* Erstellt wird der Skill nach TPL-09; Ablage in `plugin/` wie im Kopf angegeben. Er entsteht im Plugin-Repo über `spec/` → `plugin/` → `plugin/CHANGELOG.md` (KI-Umsetzung 3.8), nicht über `tech-add`.

## Abnahme

* Der Skill enthält die sieben Pflichtabschnitte in der Reihenfolge von TPL-09; ein Abschnitt, der nicht zutrifft, nennt „entfällt“ mit Begründung oder verweist auf den zuständigen Skill.
* Das Frontmatter enthält `name` und eine Beschreibung, die Technologie und Auslöser nennt; sie unterscheidet den Skill erkennbar von den Nachbar-Skills (Abschnitt „Abgrenzung“).
* Jedes unter „Ergebnisse“ genannte Thema ist behandelt oder ausdrücklich als nicht zutreffend bzw. offen vermerkt.
* Abschnitt 2 ist ein Quellenverzeichnis (Quelle, Beantwortet, Link, Abrufdatum) mit den Pflichtzeilen „Preise und Lizenzbedingungen“, „Versionen und Unterstützung“ und „Sicherheitshinweise“.
* Keine Preise, Preisstufen in Beträgen, Versionsstände, Release-/Support-Daten oder Sicherheitshinweise im Skill und keine Zusammenfassung der verlinkten Dokumentation (KI-Umsetzung 3.5); Abschnitt 1 nennt Art des Lizenzmodells und Kostentreiber.
* Abschnitt 5 enthält mindestens ein konkretes, am Code oder an Konfigurationsdateien prüfbares Erkennungsmerkmal für Einzelstücke, Abschnitt 6 mindestens eines für Zugriffe an der Zugriffsschicht vorbei; der `drift-checker` kann danach suchen, ohne Annahmen zu treffen.
* Der Skill behandelt die Rollen „Test-System“ und „Auslieferung“ getrennt und nennt den Verzicht auf Zugriff der Agenten auf den Produktionsserver.
* Die Lizenzbedingungen für Docker Desktop sind nur als Verweis auf die Quelle genannt, nicht als Auslegung.
* Der Skill enthält keine Secrets, Zugangsdaten, Projekt-, Personen- oder Organisationsdaten (Prüfung durch den `independent-reviewer` mit leerem Kontext).
* Die Zugangsprüfung nennt, wem der Zugang gehört (privat oder Organisation) als im Projekt festzuhaltende Angabe und was bei fehlendem Zugang geschieht.

## Annahmen und offene Punkte

* Annahme: Dockerfile-Referenz und Best-Practice-Seite sind nicht geprüft; beim Bau zu bestätigen.
* Annahme: Alternativen zu Docker Desktop werden im Skill nur genannt, soweit die Quelle oder die Lizenzfrage das erfordert.
* Offen: Wie das lokale Test-System in Phase 3/4 genau aussieht (Umfang der lokalen Zielumgebung), legen die Quellen nicht fest; der Skill beschreibt nur das Verfahren.
* Annahme: Skill-Name `tech-docker` laut TPL-09 Abschnitt 5 (dort als Annahme geführt).
* Offen: Wie der Skill auf Plattformen ohne Skill-Format (Codex) abgebildet wird, regelt `platforms.md`.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis; freigegeben durch den Projektleiter |
