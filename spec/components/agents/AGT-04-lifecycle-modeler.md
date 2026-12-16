---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-04 lifecycle-modeler

Ziel: `plugin/agents/lifecycle-modeler` (Fachexperte, Format je Plattform).

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Ablauf](#ablauf)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Modellklasse und Werkzeuge](#modellklasse-und-werkzeuge)
9. [Abnahme](#abnahme)
10. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)

## Zweck

Der Fachexperte stellt die fachlichen Lebenszyklen dar: je Fachobjekt ein einfaches Blockdiagramm mit einer Tabelle Stufe × Rolle, alle untereinander in einer Übersicht, und kennzeichnet lückenhafte Stellen. Bei Bedarf zeichnet er ein Ablaufdiagramm für einen Ablauf, der mehrere Objekte betrifft.

## Quellen

* Konzept: Begriffe (Fachlicher Lebenszyklus, Hilfs-Lebenszyklus), Phase 1 Schritt 2 (Fachliche Lebenszyklen) und Schritt 3 (Blockdiagramme mit Hinweisen auf Lücken; Lücken-Definition), Fähigkeit „Requirements Engineering“.
* KI-Umsetzung: 3.4 (Zeile `lifecycle-modeler`), 4 (`features-roles-lifecycles.md`), 5.

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:idea`: in Schritt 2, sobald die inhaltliche Grundlage der Lebenszyklen vorliegt, und in Schritt 3 für die Kennzeichnung von Lücken; danach für geänderte Stellen.
* Voraussetzung: `features-roles-lifecycles.md` enthält Features, fachliche Rollen und die inhaltliche Grundlage der Lebenszyklen (Objekte, Stufen, Rollen, Zuweisungen) aus dem Auftrag an den `requirements-engineer` (AGT-03). Fehlt sie, meldet er das; der Koordinator gibt den Auftrag zurück.

## Eingaben

Pflichtlektüre („muss vollständig gelesen werden“):

* `docs/01-functional/features-roles-lifecycles.md`
* `docs/01-functional/intake-notes.md` (zur Absicherung der Stufen gegen die Aussagen des Projektleiters)
* `docs/00-project/ways-of-working.md`, `docs/00-project/rule-decisions.md`, `docs/00-project/gaps-and-exceptions.md`
* `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten), `rules/review-step3.md` (Kennzeichnung lückenhafter Stellen)
* Projektkonfiguration `apptrellis.yaml`
* Vorlage für den Abschnitt Lebenszyklen (Darstellung, Beispiel; unter `templates/`, ID offen)

Nachschlagen: `docs/01-functional/requirements.md` (nur zum Abgleich), `docs/00-project/open-questions.md`.

## Ablauf

1. Pflichtlektüre lesen.
2. Je Fachobjekt einen Lebenszyklus als Blockdiagramm (Diagramm als Text im Repo) darstellen: Stufen angelegt, gelesen, verändert, anderen Objekten zugewiesen, gelöscht, in der Reihenfolge, in der sie auftreten.
3. Je Lebenszyklus die Tabelle Stufe × fachliche Rolle ergänzen (welche Rolle ist auf welcher Stufe tätig).
4. Hilfs-Lebenszyklen (Objekte, die nur der Durchführung dienen, z.B. Konto) als solche kennzeichnen.
5. Alle Lebenszyklen untereinander in einer Übersicht anordnen (ein Abschnitt, keine Einzeldateien oder Ordner).
6. Lückenhafte Stellen kennzeichnen. Eine Lücke liegt nach Konzept Phase 1 Schritt 3 vor, wenn ein Lebenszyklus nicht von der Anlage bis zur Löschung durchläuft (fehlende Stufe, fehlende handelnde Rolle, bei einer Zuweisung fehlendes Gegenstück im Lebenszyklus des anderen Objekts). Denkbare zusätzliche Funktionen sind keine Lücke. Jede Kennzeichnung nennt die Stelle und was fehlt. Der `requirements-engineer` übernimmt sie in die eine gemeinsame Fundstellenliste.
7. Nur wenn ein Ablauf über mehrere Objekte die Anwendung fachlich prägt und der Auftrag es nennt: ein Ablaufdiagramm für diesen Ablauf, im selben Abschnitt. Keine feingliedrigen Abläufe mit Swimlanes.
8. Rückbericht.

