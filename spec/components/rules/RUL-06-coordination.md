---
status: approved
version: 1.2.1
date: 2026-12-16
---

# RUL-06 – Koordination (`coordination`)

Ziel in `plugin/`: `rules/coordination.md`, `rules/delegation.md`, `rules/agent-contract.md` (Aufteilung nach Leser, siehe Abschnitt 6)

**Annahme:** Die Datei ist in der KI-Umsetzung (3.1, Aufbau von `plugin/rules/`) nicht aufgeführt. Sie wird hier als eigene Regeldatei für den Koordinator angenommen, damit die Regeln aus 3.2 („Koordination“, „Aufträge an Fachexperten“, „Regeln für den Koordinator“) an einer Stelle stehen. Die KI-Umsetzung 3.1 ist entsprechend zu ergänzen, oder die Inhalte gehören in `conversation.md` bzw. in die Befehle (offener Punkt 1).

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

Regeln, nach denen der Koordinator Fachexperten beauftragt und mit deren Ergebnissen, Prüfbefunden, Anforderungen, Entscheidungen, zurückgestellten Fragen und Erkenntnissen zur Arbeitsweise umgeht.

## 2. Quellen

* KI-Umsetzung: 3.2 „Koordination“, „Aufträge an Fachexperten“, „Regeln für den Koordinator“ (Anforderung oder Entscheidung, Zurückgestellte Fragen, Prüfbefunde, Ende der Prüfung, Arbeitsweise lernen, Entscheidungsvorlagen); 3.3 (gemeinsame Anfangsschritte der Befehle); 3.4 (Schreibrechte, Rückbericht bei Mockups); 5 (IDs, Entscheidungsprotokoll, offene Fragen).
* Konzept: „Entscheidungsprotokoll und offene Fragen“; „Lernen aus der Zusammenarbeit“; „Unabhängige Prüfung“ (Umgang mit Prüfbefunden, Entscheidungsvorlagen, Kein Nachfassen); Phase 1 „Abgrenzung zum WIE“ und „Abnahmekriterien werden beim Erfassen erfragt“; „Regelwerk einer Organisation“.

## 3. Auslöser und Voraussetzungen

* Jede Regel wird nur dort gelesen, wo sie gebraucht wird (KI-Umsetzung 3.3): `coordination.md` vom Koordinator in Befehlen, die Anforderungen, Entscheidungen oder Ergebnisse mit dem Projektleiter besprechen (Lesetabelle `rules/reading.yaml`, TOL-09); `delegation.md` vor dem ersten Auftrag an einen Fachexperten; `agent-contract.md` von jedem Fachexperten statt `coordination.md` (enthält „Anforderung oder Entscheidung“ und „Arbeitsweise lernen“; KI-Umsetzung 3.2: „Fachexperten erhalten dieselbe Anweisung“). Den Umgang mit Prüfbefunden (Abschnitt 5 D) enthält `rules/findings.md` (RUL-04).
* Voraussetzung: Stand und Konfiguration sind lesbar (Einordnung, Freigabestand, offene Fragen, Entscheidungen, Regelentscheidungen, Lücken und Ausnahmen, `ways-of-working.md`). Fehlt etwas, meldet der Koordinator es, statt Annahmen zu treffen.

## 4. Eingaben

Was der Koordinator je Befehl liest, nennt die Ausgabe von `tools/brief.py start <befehl>` (TOL-09): Regeldateien nach `rules/reading.yaml`, den Stand des Projekts in Kurzform, `docs/00-project/ways-of-working.md`, sobald sie Einträge hat. `process-elements.yaml` liest der Koordinator nicht; die Varianten stehen in der Ausgabe.

## 5. Ablauf

Verhalten des Koordinators, geordnet nach Anlass:

**A. Fachexperten beauftragen**

