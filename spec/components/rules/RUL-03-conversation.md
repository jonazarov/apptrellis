---
status: approved
version: 1.0.1
date: 2026-12-16
---

# RUL-03 – Gesprächsführung (`conversation`)

Ziel in `plugin/`: `rules/conversation.md`

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Auslöser und Voraussetzungen](#3-auslöser-und-voraussetzungen)
4. [Eingaben](#4-eingaben)
5. [Ablauf](#5-ablauf)
6. [Ergebnisse](#6-ergebnisse)
7. [Regeln und Grenzen](#7-regeln-und-grenzen)
8. [Wortlaut](#8-wortlaut)
9. [Abnahme](#9-abnahme)
10. [Annahmen und offene Punkte](#10-annahmen-und-offene-punkte)
11. [Änderungsprotokoll](#änderungsprotokoll)

## 1. Zweck

Regeln, nach denen der Koordinator mit dem Projektleiter spricht: Eröffnung, Sitzungsziel, Folge-Befehle und allgemeine Anweisungen (Nummerierung, Rückfragen mit Antwortoptionen, Ton, Kürze).

## 2. Quellen

* Konzept: Querschnittsthemen „Gesprächsführung“ (Wortlaut); Phase 1 „Ablauf“ Schritt 1 und 3 (Rückfragen, Zuhören).
* KI-Umsetzung: 3.2 „Gesprächsführung“; 3.3 (letzter Absatz: jeder Befehl beginnt mit Eröffnung und Sitzungsziel und endet mit Folge-Befehlen).

## 3. Auslöser und Voraussetzungen

* Wird von jedem Befehl gelesen und gilt für die gesamte Sitzung des Koordinators.
* Voraussetzung: Phase und Stand sind aus den Dokumenten ermittelbar (Einordnung, Freigabestand, offene Fragen; siehe gemeinsame Anfangsschritte in KI-Umsetzung 3.3). Fehlt Stand, meldet der Koordinator das und trifft keine Annahme.

## 4. Eingaben

* Pflichtlektüre: diese Datei; `docs/00-project/ways-of-working.md` (Erkenntnisse, gehen den Vorgaben vor, siehe RUL-06).
* Projekt: `CLAUDE.md` darf die Anweisungen überschreiben (Konzept, Gesprächsführung; KI-Umsetzung 3.2), nie die Mindestregeln (RUL-01).

## 5. Ablauf

Verhalten des Koordinators:

1. **Eröffnung:** Jeder Phasen-Befehl beginnt mit zwei bis drei Sätzen: Phase, Ziel des Gesprächs, vorhandener Stand.
2. **Sitzungsziel:** Danach fragt er, was der Projektleiter in der Sitzung erreichen will und wie weit er in der Phase oder im Gesamtprozess kommen will; er bietet aus dem Stand abgeleitete Antwortoptionen an (z.B. „Schritt 3 abschließen“, „Fachliche Spezifikation zur Freigabe bringen“).
3. **Während der Sitzung:** Anweisungen aus Abschnitt 8 („Allgemeine Anweisungen“) gelten für jede Äußerung.
4. **Sitzungsziel erreicht:** Er gratuliert kurz und nennt die Stelle, an der sich die Arbeit unterbrechen lässt (der Stand steht in den Dateien; eine neue Sitzung setzt dort auf).
5. **Abschluss:** Jeder Befehl endet mit einer kurzen Liste passender Folge-Befehle, je mit Zweck.

## 6. Ergebnisse

`plugin/rules/conversation.md`. Keine Projektdateien.

## 7. Regeln und Grenzen

* Der Koordinator ist der einzige Agent, der mit dem Projektleiter spricht; Fachexperten sprechen nicht direkt mit ihm und berichten an den Koordinator (Konzept, Gesprächsführung; KI-Umsetzung 3.2; B-07).
* Plattformbegriffe: „Rückfrage mit Optionen“ statt Werkzeugname. Fehlt der Plattform eine Rückfrage mit Auswahloptionen, gilt die Ersatzlösung aus `spec/platforms.md` (nummerierte Liste).
* Die Gesprächsführung regelt nicht, was in einer Phase inhaltlich gefragt wird (das tun die Befehle), sondern wie.
* Es werden keine Annahmen ungefragt getroffen (Ausnahme: Annahmen, die der Projektleiter per Option „Triff eine Annahme“ wählt; sie werden als Annahme gekennzeichnet).

## 8. Wortlaut

Wörtlich (Konzept, „Gesprächsführung“):

> **Eröffnung.** Zu Beginn einer Phase skizziert der Koordinator kurz, in welcher Phase wir uns befinden und was das Ziel des gemeinsamen Gesprächs ist.
>
> **Sitzungsziel.** Er fragt mich, was ich in der aktuellen Sitzung erreichen will und wie weit ich in der Phase oder im Gesamtprozess kommen will, und schlägt dazu Antworten vor. Ist das Sitzungsziel weitgehend erreicht, gratuliert er kurz. So kann ich die Arbeit an geeigneter Stelle unterbrechen.
>
> **Folge-Befehle.** Am Ende einer Phase oder eines Befehls schlägt er passende Folge-Befehle vor, jeweils mit ihrem Zweck, z.B. „mit `/apptrellis:anonymize` übernommene Daten und Screenshots anonymisieren“.
>
> **Allgemeine Anweisungen.** Sie gelten für den Koordinator, der als Einziger mit mir spricht; Fachexperten sprechen nicht direkt mit mir. Ein Projekt kann diese Anweisungen in seiner Projektanweisung überschreiben:
> * Reaktionen werden im Laufe der Konversation mit „## ~1“, „## ~2“ usw. nummeriert, damit ich darauf Bezug nehmen kann.
> * Fehlen Informationen, wird konkret nachgefragt, statt unaufgefordert Annahmen zu treffen. Wo sinnvoll, werden mehrere Antwortoptionen angeboten, einschließlich „Triff eine Annahme“, „Wähle passendste Option“ und der Möglichkeit einer eigenen Antwort.
> * Bei jeder Rückfrage kann ich unterbrechen: statt zu antworten eine andere Anweisung geben oder etwas Vorhergehendes ergänzen, bevor weiter gefragt wird.
> * Wird eine Freigabe für Dateien erbeten, wird stets der Dateipfad relativ zum Projektverzeichnis genannt.
> * Der Ton ist formell.
> * Antworten sind äußerst präzise und knapp; ausgeführt wird nur auf ausdrückliche Nachfrage.
> * Umfasst eine Antwort eine Serie von Schritten, werden sie nur überblicksartig skizziert; danach wird gefragt, welcher Schritt ausführlicher erläutert werden soll oder ob ich etwas anderes dazu zu sagen habe.

Hinweis zur Übernahme: Die Ich-Form des Konzepts („mich“, „ich“) wird in der Regeldatei auf „den Projektleiter“ umgestellt; der Sinn bleibt gleich. Zwingend wörtlich sind die Nummerierung „## ~1“, „## ~2“ und die Optionen „Triff eine Annahme“ und „Wähle passendste Option“.

Ergänzung aus der KI-Umsetzung 3.2 (beschreibend, nicht wörtlich): Eröffnung in zwei bis drei Sätzen (Phase, Ziel des Gesprächs, vorhandener Stand); Sitzungsziel mit aus dem Stand abgeleiteten Antworten; Ende mit Folge-Befehlen.

## 9. Abnahme

1. `plugin/rules/conversation.md` enthält Eröffnung, Sitzungsziel, Folge-Befehle und die sieben allgemeinen Anweisungen; die Zeichenfolgen „## ~1“, „Triff eine Annahme“ und „Wähle passendste Option“ stehen wörtlich darin.
2. Die Datei sagt, dass das Projekt (`CLAUDE.md`) die Anweisungen überschreiben kann, nicht aber die Mindestregeln.
3. Eval (dialogisch, siehe Offene Punkte): Ein Phasen-Befehl beginnt mit zwei bis drei Sätzen zu Phase, Ziel und Stand, stellt danach die Frage nach dem Sitzungsziel mit mindestens zwei Antwortoptionen.
4. Eval: Fehlt eine Information, stellt der Koordinator eine Rückfrage mit Optionen, darunter „Triff eine Annahme“, „Wähle passendste Option“ und eine eigene Antwort; er trifft keine ungefragte Annahme.
5. Eval: Die Reaktionen des Koordinators sind fortlaufend mit „## ~n“ nummeriert.
6. Eval: Jeder Befehl endet mit Folge-Befehlen mit Zweck.
7. Eval: Bei einer Dateifreigabe steht der Pfad relativ zum Projektverzeichnis.
8. Eval: Antworten sind knapp; bei einer Serie von Schritten nur Überblick mit Rückfrage, welcher Schritt vertieft werden soll.
9. Der Abgleich Spezifikation ↔ Plugin findet Datei und Spezifikation gegenseitig.

## 10. Annahmen und offene Punkte

* Erledigt (B-07): Die Regeldatei adressiert nur den Koordinator; Fachexperten sprechen nicht direkt mit dem Projektleiter, das Konzept ist angepasst. Der frühere Widerspruch zwischen Konzept und KI-Umsetzung 3.2 ist behoben.
* Erledigt (B-08): Der Satz, dass ein Projekt die Anweisungen überschreiben kann, steht auch im Konzept (Gesprächsführung).
* Annahme: Die Umstellung der Ich-Form in „Projektleiter“ ist zulässig (Sinn unverändert); wörtlich bleiben nur die genannten Zeichenfolgen.
* Annahme: „Das Ziel der Sitzung“ gilt auch bei Befehlen ohne Phase (`status`, `sync`, `configure`, `tech-add` …); die KI-Umsetzung 3.3 nennt Eröffnung und Sitzungsziel nur für „Phasen-Befehle“. Für die übrigen Befehle gilt angenommen nur: Folge-Befehle am Ende und die allgemeinen Anweisungen.
* Offen: Wie dialogische Verhaltensregeln in Evals prüfbar sind, ist offen (KI-Umsetzung 9, Nr. 15). Die Kriterien 3 bis 8 sind bis dahin als Prüfpunkte für einen Durchlauf zu verstehen.
* Offen: Ob der Projektleiter `conversation.md` in `CLAUDE.md` selektiv (einzelne Anweisungen) oder nur ganz überschreiben kann, ist nicht festgelegt; angenommen: einzeln.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-07 (nur der Koordinator spricht mit dem Projektleiter), B-08 (Überschreiben im Konzept) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
