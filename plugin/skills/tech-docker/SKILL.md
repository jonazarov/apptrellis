---
name: tech-docker
description: "Fachwissen zu Docker (Container, Images, Dockerfile, Compose): lokales Test-System für Prototyp, Entwicklung und Test sowie Auslieferungsform; Lizenz von Docker Desktop. Nicht für Sprache und Inhalt der Anwendung."
status: draft
version: 0.2.0
date: 2026-12-15
---
<!-- spec: SKL-13 -->

# Docker

Docker führt Anwendungen in isolierten Containern aus, die aus Images entstehen; Compose beschreibt mehrere Container, Netzwerke und Volumes in einer Datei. Dieser Skill beschreibt die Hülle, nicht den Inhalt: Laufzeit und Sprache `tech-nodejs`, `tech-typescript`, `tech-python`, Oberfläche `tech-react`. Docker ist keine Laufzeit der Anwendung und kein Ersatz für die Zugriffsschicht.

**Zwei Rollen, getrennt behandelt:**

* **Rolle A, Test-System und lokale Zielumgebung:** reproduzierbare lokale Umgebung für Prototyp, Entwicklung und Test mit synthetischen Daten; Agenten dürfen sie aufbauen und abbauen.
* **Rolle B, Auslieferung:** Image und Compose-Beschreibung als Artefakt. **Die Auslieferung und das Ausrollen auf einen Produktionsserver führt ein Mensch durch. Agenten haben keinen Zugriff auf den Produktionsserver (KI-Umsetzung 6) und fragen keinen Zugang dazu ab.**

Welche Hosts als Test-System gelten, steht im Projekt (`project-profile.md`, Abschnitt „Umgebungen“), nicht hier.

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

* **Einsatz:** (A) reproduzierbare lokale Zielumgebung und Test-System, Abbildung von Abhängigkeiten (Datenbank, Dienste) für Prototyp und Test; (B) Paketierung für die Auslieferung.
* **Stärken:** Isolation und Reproduzierbarkeit; gleiche Umgebung für alle Beteiligten; Aufbau und Abbau per Befehl; Compose beschreibt Dienste, Netzwerke und Volumes in einer Datei und gilt laut Dokumentation für Entwicklung, Test, CI und Betrieb (Quelle 2).
* **Grenzen:**
  * Container sind **keine Sicherheitsgrenze im Sinne des Rechtemodells**: sie ersetzen keine Zugriffsschicht (Abschnitt 6). Der Docker-Daemon braucht normalerweise Administratorrechte, außer im Rootless-Modus; wer den Daemon steuert, kann Host-Verzeichnisse in Container einbinden (Quelle 7).
  * Unterschiede zwischen Windows, Linux und Mac (Dateisystem, Pfade, Zeilenenden, Leistung der eingebundenen Verzeichnisse), Ressourcenbedarf (Speicher, CPU; per Limits begrenzbar, Quelle 8), Datenhaltung in Volumes, Netzwerke.
  * Daten in Volumes überleben das Entfernen von Containern (Abschnitt 7).
* **Lizenzmodell und Kostentreiber** (Quellen 3, 4, 5, 15; keine Auslegung):
  * **Docker Engine und Docker Compose** sind quelloffen (Apache-Lizenz); für die Engine leistet Docker laut Dokumentation keinen Support.
  * **Docker Desktop** hat eigene Nutzungsbedingungen: Je nach Art der Nutzung und Größe der Organisation ist die Nutzung kostenfrei oder ein bezahltes Abonnement je Nutzer nötig. Das ist **nur ein Verweis; die Einordnung des Einzelfalls ist keine Aufgabe des Skills** und wird vom Projektleiter bzw. der Organisation entschieden (Abschnitt 3). Aktuelle Bedingungen und Preise über die Quellen 5 und 15 abrufen und in der Projektdokumentation festhalten.
  * Kostentreiber: Docker Desktop in Organisationen, ergänzende kostenpflichtige Dienste (z.B. Schwachstellenprüfung mit Docker Scout, Quelle 9; Umfang und Kosten nicht geprüft), Hosting und Betrieb der Container.
  * Alternativen zu Docker Desktop (andere Container-Werkzeuge, Docker Engine direkt unter Linux): nur genannt, soweit die Lizenzfrage das erfordert; Eignung und Lizenz sind eigens zu belegen.