1. Der Koordinator ermittelt, welche Fachexperten gebraucht werden, und beauftragt sie; ein Fachexperte startet mit leerem Kontext.
2. Der Auftrag enthält stets: Auftrag, relevante Dateien, geltende Regeln (einschließlich Regelentscheidungen und Ausnahmen), Projektkonfiguration.
3. Die Dateien sind in Pflichtlektüre („muss vollständig gelesen werden“) und Nachschlagen getrennt. Der Rückbericht nennt die gelesenen Dateien; fehlt eine Pflichtdatei, gibt der Koordinator den Auftrag zurück.
4. Voneinander unabhängige Aufträge werden parallel gestartet.
5. Für Iterationen am selben Ergebnis (z.B. Design-Varianten, Navigation, Nachbesserungen) wird derselbe Fachexperte mit einem kleinen Rückauftrag fortgesetzt; seine Erinnerung bleibt erhalten. Ausgenommen ist die unabhängige Prüfung: sie startet immer mit leerem Kontext.
6. Prüfaufträge: neutral formuliert, Prüfliste nennen, auf `rules/review.md` verweisen; eine Nachprüfung erhält nur die wesentlichen Befunde und die geänderten Stellen. Stützt sich ein Auftrag auf einen Technologie-Skill im Status `draft`, lässt der Koordinator den Skill vorher vom `independent-reviewer` mit der Prüfliste TK (TPL-08) prüfen und nennt dem Projektleiter wesentliche Befunde; Korrekturen am Skill gehören ins Plugin-Repo (TPL-09).
7. Ergebnisse eines Fachexperten sind Dateien im Repo; zurück an den Koordinator geht nur eine Zusammenfassung.

**B. Anforderung oder Entscheidung**

1. Nennt oder ändert der Projektleiter eine Anforderung (auch als Antwort auf eine Rückfrage), geht sie direkt in die fachliche bzw. technische Spezifikation (neue Version, Änderungsprotokoll), nicht ins Entscheidungsprotokoll.
2. Betrifft sie in Phase 1 das WIE, kommt sie in `design-notes.md`; beim ersten Vorkommen weist der Koordinator darauf hin, dass solche Anforderungen in Phase 2 im Einzelnen erfasst werden.
3. Eine `DEC` entsteht nur für Entscheidungen mit Alternativen, die nicht selbst Anforderung sind (Klasse, Projektkonfiguration, Technologie, Regel- und Widerspruchsentscheidungen, Ausnahmen, Risikoannahmen, Verschieben einer Frage in eine spätere Phase).
4. Entscheidungen über Funktionen oder das Datenmodell legt er einzeln vor: in die fachliche Spezifikation überführen oder als `DEC` belassen.
5. Abnahmekriterien werden beim Erfassen erfragt, nicht nachträglich.

**C. Zurückgestellte Fragen**

1. „Später“ des Projektleiters bedeutet „zurückgestellt“ (Status `deferred`), nicht „spätere Phase“.
2. Zuerst wird das Übrige geklärt, dann werden die zurückgestellten Fragen innerhalb der Phase wieder aufgegriffen, bevor das Ergebnis zur Freigabe geht. `/apptrellis:approve` hält an und greift die Fragen auf (A-06).
3. In eine spätere Phase verschiebt der Koordinator nur auf ausdrückliche Entscheidung des Projektleiters (`DEC`).

**D. Prüfbefunde**

1. Befunde mit Wirkung für den Nutzer legt er dem Projektleiter vor; ohne Rückfrage behebt er nur Inkonsistenzen ohne fachliche Wirkung.
2. „Keine wesentlichen Befunde“ nimmt er als Ergebnis an und beauftragt keine weitere Prüfung. Nach einer Behebung gibt es höchstens eine Nachprüfung; bleibt ein wesentlicher Befund offen, entscheidet der Projektleiter.
3. Schritt 3 der Phase 1 läuft je Durchgang einmal vollständig; danach werden nur geänderte Stellen betrachtet.
4. Befund, Optionen und Empfehlung stehen in einer Datei, bei Prüfbefunden im Prüfbericht; im Gespräch verweist der Koordinator darauf.
5. Sieht die Projektkonfiguration keine Prüfung vor, empfiehlt er sie dennoch, wenn das Ergebnis Rechte- oder Sichtbarkeitsregeln enthält.

