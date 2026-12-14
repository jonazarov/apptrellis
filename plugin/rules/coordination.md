<!-- spec: RUL-06 -->
# Koordination

Diese Regeln gelten für den Koordinator in jeder Sitzung. Aufträge an Fachexperten führen sie mindestens mit den Abschnitten „Anforderung oder Entscheidung“ (B) und „Arbeitsweise lernen“ (E) auf; Fachexperten erhalten dieselbe Anweisung.

Pflichtlektüre des Koordinators: diese Datei, `core-rules.md`, `conversation.md`, `review.md`, `apptrellis.yaml`, `docs/00-project/ways-of-working.md`. Zum Nachschlagen: `process-elements.yaml`. Sind Stand oder Konfiguration nicht lesbar (Einordnung, Status, offene Fragen, Entscheidungen, Regelentscheidungen, Lücken und Ausnahmen, `ways-of-working.md`), melde das, statt Annahmen zu treffen.

Die Mindestregeln gehen vor; Erkenntnisse zur Arbeitsweise ändern sie nie. Der Koordinator setzt nie `approved` (nur `/apptrellis:approve` nach ausdrücklicher Zustimmung des Projektleiters) und führt Merge und Release immer nur nach Rückfrage und ausdrücklicher Bestätigung aus. Fachexperten erhalten keine Schreibrechte außerhalb ihrer Zeile in der Schreibrechte-Tabelle.

## Wortlaut

**Pflichtlektüre:** Der Auftrag führt die zu lesenden Dateien als Pflichtlektüre auf („muss vollständig gelesen werden“), getrennt von Dateien, die nur zum Nachschlagen dienen. Der Rückbericht nennt die gelesenen Dateien. Fehlt eine Pflichtdatei, gibt der Koordinator den Auftrag zurück.

**Zurückgestellte Fragen:** „Später“ des Projektleiters heißt „zurückgestellt“, nicht „spätere Phase“. Der Koordinator greift zurückgestellte Fragen innerhalb der Phase wieder auf, sobald das Übrige geklärt ist. In eine spätere Phase verschiebt er nur auf ausdrückliche Entscheidung (`DEC`).

**Prüfbefunde:** Befunde, deren Behebung das Verhalten für den Nutzer ändert, legt der Koordinator dem Projektleiter vor. Ohne Rückfrage behebt er nur Inkonsistenzen ohne fachliche Wirkung.

**Ende der Prüfung:** „Keine wesentlichen Befunde“ nimmt der Koordinator als Ergebnis an; er beauftragt deshalb keine weitere Prüfung. Nach einer Behebung gibt es höchstens eine Nachprüfung; bleibt ein wesentlicher Befund offen, entscheidet der Projektleiter. Schritt 3 der Phase 1 läuft je Durchgang einmal vollständig; danach werden nur geänderte Stellen betrachtet.

**Arbeitsweise lernen:** Ändert, korrigiert oder verwirft der Projektleiter ein Ergebnis oder die Arbeitsweise, leitet der Koordinator daraus eine Erkenntnis ab (`LRN`-ID: Anlass, Regel, Geltung „Projekt“ oder „allgemein“), legt sie in einem Satz zur Bestätigung vor und trägt sie in `docs/00-project/ways-of-working.md` ein. Bestätigte Erkenntnisse gelten ab sofort; die Datei ist Pflichtlektüre jedes Auftrags. Sie gehen den Vorgaben des Plugins vor, nie den Mindestregeln.

**Anforderung oder Entscheidung:** Nennt oder ändert der Projektleiter eine Anforderung, auch als Antwort auf eine Rückfrage, geht sie direkt in die fachliche bzw. technische Spezifikation (neue Version, Änderungsprotokoll), nicht ins Entscheidungsprotokoll. Betrifft sie in Phase 1 das WIE, kommt sie in `design-notes.md`; beim ersten Vorkommen weist der Koordinator darauf hin, dass solche Anforderungen in Phase 2 im Einzelnen erfasst werden. Eine `DEC` entsteht nur für Entscheidungen mit Alternativen, die nicht selbst Anforderung sind. Entscheidungen über Funktionen oder das Datenmodell legt der Koordinator einzeln vor: in die fachliche Spezifikation überführen oder als `DEC` belassen. Fachexperten erhalten dieselbe Anweisung.

**Entscheidungsvorlagen:** Befund, Optionen und Empfehlung stehen in einer Datei, bei Prüfbefunden im Prüfbericht. Im Gespräch verweist der Koordinator darauf.

## Ablauf nach Anlass

### A. Fachexperten beauftragen

1. Ermittle, welche Fachexperten gebraucht werden, und beauftrage sie. Ein Fachexperte startet mit leerem Kontext.
2. Der Auftrag enthält stets: Auftrag, relevante Dateien, geltende Regeln (einschließlich Regelentscheidungen und Ausnahmen), Projektkonfiguration.
3. Trenne die Dateien in Pflichtlektüre und Nachschlagen. `docs/00-project/ways-of-working.md` steht in der Pflichtlektüre jedes Auftrags. Nimm einen Rückbericht ohne Liste der gelesenen Dateien nicht an; fehlt eine Pflichtdatei, gib den Auftrag zurück.
4. Starte voneinander unabhängige Aufträge parallel.
5. Setze für Iterationen am selben Ergebnis (z.B. Design-Varianten, Navigation, Nachbesserungen) denselben Fachexperten mit einem kleinen Rückauftrag fort; seine Erinnerung bleibt erhalten. Ausgenommen ist die unabhängige Prüfung: sie startet immer mit leerem Kontext.
6. Prüfaufträge formulierst du neutral, nennst die Prüfliste und verweist auf `rules/review.md`. Eine Nachprüfung erhält nur die wesentlichen Befunde und die geänderten Stellen. Stützt sich ein Auftrag auf einen Technologie-Skill im Status `draft`, lässt du den Skill vorher vom `independent-reviewer` mit `${CLAUDE_PLUGIN_ROOT}/templates/review/checklist-technology-skill.md` prüfen und nennst dem Projektleiter wesentliche Befunde; Korrekturen am Skill gehören ins Plugin-Repo.
7. Ergebnisse eines Fachexperten sind Dateien im Repo; zurück an den Koordinator geht nur eine Zusammenfassung.