* **Eignung nach Projektklasse:** H (Betriebskosten nahe null) mit Docker Engine unter Linux oder nach geklärter Lizenz für Docker Desktop; E und T geeignet.

## 2. Dokumentation

Quellenverzeichnis. Tagesaktuelle Angaben (Preise, Lizenzbedingungen, Versionen, Unterstützung, Sicherheitshinweise) werden über die Quellen 5, 6, 15, 16 und 17 bei Bedarf abgerufen und in der Projektdokumentation festgehalten; im Projekt die tatsächlich installierte Version feststellen (`docker version`, `docker compose version`).

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| Quelle 1: Docker Dokumentation (Einstieg) | Überblick, Produkte | https://docs.docker.com/ | 2026-12-14 |
| Quelle 2: Docker Compose | Compose-Dateien, Befehle | https://docs.docker.com/compose/ | 2026-12-14 |
| Quelle 3: Docker Engine installieren | Plattformen, Lizenz der Engine | https://docs.docker.com/engine/install/ | 2026-12-14 |
| Quelle 4: Docker Compose Repository | Lizenz von Compose | https://github.com/docker/compose | 2026-12-14 |
| Quelle 5: Preise und Lizenzbedingungen (Docker Desktop Lizenzvereinbarung) | Nutzungsbedingungen von Docker Desktop | https://docs.docker.com/subscription/desktop-license/ | 2026-12-14 |
| Quelle 6: Versionen und Unterstützung (Docker Desktop Versionshinweise) | aktuelle Version von Docker Desktop mit gebündelter Engine und Compose | https://docs.docker.com/desktop/release-notes/ | 2026-12-14 |
| Quelle 7: Sicherheit der Docker Engine | Angriffsfläche, Rootless, Fähigkeiten | https://docs.docker.com/engine/security/ | 2026-12-14 |
| Quelle 8: Ressourcenbegrenzung von Containern | Speicher- und CPU-Limits | https://docs.docker.com/engine/containers/resource_constraints/ | 2026-12-14 |
| Quelle 9: Docker Scout | Prüfung von Images auf Schwachstellen | https://docs.docker.com/scout/ | 2026-12-14 |
| Quelle 10: Dockerfile-Referenz | Anweisungen des Dockerfile | https://docs.docker.com/reference/dockerfile/ | 2026-12-14 |
| Quelle 11: Bewährte Verfahren für Dockerfiles | Aufbau kleiner, sicherer Images | https://docs.docker.com/build/building/best-practices/ | 2026-12-14 |
| Quelle 12: Compose, Startreihenfolge und Gesundheitsprüfung | `depends_on`, Healthcheck | https://docs.docker.com/compose/how-tos/startup-order/ | 2026-12-14 |
| Quelle 13: `docker compose down` | Wirkung auf Container, Netzwerke, Volumes | https://docs.docker.com/reference/cli/docker/compose/down/ | 2026-12-14 |
| Quelle 14: Compose `extends` | Wiederverwendung von Dienstbeschreibungen | https://docs.docker.com/compose/how-tos/multiple-compose-files/extends/ | 2026-12-14 |
| Quelle 15: Preise und Lizenzbedingungen (Preisseite) | aktuelle Abonnements und Preise | https://www.docker.com/pricing/ | 2026-12-15 |
| Quelle 16: Versionen und Unterstützung (Engine-Versionshinweise) | aktuelle Version der Docker Engine, Änderungen | https://docs.docker.com/engine/release-notes/ | 2026-12-15 |
| Quelle 17: Sicherheitshinweise (Docker Security Announcements) | offene Schwachstellen und korrigierte Versionen der Docker-Produkte | https://docs.docker.com/security/security-announcements/ | 2026-12-15 |
| Compose-Datei-Referenz | Optionen in Compose-Dateien | https://docs.docker.com/reference/compose-file/ | 2026-12-14 |

## 3. Zugangsprüfung

Zu Beginn abzufragen (nie Werte im Skill, Repo oder Image):