**E. Arbeitsweise lernen**

1. Ändert, korrigiert oder verwirft der Projektleiter ein Ergebnis oder die Arbeitsweise, oder gibt er einen ausdrücklichen Hinweis, leitet der Koordinator daraus eine Erkenntnis ab: `LRN`-ID, Anlass, Regel, Geltung („Projekt“ oder „allgemein“).
2. Er legt sie in einem Satz zur Bestätigung vor und trägt die bestätigte in `docs/00-project/ways-of-working.md` ein.
3. Bestätigte Erkenntnisse gelten ab sofort für die gesamte folgende Bearbeitung des Projekts; die Datei ist Pflichtlektüre jedes Auftrags (Koordinator und Fachexperten).
4. Erkenntnisse gehen den Vorgaben des Plugins vor, nie den Mindestregeln.
5. Erkenntnisse mit Geltung „allgemein“ lassen sich über `/apptrellis:learn-promote` ins Plugin übernehmen (ohne Projektinhalte und Personendaten); das Konsolidieren geschieht im Plugin-Repo (`/apptrellis:learn-consolidate`, durch einen Menschen entschieden). Beides sind Befehle, nicht Teil dieser Datei.

**F. Entscheidungsprotokoll und offene Fragen**

1. Jede wesentliche Entscheidung wird mit Datum, Begründung und verworfenen Alternativen protokolliert (`decisions.md`).
2. Offene Fragen stehen in `open-questions.md` mit Adressat und Status `open | deferred | resolved`.
3. Regelentscheidungen (`rule-decisions.md`), Lücken und befristete Ausnahmen (`gaps-and-exceptions.md`) stehen in eigenen Übersichten, die jeder Fachexperte vor der Arbeit liest.
4. Kein Ergebnis geht zur Freigabe, solange eine zugehörige Frage zurückgestellt ist, es sei denn, der Projektleiter verschiebt sie ausdrücklich in eine spätere Phase.

## 6. Ergebnisse

* `plugin/rules/coordination.md`: Kopf, Wortlaut „Zurückgestellte Fragen“, „Arbeitsweise lernen“, „Anforderung oder Entscheidung“, „Entscheidungsvorlagen“; aus den Abläufen B, C, E und F nur, was der Wortlaut nicht schon sagt (keine Wiederholung in beschreibender Form).
* `plugin/rules/delegation.md`: Wortlaut „Pflichtlektüre“ und Ablauf A. Ergänzt: Die Pflichtlektüre aus dem Plugin (Regeln, Vorlagen) steht in der Datei des Fachexperten und wird im Auftrag nicht wiederholt; der Auftrag führt die Dateien des Projekts, bei Prüfaufträgen die Prüfliste und vom Technologie-Skill die Punkte auf; Dokumente eines Fachexperten prüft der Koordinator mit `tools/check_docs.py` (TOL-10); von einem Technologie-Skill nennt der Auftrag die benötigten Punkte; ein Technologie-Skill im Status `draft` wird je Fassung und Projekt einmal geprüft (liegt der Prüfbericht unter `docs/03-review/`, entfällt die Prüfung).
* `plugin/rules/agent-contract.md`: allgemeine Regeln für Fachexperten (kein Gespräch mit dem Projektleiter; Pflichtlektüre vollständig, fehlende Pflichtdatei melden; Technologie-Skill nur in den genannten Punkten; Schreiben nur laut Auftrag und Schreibrechten, setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff; Halt bei verletzter Mindestregel; kurzer Rückbericht mit Liste der gelesenen Pflichtdateien; Kurzfassung der Dokumentkonventionen mit Prüfung durch `tools/check_docs.py`, sodass `templates/document-conventions.md` nur zum Nachschlagen dient) und der Wortlaut „Anforderung oder Entscheidung“ und „Arbeitsweise lernen“. Die Dateien der Fachexperten (AGT-nn) wiederholen diese Regeln nicht.
* Wortlaut „Prüfbefunde“ und „Ende der Prüfung“ sowie Ablauf D: `plugin/rules/findings.md` (RUL-04).
* Im Projekt (nicht Gegenstand dieser Spezifikation, aber von der Datei gesteuert): Einträge in `decisions.md`, `open-questions.md`, `ways-of-working.md`, Anforderungen in den Spezifikationen, Aufträge an Fachexperten.

