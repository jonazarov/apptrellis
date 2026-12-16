# AppTrellis

**Deutsch** · [English](README.en.md)

AppTrellis ist ein Plugin für KI-Coding-Agenten (zunächst Claude Code), das die Entwicklung einer Anwendung von der ersten Idee bis zum Betrieb begleitet. Der Mensch führt als Projektleiter; ein Koordinator und spezialisierte Fachexperten arbeiten zu. Grundsatz: erst Dokumentation, dann Konfiguration, dann Code.

> **Stand:** Version 0.4 für Claude Code, in Erprobung.

**Inhalt:** [Die Idee](#die-idee) · [Die Vision](#die-vision) · [Phasenmodell](#phasenmodell) · [Installation und erste Schritte](#installation-und-erste-schritte) · [Aufbau dieses Repos](#aufbau-dieses-repos)

## Die Idee

AppTrellis ist ein Satz aus Fachexperten, Befehlen und Regeln für die KI-gestützte Anwendungsentwicklung. Der Name verbindet „App“ mit „Trellis“ (Rankgitter): Anwendungen wachsen geordnet an einem Gerüst.

Das Versprechen: von der ersten Idee über die fachliche und technische Umsetzung bis zur Produktion aus einer Hand, und danach dauerhaft einheitlich und wartbar.

AppTrellis ist der Versuch, zwei Dinge zu vereinen, die sich sonst ausschließen:

| | Vibe Coding | Klassische Entwicklung | AppTrellis |
|---|---|---|---|
| Geschwindigkeit | hoch | niedrig | hoch: die KI schreibt Spezifikation, Konfiguration und Code |
| Zuverlässigkeit | Zufall | hoch, durch Prozess und Erfahrung | hoch, durch die Bauweise |

Konsistenz und Zuverlässigkeit entstehen dabei nicht durch nachträgliches Angleichen, sondern „by Design“:

* **Dokumentation vor Konfiguration vor Code.** Bevor eine Zeile Code entsteht, sind die fachliche Spezifikation (WAS) und der technische Entwurf (WIE) geschrieben und von Ihnen freigegeben.
* **Jedes Element wird einmal gebaut.** Tabellen, Formulare und Dialoge sind Bausteine aus einem Katalog; Module konfigurieren sie nur. Dasselbe gilt für Zugriffsrechte: ein Rechtemodell, an einer Stelle durchgesetzt.
* **Regeln werden technisch erzwungen.** Hooks verhindern zum Beispiel Code ohne freigegebenen Entwurf, Secrets im Repo oder echte Personendaten in Tests.
* **Der Mensch entscheidet.** Freigaben, Merge und Release erfolgen nur nach Ihrer ausdrücklichen Bestätigung. Auf den Produktionsserver greift kein Agent zu.

## Die Vision

Sie treten der KI gegenüber wechselnd in zwei Rollen auf: als **Kunde**, der Ideen und Anforderungen einbringt, und als **Projektleiter**, der beauftragt, entscheidet und freigibt. Die Umsetzung übernimmt ein virtuelles Team:

| Wer | Rolle |
|---|---|
| Sie | Kunde und Projektleiter. Verantwortlich ist immer der Mensch, nicht der Agent. |
| Koordinator | Der Agent, mit dem Sie sprechen. Er führt das Gespräch, liest den dokumentierten Stand und beauftragt die Fachexperten. |
| Fachexperten | Subagenten mit fester Rolle, zum Beispiel Requirements Engineer, Solution Architect, UI-Designer, Entwickler, Tester, unabhängiger Prüfer. Jeder hat das zu seiner Aufgabe passende Modell und die passenden Prompts, Skills und Werkzeuge. |

Der Ansatz ist **dokumentationsbasiert** und nicht an einen Chatverlauf gebunden. Was in den Gesprächen entsteht, wird als Artefakt im Git-Repo dokumentiert: Spezifikationen, Mockups, Konfiguration, Entscheidungen, offene Fragen. Jeder neue Fachexperte startet mit leerem Kontext und setzt auf diesem Stand auf. Dasselbe gilt für eine neue Sitzung am nächsten Tag und für menschliche Mitarbeiter, die später zum Projekt stoßen.

Die Einzelheiten stehen im [Konzept](spec/concept.md); wie es technisch abgebildet wird, legt die [KI-Umsetzung](spec/implementation.md) fest.

## Phasenmodell

[![Phasen-Schaubild: Phasen 0 bis 7 mit Reifeentscheidung, Schleife und Querschnittsthemen](docs/de/phase-diagram.svg)](https://jonazarov.github.io/apptrellis/de/phase-diagram.html)

**[▶ Interaktives Schaubild öffnen](https://jonazarov.github.io/apptrellis/de/phase-diagram.html)**: Ein Klick auf eine Phase zeigt Ablauf, Regeln und Ergebnisse. (Quelle: [`docs/de/phase-diagram.html`](docs/de/phase-diagram.html))

| Phase | Name | Ergebnis | Befehl |
|---|---|---|---|
| 0 | Einordnung und Setup | Einordnung, Projektkonfiguration, eingerichtetes Repo | `/apptrellis:setup` |
| 1 | Fachliche Idee | Fachliche Spezifikation: WAS die Anwendung leisten soll | `/apptrellis:idea` |
| 2 | Technischer Entwurf | Technologie-Empfehlung, technische Spezifikation, Mockups aller Oberflächen: WIE es umgesetzt wird | `/apptrellis:design` |
| 3 | Prototyp | Vorführbarer Stand mit Musterdaten (je nach Projektklasse übersprungen) | `/apptrellis:prototype` |
| 4 | Umsetzung | Code und Tests nach freigegebenem Entwurf | `/apptrellis:build` |
| – | Reifeentscheidung | Weiter zur Abnahme, weitere Schleife oder Abbruch | `/apptrellis:decide` |
| 5 | Abnahme und Release | Abgenommener, produktiv gestellter Stand | `/apptrellis:accept` |
| 6 | Betrieb und Wartung | Laufend gepflegte Anwendung: Bugs, Änderungen, neue Anforderungen | `/apptrellis:change` |
| 7 | Stilllegung (optional) | Abgelöste Anwendung, archivierte Daten | `/apptrellis:change` |

Die Phasen 1 bis 4 bilden eine Schleife und können bis zur Reifeentscheidung mehrfach durchlaufen werden. Wie viel Prozess ein Projekt bekommt, richtet sich nach seiner **Projektklasse**: H (Hobby), T (Tool) oder E (Enterprise). Ein Hobby-Projekt überspringt zum Beispiel den Prototyp und kommt mit einer knappen Spezifikation aus; ein Enterprise-Projekt erhält vor jeder Freigabe eine unabhängige Prüfung.

## Installation und erste Schritte

Gegliedert nach Plattform. Umgesetzt ist derzeit Claude Code; ein Adapter für Codex ist geplant ([`spec/platforms.md`](spec/platforms.md)).

### Claude Code

**Voraussetzungen**

| Programm | Wozu |
|---|---|
| [Claude Code](https://code.claude.com/docs) | Terminal, Desktop-App oder IDE-Erweiterung, in einer lokalen Sitzung |
| Git | Jedes Projekt ist ein Git-Repo. Unter Windows: Git for Windows mit Git Bash, weil die Hooks in Bash starten |
| Python ab 3.10 mit PyYAML | Hooks und Werkzeuge des Plugins. Ohne Python blockieren die Hooks geschützte Schreib- und Shell-Aktionen |
| GitHub CLI (optional) | Nur für Befehle, die einen Pull Request anlegen |

`/apptrellis:setup` prüft diese Programme und nennt bei Bedarf den Installationsweg.

**1. Projekt-Repo anlegen**

Legen Sie für Ihre Anwendung einen leeren Ordner mit Git-Repo an und öffnen Sie ihn in Claude Code:

```
git init meine-anwendung
```

**2. Plugin installieren**

In Claude Code, im Projektordner:

```
/plugin marketplace add jonazarov/apptrellis
```

```
/plugin install apptrellis@apptrellis
```

Alternativ im Terminal:

```
claude plugin marketplace add jonazarov/apptrellis
```

```
claude plugin install apptrellis@apptrellis --scope project
```

Danach `/reload-plugins` ausführen oder eine neue Sitzung starten. In der Desktop-App und in VS Code lässt sich das Plugin auch über die Plugin-Verwaltung (`/plugins`) installieren.

Die Installation gilt je Klon. Wer das Repo später klont, installiert das Plugin einmal selbst; der Marketplace-Eintrag steht dann bereits in `.claude/settings.json`.

**3. Projekt einordnen: `/apptrellis:setup`**

Der Koordinator fragt im Dialog nach Zweck, Zielgruppe, Kostenrahmen, Projektklasse, Schutzbedarf der Daten und einem möglichen Vorgänger. Daraus entstehen:

* `apptrellis.yaml`: die Projektkonfiguration. Sie legt je Prozesselement fest, wie ausführlich gearbeitet wird, und lässt sich je Element abweichend festlegen.
* die Dokumentationsstruktur unter `docs/` sowie `CLAUDE.md` und `.claude/settings.json`.

**4. Phase für Phase arbeiten**

Rufen Sie je Phase den Befehl aus der [Tabelle oben](#phasenmodell) auf, als Erstes `/apptrellis:idea`. Jeder Phasen-Befehl beginnt mit einer kurzen Eröffnung (wo stehen wir, was ist das Ziel?), fragt nach Ihrem Sitzungsziel und schlägt am Ende passende Folge-Befehle vor. Ergebnisse erhalten Sie als Dokumente im Repo.

In jeder Phase verfügbar:

| Befehl | Wirkung |
|---|---|
| `/apptrellis:approve` | Prüfbericht und Freigabevorlage zu einem Phasenschritt ansehen, Einwände äußern oder freigeben. Fachexperten setzen nur auf freigegebenen Ständen auf. |
| `/apptrellis:status` | Stand abrufen: Phase, Projektkonfiguration, offene Fragen, Freigabestand je Phasenschritt. Damit setzt auch eine neue Sitzung oder eine andere Person auf. |
| `/apptrellis:configure` | Projektkonfiguration anzeigen und ändern. |
| `/apptrellis:anonymize` | Screenshots und Daten aus `raw/` anonymisieren, bevor sie ins Repo gelangen. |
| `/apptrellis:sync` | Projekt mit einer neueren Fassung von AppTrellis oder eines Regelwerks abgleichen; holt nach, was eine neue Fassung von bestehenden Projekten verlangt. |

Alle Befehle mit ihrer Wirkung: [KI-Umsetzung, Abschnitt 3.3](spec/implementation.md#33-befehle-skills).

**Freigaben**

Freigegeben wird je Phasenschritt, nicht je Datei: zum Beispiel die fachliche Spezifikation, die Grundlagen des Entwurfs, die Baustein-Mockups, die Module, die Oberflächen-Mockups und zuletzt der Entwurf als Ganzes. Der Stand steht in `docs/00-project/approvals.yaml`.

* Rückfragen und Prüfbefunde werden zuerst geklärt und eingearbeitet; danach geben Sie den Schritt einmal frei.
* Ändert sich nach der Freigabe eine Datei des Schritts, gilt er als geändert. Die nächste Freigabevorlage zeigt dann nur, was sich geändert hat.
* Code entsteht erst, wenn fachliche Spezifikation und Entwurf freigegeben und seitdem unverändert sind.
* Die Mockups aller Oberflächen erhalten Sie zuerst als Übersicht (`docs/02-technical/mockups/index.html`). Danach entscheiden Sie, ob Sie selbst prüfen oder ein Fachexperte.

**Gut zu wissen**

* Sie können eine Sitzung jederzeit beenden. Der Stand steht in den Dateien, nicht im Chat.
* Echte Personendaten gehören nur in den Ordner `raw/`, der von Git ausgeschlossen ist.
* Merge und Release-Tag erfolgen nur nach Ihrer ausdrücklichen Bestätigung.
* Nach dem ersten Release entsteht jede Änderung auf einem eigenen Zweig `change/<CHG-ID>`, den `/apptrellis:change` anlegt; `main` zeigt den veröffentlichten Stand.
* Die Datenübernahme mit echten Daten führen Sie selbst aus, außerhalb der Agenten. `/apptrellis:migrate` nennt dafür die Umgebung, die Ihre Organisation für echte Daten freigegeben hat, oder fragt danach.
* Plugins werden in lokalen Sitzungen unterstützt, nicht in WSL-Sitzungen; in SSH-Sitzungen laufen die Hooks des Plugins unter Umständen nicht.
* Aktualisieren: `claude plugin marketplace update apptrellis`, dann `claude plugin update apptrellis@apptrellis`. Was bestehende Projekte nach einer neuen Version nachholen müssen, steht in [`plugin/CHANGELOG.md`](plugin/CHANGELOG.md); `/apptrellis:sync` wertet es aus.

## Aufbau dieses Repos

| Ordner | Inhalt |
|---|---|
| [`spec/`](spec/) | Spezifikation des Plugins: [Konzept](spec/concept.md), [KI-Umsetzung](spec/implementation.md), [Plattformen](spec/platforms.md), [Weiterentwicklung](spec/evolution.md), [Entscheidungen](spec/decisions.md) |
| [`plugin/`](plugin/) | Das Plugin: Befehle, Fachexperten, Regeln, Vorlagen, Hooks, Werkzeuge, Technologie-Skills |
| [`tests/`](tests/) | Unit-Tests der Hooks, Werkzeuge und Skripte; Prüffälle aus Fehlern liegen in `plugin/evals/` |
| [`docs/`](docs/) | Dokumentation deutsch und englisch: Phasen-Schaubild ([deutsch](docs/de/phase-diagram.html), [englisch](docs/en/phase-diagram.html)) |

AppTrellis wird selbst nach „Documentation first“ entwickelt: Änderungen entstehen zuerst in `spec/`, dann in `plugin/` und `docs/`. Die Spezifikation ist deutsch. Das Änderungsprotokoll steht in [`plugin/CHANGELOG.md`](plugin/CHANGELOG.md).

Lizenz: [MIT](LICENSE)