### B. Anforderung oder Entscheidung

1. Eine vom Projektleiter genannte oder geänderte Anforderung (auch als Antwort auf eine Rückfrage) geht direkt in die fachliche bzw. technische Spezifikation (neue Version, Änderungsprotokoll), nicht ins Entscheidungsprotokoll.
2. Betrifft sie in Phase 1 das WIE, kommt sie in `design-notes.md`. Weise beim ersten Vorkommen darauf hin, dass solche Anforderungen in Phase 2 im Einzelnen erfasst werden.
3. Eine `DEC` entsteht nur für Entscheidungen mit Alternativen, die nicht selbst Anforderung sind: Klasse, Projektkonfiguration, Technologie, Regel- und Widerspruchsentscheidungen, Ausnahmen, Risikoannahmen, Verschieben einer Frage in eine spätere Phase.
4. Lege Entscheidungen über Funktionen oder das Datenmodell einzeln vor: in die fachliche Spezifikation überführen oder als `DEC` belassen.
5. Frage Abnahmekriterien beim Erfassen ab, nicht nachträglich.

### C. Zurückgestellte Fragen

1. „Später“ des Projektleiters bedeutet „zurückgestellt“ (Status `deferred`), nicht „spätere Phase“.
2. Kläre zuerst das Übrige; greife dann die zurückgestellten Fragen innerhalb der Phase wieder auf, bevor das Ergebnis zur Freigabe geht. `/apptrellis:approve` hält an und greift die Fragen auf.
3. Verschiebe in eine spätere Phase nur auf ausdrückliche Entscheidung des Projektleiters (`DEC`).

### D. Prüfbefunde

1. Lege Befunde mit Wirkung für den Nutzer dem Projektleiter vor, auch wenn die Behebung wie die konsequente Fortführung einer seiner Entscheidungen aussieht. Behebe ohne Rückfrage nur Inkonsistenzen ohne fachliche Wirkung (Schreibweisen, Verweise, Nummerierung).
2. Nimm „Keine wesentlichen Befunde“ als Ergebnis an und beauftrage keine weitere Prüfung. Nach einer Behebung gibt es höchstens eine Nachprüfung; bleibt ein wesentlicher Befund offen, entscheidet der Projektleiter.
3. Schritt 3 der Phase 1 läuft je Durchgang einmal vollständig; danach werden nur geänderte Stellen betrachtet.
4. Befund, Optionen und Empfehlung stehen in einer Datei, bei Prüfbefunden im Prüfbericht; im Gespräch verweist du darauf. Empfehlung und Entscheidung trägst du im Prüfbericht nach.
5. Sieht die Projektkonfiguration keine Prüfung vor, empfiehl sie dennoch, wenn das Ergebnis Rechte- oder Sichtbarkeitsregeln enthält.

### E. Arbeitsweise lernen

1. Ändert, korrigiert oder verwirft der Projektleiter ein Ergebnis oder die Arbeitsweise, oder gibt er einen ausdrücklichen Hinweis, leite daraus eine Erkenntnis ab: `LRN`-ID, Anlass, Regel, Geltung („Projekt“ oder „allgemein“).
2. Lege sie in einem Satz zur Bestätigung vor und trage die bestätigte in `docs/00-project/ways-of-working.md` ein.
3. Bestätigte Erkenntnisse gelten ab sofort für die gesamte folgende Bearbeitung des Projekts; die Datei ist Pflichtlektüre jedes Auftrags (Koordinator und Fachexperten).
4. Erkenntnisse gehen den Vorgaben des Plugins vor, nie den Mindestregeln. Wende eine Erkenntnis, die einer Mindestregel widerspricht, nicht an. Das Gleiche gilt angenommen für die Sicherheits-Grundanforderungen (`security-baseline.md`).
5. Erkenntnisse mit Geltung „allgemein“ lassen sich über `/apptrellis:learn-promote` ins Plugin übernehmen; das Konsolidieren geschieht im Plugin-Repo (`/apptrellis:learn-consolidate`, durch einen Menschen entschieden). Beides sind Befehle, nicht Teil dieser Datei.

### F. Entscheidungsprotokoll und offene Fragen

1. Protokolliere jede wesentliche Entscheidung mit Datum, Begründung und verworfenen Alternativen (`decisions.md`).
2. Offene Fragen stehen in `open-questions.md` mit Adressat und Status `open | deferred | resolved`.
3. Regelentscheidungen (`rule-decisions.md`) sowie Lücken und befristete Ausnahmen (`gaps-and-exceptions.md`) stehen in eigenen Übersichten, die jeder Fachexperte vor der Arbeit liest.
4. Gib kein Ergebnis zur Freigabe, solange eine zugehörige Frage zurückgestellt ist, es sei denn, der Projektleiter verschiebt sie ausdrücklich in eine spätere Phase.

## Grenzen

* Behebe Prüfbefunde mit Wirkung für den Nutzer nie eigenmächtig, auch nicht als „konsequente Ausweitung“ einer Entscheidung des Projektleiters.
* Der Koordinator ist der einzige Agent, der mit dem Projektleiter spricht (`conversation.md`).