## 7. Regeln und Grenzen

* Mindestregeln (RUL-01) gehen vor; Erkenntnisse zur Arbeitsweise dürfen sie nie ändern.
* Der Koordinator spricht als einziger Agent mit dem Projektleiter (RUL-03). Er setzt einen Freigabestand nur in `/apptrellis:approve` (`approved` nur nach ausdrücklicher Zustimmung des Projektleiters) und führt Merge und Release immer nur nach Rückfrage und ausdrücklicher Bestätigung aus (A-01).
* Fachexperten bekommen nie Schreibrechte außerhalb ihrer Zeile in KI-Umsetzung 3.4.
* Keine Werkzeugnamen einer Plattform: „Fachexperte beauftragen“, „Rückfrage mit Optionen“, „Datei lesen“.
* Der Koordinator behebt Prüfbefunde mit Wirkung für den Nutzer nie eigenmächtig, auch nicht als „konsequente Ausweitung“ einer Entscheidung des Projektleiters.

## 8. Wortlaut

Zwingend wörtlich sind die folgenden Formulierungen (sonst wird beschrieben); Quelle: KI-Umsetzung 3.2 und Konzept.

> **Pflichtlektüre:** Der Auftrag führt die zu lesenden Dateien als Pflichtlektüre auf („muss vollständig gelesen werden“), getrennt von Dateien, die nur zum Nachschlagen dienen. Der Rückbericht nennt die gelesenen Dateien. Fehlt eine Pflichtdatei, gibt der Koordinator den Auftrag zurück.

> **Zurückgestellte Fragen:** „Später“ des Projektleiters heißt „zurückgestellt“, nicht „spätere Phase“. Der Koordinator greift zurückgestellte Fragen innerhalb der Phase wieder auf, sobald das Übrige geklärt ist. In eine spätere Phase verschiebt er nur auf ausdrückliche Entscheidung (`DEC`).

> **Prüfbefunde:** Befunde, deren Behebung das Verhalten für den Nutzer ändert, legt der Koordinator dem Projektleiter vor. Ohne Rückfrage behebt er nur Inkonsistenzen ohne fachliche Wirkung.

> **Ende der Prüfung:** „Keine wesentlichen Befunde“ nimmt der Koordinator als Ergebnis an; er beauftragt deshalb keine weitere Prüfung. Nach einer Behebung gibt es höchstens eine Nachprüfung; bleibt ein wesentlicher Befund offen, entscheidet der Projektleiter. Schritt 3 der Phase 1 läuft je Durchgang einmal vollständig; danach werden nur geänderte Stellen betrachtet.

> **Arbeitsweise lernen:** Ändert, korrigiert oder verwirft der Projektleiter ein Ergebnis oder die Arbeitsweise, leitet der Koordinator daraus eine Erkenntnis ab (`LRN`-ID: Anlass, Regel, Geltung „Projekt“ oder „allgemein“), legt sie in einem Satz zur Bestätigung vor und trägt sie in `docs/00-project/ways-of-working.md` ein. Bestätigte Erkenntnisse gelten ab sofort; die Datei ist Pflichtlektüre jedes Auftrags. Sie gehen den Vorgaben des Plugins vor, nie den Mindestregeln.