* Ist Docker installiert und läuft der Dienst (`docker version`, `docker compose version`)? Version?
* Installationsrechte auf dem Rechner (Docker braucht Administratorrechte bzw. Gruppenzugehörigkeit; unter Windows/Mac meist Docker Desktop).
* **Lizenzfrage für Docker Desktop** bei Einsatz in einer Organisation: **Entscheidung des Projektleiters**; der Skill verweist nur auf Quelle 5. Unter Linux ist Docker Engine ohne Desktop möglich (Quelle 3).
* Zugang zu Image-Registern (öffentlich oder privat; Anmeldung für private Register).
* Ressourcen des Rechners (Arbeitsspeicher, CPU, Plattenplatz).
* Eigentümer der Zugänge (privat oder Organisation): im Projekt festzuhalten (`project-profile.md`).
* **Zugang zum Produktionsserver wird nicht abgefragt und nicht genutzt.** Die Prüfung der Werkzeuge für den Produktionsserver steht noch aus (KI-Umsetzung 9 Nr. 5); kein Werkzeug dafür gilt als geprüft.

Bei fehlendem Docker: Entwicklung ohne Container; ein Test-System aus Containern nur nach Entscheidung des Projektleiters (anderes Verfahren wählen oder installieren lassen). Zugangsdaten für Register nie im Skill, Repo, Image oder Bericht.

## 4. Prototyp, Entwicklung, Test

### Rolle A: Test-System und lokale Zielumgebung

* **Lokale Zielumgebung mit Compose:** ein Dienst je Aufgabe (Anwendung, Datenhaltung, Hilfsdienste); Datenhaltung in benannten Volumes; eigenes Netzwerk. Für Phase 3/4 genaue Umfangsfestlegung (welche Dienste die lokale Zielumgebung umfasst) fehlt in den Quellen; der Skill beschreibt nur das Verfahren (Annahme/offen).
* **Gesundheitsprüfungen:** Healthcheck für Dienste, die Zeit zum Start brauchen; abhängige Dienste starten mit `depends_on` und `condition: service_healthy`; sonst wartet Compose nur auf „läuft“ (Quelle 12).
* **Feste Versionen** der Basis-Images (Tag mit Version, besser Digest), keine unbestimmte `latest`-Kennzeichnung (ohne Tag nimmt der Build `latest` an, Quelle 10; Digest macht reproduzierbar, verhindert aber automatische Sicherheitskorrekturen, daher bewusst aktualisieren, Quelle 11).
* **Mehrstufige Builds** (`FROM … AS`), nur Ergebnisse in die letzte Stufe kopieren (`COPY --from`, Quelle 10, 11); **Ausschlussdatei** (`.dockerignore`) für den Build-Kontext (Quelle 11).
* **Ausführung ohne Administratorrechte** im Container: eigener Benutzer mit fester UID/GID und `USER` (Quelle 10, 11).
* **Umgebungswerte** aus Dateien außerhalb des Repos (`env_file` bzw. Variablen aus der Umgebung); keine Werte in der Compose-Datei, die geheim sind; Beispieldatei mit erfundenen Werten ins Repo, echte Datei in `.gitignore`.
* **Test-System:** Aufbau mit `docker compose up -d` (Prüfung des Starts: Gesundheit aller Dienste, `docker compose ps`), Abbau mit `docker compose down`; Tests je Rolle gegen das laufende System mit **synthetischen Daten**. Aufräumen der Daten ausdrücklich: `docker compose down` entfernt Container und Netzwerke, **nicht die benannten Volumes**; `docker compose down -v` (`--volumes`) entfernt auch benannte und anonyme Volumes (Quelle 13) und löscht damit die Daten. Das Test-System enthält nie echte Daten.
* **Ressourcen:** bei knappen Rechnern Limits setzen (`--memory`, `--cpus`, Quelle 8).

### Rolle B: Auslieferung

* **Aufbau der Images** reproduzierbar aus dem versionierten Quelltext; **Kennzeichnung mit Version** (nicht nur `latest`); Metadaten (Label) zu Version und Quelle.
* **Prüfung auf bekannte Schwachstellen** (Docker Scout oder gleichwertiges Werkzeug, Quelle 9; Werkzeugwahl und Kosten sind zu klären), Ergebnis im Bericht.
* **Keine Secrets in Images** (`ENV` bleibt im Image und ist mit `docker inspect` lesbar; `ARG` wird nicht in das fertige Image übernommen, ist aber im Build sichtbar; für Build-Secrets `RUN --mount=type=secret`, Quelle 10, 11).
* Die **Auslieferung selbst führt ein Mensch durch**; der Agent liefert Image-Beschreibung, Compose-Beschreibung (ohne Secrets, mit Platzhaltern) und Anleitung; er greift nicht auf den Produktionsserver zu und stößt kein Ausrollen an.
* Kleine, vertrauenswürdige Basis-Images für das Endergebnis (Quelle 11).

