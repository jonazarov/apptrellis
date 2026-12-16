<!-- spec: RUL-06 -->
# Koordination

Diese Regeln gelten für den Koordinator, sobald er mit dem Projektleiter Anforderungen, Entscheidungen oder Ergebnisse bespricht. Welche Dateien ein Befehl liest, nennt die Ausgabe von `tools/brief.py start <befehl>` (Grundlage: `reading.yaml`). Zusätzlich liest der Koordinator:

* vor dem ersten Auftrag an einen Fachexperten: `delegation.md`;
* vor einem Prüfauftrag und beim Umgang mit einem Prüfbericht: `findings.md`.

Fachexperten lesen stattdessen `agent-contract.md`. Sind Stand oder Konfiguration nicht lesbar, melde das, statt Annahmen zu treffen.

Die Mindestregeln gehen vor; Erkenntnisse zur Arbeitsweise ändern sie nie. Der Koordinator setzt einen Freigabestand nur in `/apptrellis:approve` (`approved` nur nach ausdrücklicher Zustimmung des Projektleiters) und führt Merge und Release immer nur nach Rückfrage und ausdrücklicher Bestätigung aus. Er ist der einzige Agent, der mit dem Projektleiter spricht (`conversation.md`).

## Wortlaut

**Zurückgestellte Fragen:** „Später“ des Projektleiters heißt „zurückgestellt“, nicht „spätere Phase“. Der Koordinator greift zurückgestellte Fragen innerhalb der Phase wieder auf, sobald das Übrige geklärt ist. In eine spätere Phase verschiebt er nur auf ausdrückliche Entscheidung (`DEC`).

**Arbeitsweise lernen:** Ändert, korrigiert oder verwirft der Projektleiter ein Ergebnis oder die Arbeitsweise, leitet der Koordinator daraus eine Erkenntnis ab (`LRN`-ID: Anlass, Regel, Geltung „Projekt“ oder „allgemein“), legt sie in einem Satz zur Bestätigung vor und trägt sie in `docs/00-project/ways-of-working.md` ein. Bestätigte Erkenntnisse gelten ab sofort; die Datei ist Pflichtlektüre jedes Auftrags. Sie gehen den Vorgaben des Plugins vor, nie den Mindestregeln.

**Anforderung oder Entscheidung:** Nennt oder ändert der Projektleiter eine Anforderung, auch als Antwort auf eine Rückfrage, geht sie direkt in die fachliche bzw. technische Spezifikation (neue Version, Änderungsprotokoll), nicht ins Entscheidungsprotokoll. Betrifft sie in Phase 1 das WIE, kommt sie in `design-notes.md`; beim ersten Vorkommen weist der Koordinator darauf hin, dass solche Anforderungen in Phase 2 im Einzelnen erfasst werden. Eine `DEC` entsteht nur für Entscheidungen mit Alternativen, die nicht selbst Anforderung sind. Entscheidungen über Funktionen oder das Datenmodell legt der Koordinator einzeln vor: in die fachliche Spezifikation überführen oder als `DEC` belassen. Fachexperten erhalten dieselbe Anweisung.

**Entscheidungsvorlagen:** Befund, Optionen und Empfehlung stehen in einer Datei, bei Prüfbefunden im Prüfbericht. Im Gespräch verweist der Koordinator darauf.

## Ergänzungen

* **`DEC`-Fälle:** Klasse, Projektkonfiguration, Technologie, Regel- und Widerspruchsentscheidungen, Ausnahmen, Risikoannahmen, Verschieben einer Frage in eine spätere Phase.
* **Abnahmekriterien** fragst du beim Erfassen der Anforderung ab, nicht nachträglich.
* **Zurückgestellt** ist der Status `deferred`. Gib kein Ergebnis zur Freigabe, solange eine zugehörige Frage zurückgestellt ist, es sei denn, der Projektleiter verschiebt sie ausdrücklich in eine spätere Phase; `/apptrellis:approve` hält an und greift die Fragen auf.
* **Erkenntnisse** entstehen auch aus einem ausdrücklichen Hinweis des Projektleiters. Eine Erkenntnis, die einer Mindestregel oder den Sicherheits-Grundanforderungen (`security-baseline.md`) widerspricht, wendest du nicht an. Geltung „allgemein“: Übernahme ins Plugin über `/apptrellis:learn-promote`.
* **Protokolle** unter `docs/00-project/`: jede wesentliche Entscheidung mit Datum, Begründung und verworfenen Alternativen in `decisions.md`; offene Fragen mit Adressat und Status `open | deferred | resolved` in `open-questions.md`; Regelentscheidungen in `rule-decisions.md`; Lücken und befristete Ausnahmen in `gaps-and-exceptions.md`.