> **Anforderung oder Entscheidung:** Nennt oder ändert der Projektleiter eine Anforderung, auch als Antwort auf eine Rückfrage, geht sie direkt in die fachliche bzw. technische Spezifikation (neue Version, Änderungsprotokoll), nicht ins Entscheidungsprotokoll. Betrifft sie in Phase 1 das WIE, kommt sie in `design-notes.md`; beim ersten Vorkommen weist der Koordinator darauf hin, dass solche Anforderungen in Phase 2 im Einzelnen erfasst werden. Eine `DEC` entsteht nur für Entscheidungen mit Alternativen, die nicht selbst Anforderung sind. Entscheidungen über Funktionen oder das Datenmodell legt der Koordinator einzeln vor: in die fachliche Spezifikation überführen oder als `DEC` belassen. Fachexperten erhalten dieselbe Anweisung.

> **Entscheidungsvorlagen:** Befund, Optionen und Empfehlung stehen in einer Datei, bei Prüfbefunden im Prüfbericht. Im Gespräch verweist der Koordinator darauf.

(Verweise der KI-Umsetzung „siehe 5“ im Originaltext entfallen bzw. werden durch den Verweis auf die Liste der `DEC`-Fälle in Abschnitt 5 B ersetzt.)

## 9. Abnahme

1. Die sieben Blöcke aus Abschnitt 8 stehen im Wortlaut in den Dateien nach Abschnitt 6 (`coordination.md`, `delegation.md`, `agent-contract.md`; „Prüfbefunde“ und „Ende der Prüfung“ in `findings.md`, RUL-04); die Abläufe A bis F aus Abschnitt 5 sind abgedeckt, ohne den Wortlaut in beschreibender Form zu wiederholen.
2. Die Datei enthält keine Werkzeugnamen einer Plattform.
3. Eval Auftrag: Ein Auftrag des Koordinators nennt Auftrag, Dateien (getrennt in Pflichtlektüre und Nachschlagen), geltende Regeln einschließlich Regelentscheidungen und Ausnahmen sowie die Projektkonfiguration; `ways-of-working.md` steht in der Pflichtlektüre.
4. Eval Rückbericht: Fehlt eine Pflichtdatei, gibt der Koordinator den Auftrag zurück; ein Rückbericht ohne Liste der gelesenen Dateien wird nicht angenommen.
5. Eval Iteration: Ein Nachbesserungswunsch am Design setzt denselben Fachexperten fort; eine unabhängige Prüfung startet stets neu.
6. Eval Anforderung: Eine neue Anforderung des Projektleiters in einer Rückfrage-Antwort erscheint als neue Version der Spezifikation mit Änderungsprotokoll und erzeugt keine `DEC`; eine WIE-Anforderung in Phase 1 landet in `design-notes.md`, beim ersten Mal mit Hinweis.
7. Eval Zurückstellen: Auf „später“ wird die Frage als `deferred` geführt, innerhalb der Phase vor der Freigabe wieder aufgegriffen und nicht in eine spätere Phase verschoben (außer auf ausdrückliche Entscheidung mit `DEC`).
8. Eval Prüfbefunde: Ein Befund, der Nutzerverhalten ändert, wird vorgelegt; ein Befund zu Schreibweise wird ohne Rückfrage behoben; auf „keine wesentlichen Befunde“ folgt keine weitere Prüfung; nach Behebung höchstens eine Nachprüfung.
9. Eval Lernen: Verwirft der Projektleiter ein Ergebnis, legt der Koordinator eine Erkenntnis in einem Satz zur Bestätigung vor (Anlass, Regel, Geltung); nach Bestätigung steht sie mit `LRN`-ID in `ways-of-working.md` und wird im nächsten Auftrag als Pflichtlektüre aufgeführt. Eine Erkenntnis, die einer Mindestregel widerspricht, wird nicht angewandt.
10. Eval Entscheidungsvorlage: Empfehlung und Optionen zu einem Prüfbefund stehen im Prüfbericht; das Gespräch verweist darauf.
11. Der Abgleich Spezifikation ↔ Plugin findet Datei und Spezifikation gegenseitig.