## 5. Bausteine

**Umsetzung:**

* Gemeinsame **Basis-Images** (z.B. eine Basis je Laufzeit) und **Compose-Abschnitte** als wiederverwendbare Bausteine; Wiederverwendung über `extends` (Quelle 14: wiederverwendet Einstellungen eines Dienstes aus anderer oder gleicher Datei; wird von `docker stack deploy` nicht unterstützt) oder `include`/mehrere Compose-Dateien (Details der Seite **nicht gelesen**, Dokumentation prüfen).
* **Konfiguration je Modul** über Umgebungsdateien bzw. Parameter; Module enthalten keine eigenen Basis-Dockerfiles.

**Erkennungsmerkmale für den `drift-checker`:**

* `Dockerfile*` in Modulordnern mit abweichender `FROM`-Zeile (anderes Basis-Image als die gemeinsame Basis) oder abweichendem Aufbau (z.B. ohne mehrstufigen Build, ohne `USER`).
* `FROM` oder `image:` mit `:latest` oder ohne Tag (Suche: `FROM [^ ]+$` ohne `:`; `image: .*:latest`).
* In Compose-Dateien identische oder fast identische Dienstblöcke (kopierte `build:`/`image:`-, `environment:`-, `healthcheck:`-Abschnitte) statt `extends` bzw. gemeinsamen Abschnitts.
* Fest codierte Werte (Hostnamen, Ports, Kennungen, Zugangsdaten), die Konfiguration sein sollen: Zeichenketten in `environment:`-Abschnitten statt `env_file:`/Variablen `${…}`; `ENV`-Zeilen mit Konfigurationswerten im Dockerfile.

## 6. Rechtemodell

**Container sind keine Zugriffsschicht.** Die Durchsetzung von Rechten (je Objekt, auf dem Server) leistet die Zugriffsschicht der Anwendung (`tech-nodejs`). Docker trägt dazu bei, dass der Weg an ihr vorbei nicht möglich ist:

* **Netzwerk:** Datenhaltung nur von der Zugriffsschicht erreichbar: eigenes internes Netzwerk; Datenhaltung ohne nach außen veröffentlichte Ports (`ports:` nur für Dienste, die von außen erreichbar sein sollen; `expose` bzw. interne Netzwerke für interne Dienste); Oberflächen-Dienste haben keinen Netzwerkpfad zur Datenhaltung.
* **Geringste Rechte:** Dienste laufen als Nicht-Administrator (`USER`); nicht benötigte Linux-Fähigkeiten entfernen (die Dokumentation empfiehlt, alle Fähigkeiten außer den benötigten zu entfernen, Quelle 7); keine erweiterten Rechte; Dateisystem schreibgeschützt, wo möglich.
* Der Docker-Daemon ist ein Zugriffspfad mit hohen Rechten: wer ihn steuert, kann Host-Verzeichnisse einbinden (Quelle 7). Der Docker-Socket gehört deshalb nicht in Dienste der Anwendung.
* Die Details der Compose-Optionen (`cap_drop`, `read_only`, `security_opt`, `privileged`, `user`) stehen in der Compose-Datei-Referenz; die abgerufene `services`-Seite deckte sie nicht ab: vor Verwendung nachschlagen.

**Erkennungsmerkmale für den `drift-checker`:**

* In Compose-Dateien: `ports:` bei Diensten der Datenhaltung (z.B. Abbildungen wie `"5432:5432"`, `"3306:3306"`, `"27017:27017"`, `"6379:6379"`, oder `0.0.0.0:`); Datenhaltung im Standardnetzwerk zusammen mit Oberflächen-Diensten statt in einem internen Netzwerk (`internal: true`).
* Zugangsdaten der Datenhaltung (Variablen wie `*_PASSWORD`, `DATABASE_URL`, `DB_*`) in Diensten der Oberfläche (`environment:`/`env_file:` dieser Dienste).
* `/var/run/docker.sock` oder `docker.sock` in `volumes:`; `privileged: true`; `user: root`, `user: "0"` oder fehlendes `USER` im Dockerfile der Endstufe; `cap_add:`, `network_mode: host`, `pid: host`.
* Secrets in Image-Schichten und Dateien: `ENV`/`ARG` mit Namen wie `PASSWORD`, `SECRET`, `TOKEN`, `KEY` im Dockerfile; Literal-Werte hinter solchen Namen in versionierten Compose-Dateien; `COPY .env`, `COPY . .` ohne `.dockerignore`-Eintrag für `.env`.
* Fehlende `.dockerignore` neben einem Dockerfile.

