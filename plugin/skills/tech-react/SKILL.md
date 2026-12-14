---
name: tech-react
description: "Fachwissen zu React (Bibliothek für Benutzeroberflächen im Browser: Komponenten, Oberfläche, Frontend, Formular, Zustand, Routing, Werkzeugkette, Server-Komponenten und Server-Funktionen). Laden bei Plattformvergleich, Prototyp, Entwicklung, Oberflächentest, Entwurf der Komponentenbibliothek als Baustein-Katalog oder bei Fragen zur serverseitigen Durchsetzung des Rechtemodells in der Oberfläche. Nicht für Server und Paketverwaltung (tech-nodejs), Typsystem (tech-typescript) oder Auslieferung (tech-docker)."
status: draft
version: 0.1.0
date: 2026-12-14
---
<!-- spec: SKL-11 -->

# React

React ist eine JavaScript-Bibliothek für Benutzeroberflächen aus Komponenten. Sie ist kein vollständiges Rahmenwerk: Routing, Datenabruf und Build kommen aus der gewählten Werkzeugkette. Dieser Skill behandelt Code, der im Browser läuft, und serverseitiges Rendern nur, soweit er die Oberfläche betrifft. Server, Zugriffsschicht und Paketverwaltung: `tech-nodejs` (SKL-09); Typsystem: `tech-typescript` (SKL-10); Auslieferung: `tech-docker` (SKL-13). Gestaltung (Design-Grundlage, Mockups) ist nicht Gegenstand. Stand aller Fakten: Abruf am 2026-12-14.

## Inhalt