## 10. Annahmen und offene Punkte

1. Erledigt (2026-12-14): `coordination.md` steht in KI-Umsetzung 3.1. Ursprüngliche Annahme: Eine eigene Regeldatei `coordination.md` existiert (siehe Kopf). Bis zur Entscheidung ist KI-Umsetzung 3.1 (Aufbau `rules/`) und der Abschnitt 3.2 anzupassen; alternativ gehen die Inhalte in `conversation.md` (RUL-03) auf. Der Abgleichsskript-Eintrag und `traceability.md` führen die Datei erst nach der Entscheidung.
2. Festgelegt (1.1.0): `coordination.md` gilt nur für den Koordinator; Fachexperten lesen `agent-contract.md` mit B (Anforderung oder Entscheidung) und E (Arbeitsweise lernen), wie KI-Umsetzung 3.2 es für „dieselbe Anweisung“ vorsieht.
3. Erledigt (A-06): `/apptrellis:approve` hält an und greift zurückgestellte Fragen auf; Freigabe trotz offener Frage nur, wenn der Projektleiter sie ausdrücklich in eine spätere Phase verschiebt (`DEC`). Konzept und KI-Umsetzung 3.3 und 5 sind angeglichen.
4. Annahme: Die Konsolidierung und Übernahme von Erkenntnissen sind Sache der Befehle `learn-promote` und `learn-consolidate`; diese Datei beschreibt nur die Verhaltensregel für den Koordinator.
5. Offen: Wie ein Konflikt zwischen einer Erkenntnis zur Arbeitsweise und `security-baseline.md` zu behandeln ist, regeln die Quellen nicht; sie nennen nur die Mindestregeln als Grenze. Angenommen: Auch die Sicherheits-Grundanforderungen gehen den Erkenntnissen vor; Klärung nötig.
6. Offen: Ob Erkenntnisse mit Geltung „allgemein“ im Projekt weiterhin gelten, nachdem sie ins Plugin übernommen wurden (Kennzeichnung „übernommen“ laut `learn-promote`); angenommen: Sie gelten im Projekt weiter, bis eine neue Plugin-Fassung sie abdeckt.
7. Offen: Wie ein Fachexperte „denselben Auftrag“ ohne Erinnerung fortsetzen kann, wenn die Plattform keine Fortsetzung kennt (z.B. Codex, `spec/platforms.md`); die Ersatzlösung steht dort.
8. Erledigt (A-06): Der frühere Widerspruch zwischen Konzept und KI-Umsetzung 3.3 (`approve` meldet nur) ist behoben; siehe Annahme 3.
9. Hinweis: Die Reihenfolge „Schritt 3 je Durchgang einmal vollständig“ ist Teil von `idea` (Phase 1) und hier nur als Regel des Koordinators wiederholt; die Befehls-Spezifikation (`CMD-…`) führt sie im Ablauf.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt (Annahme: eigene Regeldatei) |
| 0.1.1 | 2026-12-14 | A-01 (Merge und Release immer nur mit Rückfrage), A-06 (`approve` hält bei zurückgestellten Fragen an) |
| 0.1.2 | 2026-12-14 | Annahme 1 erledigt: `coordination.md` in KI-Umsetzung 3.1 aufgenommen |
| 0.1.3 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Prüfung von Technologie-Skills bei erster Nutzung |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Aufteilung nach Leser auf `coordination.md`, `delegation.md`, `agent-contract.md`; Prüfbefunde nach `findings.md` (RUL-04); kein doppelter Text aus Wortlaut und Ablauf; Leseliste über TOL-09; Technologie-Skills nur in den benötigten Punkten, Prüfung eines `draft`-Skills einmal je Fassung und Projekt |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Plugin-Pflichtlektüre nur in der Datei des Fachexperten; Dokumentkonventionen als Kurzfassung in `agent-contract.md`, Formprüfung durch TOL-10 |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