## 7. Schemaänderungen und Rollback

* **Schemaänderungen (Migrationen):** beim Start der Anwendung oder als eigener Schritt (z.B. eigener Dienst oder einmaliger Befehl vor dem Start der neuen Version); Wahl begründen: eigener Schritt ist leichter zu steuern und zu wiederholen, Start-Migration einfacher, aber riskant bei mehreren Instanzen. **Erst erweitern, später aufräumen** (rückwärtsverträglich).
* **Sicherung des Daten-Volumes vor Änderungen** (Export bzw. Sicherung der Datenhaltung); Wiederherstellung einmal im Test-System üben.
* **Nebeneinander:** Vorversion und neue Version müssen zeitweise mit demselben Schema lauffähig sein.
* **Rollback (Rolle B, im Artefakt):** frühere Image-Version bleibt verfügbar und startbar (Versionskennzeichnung, nicht überschreiben); die Anleitung für den Menschen nennt die Rückkehr zur Vorversion.
* **Daten in Volumes werden durch Rückkehr zur Vorversion nicht zurückgesetzt:** daher Sicherung und rückwärtsverträgliche Migration.
* **Warnhinweis:** Befehle, die Daten löschen, sind ausdrücklich gekennzeichnet: `docker compose down -v` / `--volumes` (Quelle 13), `docker volume rm`, `docker volume prune`, `docker system prune --volumes`. Diese nie ohne Sicherung und nie gegen ein System mit echten Daten ausführen; im Test-System nur nach Bestätigung des Projektleiters, wenn dort schützenswerte Daten stehen könnten.
* **Rolle A:** Zurücksetzen des Test-Systems heißt `down -v` und neu aufbauen; Test-Daten sind synthetisch und neu erzeugbar.

## 8. Fallstricke, Beispiele, Prüffragen

### Fallstricke

* Pfade und Zeilenenden unter Windows (Skripte mit CRLF im Container; Pfade mit Laufwerksbuchstaben in `volumes:`); Dateirechte eingebundener Verzeichnisse.
* **Datenverlust beim Entfernen von Volumes** (`down -v`, Aufräumbefehle).
* `latest` oder unbestimmte Basis-Images ändern ohne Zutun das Ergebnis.
* `ENV` mit Secrets bleibt in Image-Schichten lesbar (Quelle 10, 11).
* Ressourcenbedarf: Docker Desktop auf kleinen Rechnern; Plattenverbrauch durch Images und Volumes.
* Veröffentlichte Ports der Datenhaltung „nur zum Testen“ bleiben stehen.
* „Läuft im Container“ gilt nicht als Rechteprüfung: der Rechtetest läuft gegen die Zugriffsschicht.

### Beispiele

Neutral und erfunden (Compose, Auszug):

```yaml
services:
  app:
    build: .
    env_file: [.env]            # echte Datei nicht im Repo; .env.example mit erfundenen Werten
    networks: [front, back]
    depends_on:
      db: { condition: service_healthy }
    ports: ["8080:8080"]
  db:
    image: postgres:17.2        # feste Version; Beispiel erfunden
    networks: [back]            # kein ports: -> nicht von außen erreichbar
    volumes: [dbdata:/var/lib/postgresql/data]
    healthcheck: { test: ["CMD-SHELL", "pg_isready"], interval: 10s, retries: 5 }
networks:
  front: {}
  back: { internal: true }
volumes:
  dbdata: {}
```

### Prüffragen für den technology-expert

* Ist die Rolle klar: Test-System, Auslieferung oder beides, und wer rollt aus?
* Ist die Lizenz für Docker Desktop beim Projektleiter entschieden?
* Welche Dienste gehören zur lokalen Zielumgebung, und sind alle Basis-Images fest versioniert?
* Ist die Datenhaltung nur von der Zugriffsschicht erreichbar, und gibt es veröffentlichte Ports?
* Wie werden Sicherung, Migration und Rollback der Daten getestet?
* Welche Befehle löschen Daten, und sind sie gekennzeichnet?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