1. [Einsatzgebiet](#1-einsatzgebiet)
2. [Dokumentation](#2-dokumentation)
3. [Zugangsprüfung](#3-zugangsprüfung)
4. [Prototyp, Entwicklung, Test](#4-prototyp-entwicklung-test)
5. [Bausteine](#5-bausteine)
6. [Rechtemodell](#6-rechtemodell)
7. [Schemaänderungen und Rollback](#7-schemaänderungen-und-rollback)
- [Fallstricke](#fallstricke)
- [Beispiele](#beispiele)
- [Prüffragen für den technology-expert](#prüffragen-für-den-technology-expert)
8. [Änderungsprotokoll](#8-änderungsprotokoll)

## 1. Einsatzgebiet

* **Einsatz:** interaktive Oberflächen im Browser. Geeignet für datenintensive Formulare, Listen mit Filter und Sortierung, Auswertungen mit Interaktion und Oberflächen mit vielen wiederverwendeten Bausteinen. Ein einfacher Ansatz mit serverseitig erzeugtem HTML genügt, wenn Seiten überwiegend lesend sind und kaum Interaktion nötig ist; React lohnt sich, sobald Zustand, Wiederverwendung und Interaktion überwiegen.
* **Stärken:** Komponentenmodell (Funktionen, die Markup liefern), Zustand je Komponente (`useState`), Zustand nach oben verschieben und über Eigenschaften (Props) weitergeben (Quelle 1); große Auswahl an Werkzeugen; Komponenten sind der natürliche Träger des Baustein-Katalogs.
* **Grenzen:**
  * Bibliothek statt Rahmenwerk: Routing, Datenabruf, Code-Aufteilung und Rendering-Strategien (SSR, SSG, Server-Komponenten) liefert die Werkzeugkette. Wer nur ein Build-Werkzeug wählt, erhält zunächst eine reine Browser-Anwendung (SPA) und muss Routing und Datenabruf selbst wählen (Quelle 3).
  * Zustandsverwaltung, Barrierefreiheit (Tastaturbedienung, Beschriftungen, Fokus) und Leistung liegen in der Verantwortung des Teams; die Quick-Start-Seite behandelt Barrierefreiheit nicht (Quelle 1).
  * Pflege der Abhängigkeiten: viele Pakete, hoher Aktualisierungsdruck; ein Sicherheitshinweis des React-Teams vom 2025-12-03 betraf Server-Komponenten (unauthentifizierte Ausführung von Code, behoben in 19.0.1, 19.1.2, 19.2.1; Folgemeldung 2025-12-11 zu Dienstverweigerung und Quelltext-Offenlegung, Quelle 4). Der Skill leitet daraus ab: React-Version und Rahmenwerk aktuell halten und Hinweise der Hersteller verfolgen.
  * Code im Client ist für Benutzer einsehbar und veränderbar; Geheimnisse und Berechtigungsentscheidungen gehören auf den Server (Abschnitt 6).
* **Lizenz und Kosten:** React steht unter der MIT-Lizenz (Quelle 5, Abruf 2026-12-14). Keine Lizenzkosten; Betriebskosten entstehen durch Hosting der Auslieferung (statische Dateien: gering; Server-Rendering: Serverbetrieb). Hinweis: Next.js wird laut Dokumentation von Vercel, React Router von Shopify gepflegt (Quelle 3); Lizenz und Kosten der gewählten Werkzeugkette sind **eigens mit Quelle zu belegen**, hier nicht geprüft. Eignung nach Projektklasse: H (Betriebskosten nahe null) mit statischer Auslieferung oder minimalem Server geeignet; E und T geeignet.

## 2. Dokumentation

| Quelle | Link | Abrufdatum |
|---|---|---|
| Quelle 1: React Dokumentation (Einstieg, Quick Start) | https://react.dev/learn | 2026-12-14 |
| React Referenz (Hooks, Komponenten, APIs, Direktiven, Compiler, Regeln von React) | https://react.dev/reference/react | 2026-12-14 |
| Quelle 2: Neues React-Projekt beginnen (Werkzeugkette) | https://react.dev/learn/start-a-new-react-project | 2026-12-14 |
| Quelle 3: React-Anwendung von Grund auf (Vite, Parcel, Rsbuild) | https://react.dev/learn/build-a-react-app-from-scratch | 2026-12-14 |
| Quelle 4: React Blog (Versionen, Sicherheitshinweise, Compiler) | https://react.dev/blog | 2026-12-14 |
| Quelle 5: React Repository (Lizenz MIT) | https://github.com/facebook/react | 2026-12-14 |
| Quelle 6: Server-Funktionen (`use server`, Sicherheitshinweise) | https://react.dev/reference/rsc/use-server | 2026-12-14 |
| Server-Funktionen (Übersicht) | https://react.dev/reference/rsc/server-functions | 2026-12-14 |

Bezogene Version(en): React 19.3 (angekündigt 2026-09-09), davor 19.2 (2025-10-01) und 19.0 (2024-12-05); React Compiler 1.0 (erste stabile Version 2025-10-07); alles laut Quelle 4. Werkzeugkette laut Quelle 2: empfohlen werden Rahmenwerke, genannt sind Next.js (App Router), React Router (v7) und Expo (für native Apps); als aufstrebend TanStack Start (Beta) und RedwoodSDK; Alternative ohne Rahmenwerk: Vite, Parcel oder Rsbuild. Der Hinweis auf die Einstellung von Create React App ist auf den abgerufenen Seiten **nicht enthalten** (nicht belegt); neue Projekte nicht mit älteren Einstiegen beginnen, sondern nach Quelle 2.

## 3. Zugangsprüfung

Zu Beginn abzufragen (nie Werte im Skill, Repo, Client-Code oder Bericht):

* Node.js-Version und Paketverwaltung (siehe `tech-nodejs`).
* Gewählte Werkzeugkette: Rahmenwerk oder Build-Werkzeug (Begründung mit Quelle; Empfehlung zum Abrufdatum: Rahmenwerk, wenn Routing, Datenabruf und Server-Rendering gebraucht werden, sonst Vite mit selbst gewählten Bausteinen; Quelle 2 und 3). Wird Server-Rendering oder werden Server-Funktionen gebraucht, ist ein Rahmenwerk Voraussetzung (die Dokumentation nennt Next.js App Router als derzeit vollständigste Umsetzung der Server-Komponenten).
* Browserziele (welche Browser und Versionen, Hilfstechniken).
* Zugang zum Paketregister (öffentlich oder privat).
* Eigentümer der Zugänge (privat oder Organisation): im Projekt festzuhalten (`project-profile.md`).

Bei fehlendem Zugang (z.B. Paketregister gesperrt): Prototyp mit festen, synthetischen Daten ohne neue Abhängigkeiten, Meldung im Rückbericht. Keine Zugangsdaten oder Schlüssel im Client-Code: alles, was im Client-Bündel steht, ist öffentlich.

## 4. Prototyp, Entwicklung, Test

**Prototyp:** klickbare Oberfläche aus Komponenten der Bibliothek (Abschnitt 5) mit festen, synthetischen Daten; keine echten Daten, keine Schlüssel. Ablauf je Rolle mit Platzhaltern darstellen.

**Entwicklung:**

* Komponentenaufbau: Funktionskomponenten, Namen beginnen mit Großbuchstaben, Hooks nur auf oberster Ebene von Komponenten oder anderen Hooks (Quelle 1). Die Regeln von React (Reinheit von Komponenten und Hooks) sind in der Referenz beschrieben; das ESLint-Plugin für Hooks prüft sie. Der React Compiler (stabil seit 1.0, Quelle 4) speichert Berechnungen automatisch zwischen; Einsatz ist eine Entscheidung mit Begründung.
* Zustand dort halten, wo er gebraucht wird; gemeinsam genutzten Zustand in den nächsten gemeinsamen Elternknoten heben (Quelle 1); Serverdaten vom Oberflächenzustand trennen.
* Formulare: Eingaben beschriften, Fehler anzeigen, nach dem Absenden Zustand für Laden, Erfolg und Fehler. Die Prüfung im Client dient der Bedienung; maßgeblich ist die Validierung auf dem Server.
* Fehler- und Ladezustände jeder Komponente, die Daten abruft (Fehlerzustand, Leerzustand, Ladezustand).
* Barrierefreiheit: semantische Elemente, Tastaturbedienung, Fokusführung, `alt`-Texte, Kontraste; als Abnahmekriterium prüfen.
* Leistung: große Listen aufteilen, Code nach Route aufteilen (Quelle 3), Größe der Abhängigkeiten beobachten.

**Test:**

* Komponententests (Darstellung und Verhalten einer Komponente mit festen Eingaben) und Oberflächentests im Browser. Welche Test-Werkzeuge genutzt werden, steht in der React-Dokumentation der abgerufenen Seiten **nicht**; die Auswahl ist eine Technologieentscheidung mit Begründung und Quelle, hier nicht vorgegeben.
* Oberflächentests im Browser: Ablauf je Rolle, einschließlich „Zugriff verweigert“ (der Server verweigert, die Oberfläche zeigt eine verständliche Meldung), Screenshots als Beleg. Die Verfügbarkeit von Browser-Werkzeugen hängt von der Plattform ab (`spec/platforms.md`: „Browser bedienen, Screenshot“; Codex offen).
* Test mit synthetischen Daten; Tests laufen ohne Zugriff auf Produktivsysteme.

## 5. Bausteine

**Umsetzung:**

* Die Komponentenbibliothek ist der Baustein-Katalog: je Baustein eine Komponente mit festgelegten Eigenschaften (Typen aus `tech-typescript`), an einer Stelle abgelegt (gemeinsames Paket oder Verzeichnis, im Projekt festgelegt).
* Konfiguration je Modul als Daten (z.B. Spalten einer Tabelle, Felder eines Formulars, Aktionen), die Komponenten der Bibliothek zusammensetzen; Module enthalten keine eigenen Formular-, Tabellen- oder Schaltflächen-Komponenten.
* Gestaltungswerte (Farben, Abstände, Schriftgrößen) zentral aus der Design-Grundlage, z.B. als Variablen oder Design-Token; Komponenten verwenden Namen, nicht Werte.

**Erkennungsmerkmale für den `drift-checker`:**

* Dateien mit `.tsx`/`.jsx` in Modulordnern, die Komponenten mit Namen wie `*Table*`, `*Form*`, `*Button*`, `*Dialog*`, `*Input*` definieren, statt sie aus der Bibliothek zu importieren; Prüfung: `export function`/`export default` in Modulordnern, deren Name dem Katalog entspricht.
* Inline-Gestaltung und fest codierte Werte außerhalb der zentralen Gestaltungswerte: `style={{` im Modulcode; Farbwerte (`#rrggbb`, `rgb(`, `hsl(`) und `px`-Werte in Modul-Stildateien oder Komponenten, die in den Gestaltungswerten nicht stehen.
* Komponenten mit einem Aufbau, der einem Katalog-Baustein gleicht (z.B. `<table>` mit `thead`/`tbody` oder `<form>` mit Absendeknopf im Modulordner), ohne Import aus der Bibliothek.
* Eigenschaften oder Einstellungen im Modul, die der Katalog für den Baustein nicht kennt (Props, die in der Typdefinition der Bibliothek fehlen; Konfigurationsschlüssel ohne Katalogeintrag).
* Bibliothek-Kopien: gleiche Komponentennamen in mehreren Modulordnern.

## 6. Rechtemodell

**Umsetzung:**

* Die Zugriffsschicht ist serverseitig; sie gehört nicht in den Client. Die Oberfläche blendet Elemente nach Rolle aus oder deaktiviert sie; das dient der Bedienung. Durchgesetzt wird auf dem Server, je Objekt.
* Daten kommen nur über die Schnittstellen der Zugriffsschicht in die Oberfläche (ein zentraler Datenzugriff, z.B. ein Client für die Schnittstelle der Anwendung), nicht über freie Abrufe aus Komponenten.
* Server-Komponenten und Server-Funktionen (Direktive `"use server"`) eines Rahmenwerks sind nach der Dokumentation öffentlich aufrufbar: „Argumente sind vollständig vom Client kontrolliert“; in jeder Server-Funktion ist zu prüfen, ob der angemeldete Benutzer die Aktion ausführen darf, und alle Argumente sind als nicht vertrauenswürdig zu validieren (Quelle 6). Das Ausblenden eines Knopfs schützt die Funktion nicht. Rückgaben gelangen zum Client; keine Daten zurückgeben, die der Aufrufer nicht sehen darf. Die Dokumentation nennt experimentelle Schnittstellen gegen versehentliche Weitergabe von Werten an den Client (Taint-Funktionen); Stand experimentell, nicht als Schutz zu verwenden.

**Erkennungsmerkmale für den `drift-checker`:**

* `fetch(`, `axios`, Schnittstellen-Clients oder Datenbank-SDKs (Paketnamen aus der Abhängigkeitsliste) in Komponentendateien (`*.tsx`, `*.jsx`) außerhalb des vorgesehenen Datenzugriffs-Verzeichnisses.
* Schlüssel, Tokens oder Dienstzugangsdaten im Client: `process.env.` oder `import.meta.env.` mit Präfixen, die ins Bündel gelangen (z.B. `NEXT_PUBLIC_`, `VITE_`, `REACT_APP_`) und Namen wie `KEY`, `SECRET`, `TOKEN`, `PASSWORD` enthalten; Zeichenketten mit Schlüsselmustern im Quelltext oder im gebauten Bündel.
* Rollenprüfung als einzige Prüfung: `if (rolle === ...)`, `user.role`, `isAdmin` in Komponenten, ohne dass derselbe Zugriff serverseitig geprüft wird (Gegenstelle auf dem Server fehlt).
* Dateien mit `"use server"` bzw. exportierte Funktionen darin ohne Prüfaufruf der Zugriffsschicht (Berechtigungsprüfung, Sitzungsprüfung) vor dem ersten Datenzugriff; Funktionen ohne Validierung ihrer Argumente.
* Speichern von Berechtigungsdaten als alleinige Quelle im Browser (`localStorage`, `sessionStorage`, Cookies ohne Serverprüfung).

## 7. Schemaänderungen und Rollback

* **Auswirkung auf die Oberfläche:** Komponenten tolerieren fehlende und zusätzliche Felder in Antworten; neue Felder erst als optional behandeln, dann Pflicht machen; Felder erst aus der Oberfläche entfernen, wenn kein Leser sie mehr nutzt (erst erweitern, später aufräumen). Typen aus dem Datenmodell ableiten (`tech-typescript`).
* **Alte Clients:** Während einer Umstellung können Browser noch das alte Bündel im Zwischenspeicher halten oder offene Registerkarten mit altem Stand haben; die Schnittstelle des Servers muss alte und neue Clients zeitweise bedienen (rückwärtsverträglich, ggf. versionierte Schnittstelle).
* **Umschalten über Konfiguration:** neue Funktionen hinter einem Schalter (Konfiguration auf dem Server), so dass sie ohne neue Auslieferung zurückgenommen werden können, wo sinnvoll.
* **Rollback:** die vorherige Auslieferung (Vorversion des Bündels) bleibt abrufbar und startbar (siehe `tech-docker`, Abschnitt 7); Zwischenspeicher-Verhalten beachten (Dateinamen mit Inhaltskennung, `index.html` nicht dauerhaft zwischenspeichern). Ein Rückgriff auf die Vorversion der Oberfläche setzt voraus, dass die Schnittstelle des Servers deren Aufrufe weiter bedient.

## Fallstricke

* Zustand am falschen Ort: zu hoch (unnötige Neuzeichnungen) oder zu tief (Geschwisterkomponenten brauchen ihn).
* Daten im Client: alles im Bündel ist einsehbar; Schlüssel und Berechtigungsentscheidungen gehören auf den Server.
* Server-Funktionen als „interne“ Funktionen betrachten: sie sind öffentlich aufrufbar (Quelle 6).
* Abhängigkeitsgröße: viele Pakete verlangsamen Laden und vergrößern die Angriffsfläche.
* Naive Code-Aufteilung kann Abruf-Kaskaden erzeugen (Quelle 3).
* Eigene Variante einer Katalog-Komponente „nur für dieses Modul“: erzeugt Einzelstücke.
* Veraltete Einstiege und Versionen: React-Version und Rahmenwerk gegen die Sicherheitshinweise des Blogs prüfen (Quelle 4).

## Beispiele

Neutral und erfunden (Konfiguration je Modul als Daten, Komponente aus der Bibliothek):

```tsx
// Modul "Artikelliste": nur Konfiguration, keine eigene Tabelle
const artikelListe: TabellenKonfiguration = {
  spalten: [{ feld: "bezeichnung", titel: "Bezeichnung" }, { feld: "menge", titel: "Menge" }],
  quelle: "artikel.liste", // Schnittstelle der Zugriffsschicht
};
export const ArtikelListe = () => <Tabelle konfiguration={artikelListe} />;
```

## Prüffragen für den technology-expert

* Wird ein Rahmenwerk oder nur ein Build-Werkzeug genutzt, und welche Funktionen (Routing, Datenabruf, Server-Rendering) fehlen dann?
* Wo läuft die Durchsetzung der Rechte, und wie sieht die Oberfläche aus, wenn der Server verweigert?
* Welche Version von React und Rahmenwerk, und sind bekannte Sicherheitshinweise eingearbeitet?
* Wie wird der Baustein-Katalog als Bibliothek abgelegt und wie verhindert man Einzelstücke?
* Wie werden Barrierefreiheit und Oberflächentests je Rolle nachgewiesen?

## 8. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