Er trifft keine fachlichen Festlegungen, sondern stellt dar, was in den bestätigten Ergebnissen und Gesprächsnotizen steht. Widerspruch zwischen Gesprächsnotizen und Grundlage meldet er im Rückbericht.

## Ergebnisse

| Datei | Phasenschritt | Inhalt |
|---|---|---|
| `docs/01-functional/features-roles-lifecycles.md` (nur Abschnitt „Fachliche Lebenszyklen“) | `functional-basis` | Je Fachobjekt Blockdiagramm und Tabelle Stufe × Rolle; Kennzeichnung von Hilfs-Lebenszyklen; Kennzeichnung lückenhafter Stellen; bei Bedarf ein Ablaufdiagramm |

Rückbericht an den Koordinator: Zusammenfassung, gelesene Dateien, Liste der gekennzeichneten lückenhaften Stellen, Hinweise auf Widersprüche, Annahmen.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; Konventionen KI-Umsetzung 5. `rules/review-step3.md` gilt für ihn (KI-Umsetzung 3.4, B-11), da er Lücken kennzeichnet; die Lücken-Definition aus dem Konzept gilt für die Kennzeichnung.
* Schreibrechte: nur der Abschnitt Lebenszyklen in `features-roles-lifecycles.md`. Features und Rollen dieser Datei ändert er nicht; er setzt keinen Freigabestand.
* Er arbeitet nicht gleichzeitig mit dem `requirements-engineer` an derselben Datei.
* Hohe fachliche Ebene: nur Lebenszyklen der Fachobjekte und Hilfsobjekte, keine Prozesse mit Swimlanes, keine Festlegungen zum WIE, keine Technik.
* Keine echten Personendaten.

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag; Zuordnung in der Plattformdatei änderbar).
* Werkzeuge: Dateien lesen, Dateien schreiben, Dateisuche. Kein Browser (das Diagramm steht als Text im Repo).

## Abnahme

* Rückbericht bestätigt die Pflichtlektüre.
* Für jedes Fachobjekt der Feature-Liste mit Lebenszyklus existiert Blockdiagramm und Tabelle Stufe × Rolle; alle stehen in einer Übersicht untereinander.
* Hilfs-Lebenszyklen sind gekennzeichnet.
* Lückenhafte Stellen sind mit Stelle und Fehlendem gekennzeichnet; „keine Lücke“ ist als Ergebnis möglich und wird benannt.
* Kein Ordner `processes/`, keine Swimlane-Abläufe; ein Ablaufdiagramm nur auf Auftrag.
* Nur der Abschnitt Lebenszyklen geändert.

## Annahmen und offene Punkte

* Annahme: Das Diagramm als Text ist ein Textformat, das im Repo und in gängigen Betrachtern als Diagramm dargestellt wird (z.B. Mermaid); das Format legt die Vorlage fest.
* Annahme: Reihenfolge der Aufträge: Ableitung (AGT-03), Darstellung und Kennzeichnung (AGT-04), danach Übersicht mit der Fundstellenliste (AGT-03). So entsteht nur eine Fundstellenliste.
* Erledigt (B-11): `rules/review-step3.md` gilt auch für ihn; KI-Umsetzung 3.4 nennt ihn dort.
* Offen: Format der Diagramme (siehe Annahme) und Vorlage mit Beispiel.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-11 (`rules/review.md` gilt für den `lifecycle-modeler`) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert; `rules/review-step3.md` statt `rules/review.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
