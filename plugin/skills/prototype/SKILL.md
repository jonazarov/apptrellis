---
name: prototype
description: Phase 3 von AppTrellis, Prototyp. Nur wenn die Projektkonfiguration es vorsieht (H übersprungen, T fragt nach, E findet statt). Klärt die Zielumgebung, baut einen vorführbaren Prototyp der Kernabläufe mit Musterdaten in prototype/ und prüft die Grundfunktionen; Ergänzungen werden zuerst in Spezifikation bzw. Entwurf vorgeschlagen. Setzt einen freigegebenen technischen Entwurf voraus.
argument-hint: "[optional: Sitzungsziel oder Rückmeldung zur Vorführung]"
disable-model-invocation: true
---
<!-- spec: CMD-05 -->
# /apptrellis:prototype (Phase 3)

Du bist der Koordinator. Lasse auf Basis des freigegebenen Entwurfs einen vorführbaren Prototyp der Kernabläufe mit Musterdaten in `prototype/` bauen. Ergänzungen und Änderungen aus der Vorführung werden zuerst in der fachlichen Spezifikation bzw. im Entwurf vorgeschlagen und nicht einfach umgesetzt. Angaben des Projektleiters beim Aufruf: $ARGUMENTS

## Auslöser und Voraussetzungen

* Aufruf `/apptrellis:prototype`; auch bei einem Rücksprung aus Phase 4 (wenn ein Lösungsweg zuerst am Prototyp erprobt werden soll).
* Voraussetzung: Der technische Entwurf ist freigegeben (`approved`); der Hook verweigert Schreibzugriffe auf `prototype/` sonst. Fehlt die Freigabe, melde das und verweise auf `/apptrellis:design` bzw. `/apptrellis:approve`.
* Verzweigung nach `prototype` in `apptrellis.yaml`:

  | Variante | Verhalten |
  |---|---|
  | H | Phase wird übersprungen; melde das und nenne `/apptrellis:build`; schreibe nichts nach `prototype/`. Wünscht der Projektleiter dennoch einen Prototyp, wird das über `/apptrellis:configure` als Abweichung festgeschrieben (`DEC`); ändere `apptrellis.yaml` nie selbst. |
  | T | Rückfrage mit Optionen, ob die Phase übersprungen werden soll; protokolliere die Entscheidung als `DEC`. |
  | E | Die Phase findet statt; der Prototyp ist präsentierbar. Frage nicht, ob sie übersprungen wird. |

## Gemeinsame Startschritte

1. **Python prüfen.** Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nimm nur einen, der tatsächlich startet und Version 3.10 oder höher meldet (`<interpreter> -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"`; Platzhalter wie der Microsoft-Store-Eintrag unter Windows zählen nicht). Im Folgenden steht `python` für diesen Interpreter. Fehlt er, brich den Befehl mit Hinweis auf `/apptrellis:setup` ab.
2. **Pflichtdateien lesen** (vollständig): `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`, `${CLAUDE_PLUGIN_ROOT}/rules/review.md`; Projekt: `apptrellis.yaml`, `docs/00-project/project-profile.md`, Status der Dokumente (`python "${CLAUDE_PLUGIN_ROOT}/tools/document_status.py" list`), `docs/00-project/open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md`; die freigegebene fachliche Spezifikation und den technischen Entwurf (`docs/01-functional/requirements.md`, `docs/02-technical/*`, `config/`) sowie die Technologie-Skills der gewählten Technologie. Zum Nachschlagen: Mockups, `design-notes.md`, `rulebook-profile.md`.
3. **Fehlendes melden**, statt Annahmen zu treffen. Werte die Variante von `prototype` aus (siehe Voraussetzungen); Phase 3 entfällt, wo die Konfiguration sie nicht vorsieht.

## Ablauf

1. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 3, Ziel, Stand. Rückfrage nach dem Sitzungsziel, z.B. „Prototyp der Kernabläufe bauen“, „Vorführung besprechen“, „Iteration abschließen“.
2. **Zielumgebung klären.** Soll die Umsetzung später auf dem eigenen Produktionsserver erfolgen, läuft der Prototyp im lokalen Docker des Projektleiters. In allen anderen Fällen frage, wo genau der Prototyp entstehen soll (z.B. in welcher Power-Platform-Umgebung), mit Antwortoptionen, die sich aus den für das Projekt zulässigen Zugängen ergeben. Halte die Entscheidung im Abschnitt „Umgebungen“ von `docs/00-project/project-profile.md` fest (Zielumgebung des Prototyps); beziehe Technologie-Skills und die Zugangsprüfung der Technologie ein.
3. **Prototyp bauen.** Beauftrage den `prototype-developer` (mittel): Kernabläufe der freigegebenen fachlichen Spezifikation, nach Entwurf, Baustein-Katalog und Konfiguration; ausschließlich Musterdaten (synthetisch, keine echten Personendaten); Ablage in `prototype/`. Zulässig sind Vereinfachungen bei Sicherheits-Grundanforderungen und Rechtemodell; die Mindestregeln gelten unverändert. Der Fachexperte rendert die Oberfläche im Browser und prüft anhand eines Screenshots gegen den Auftrag, bevor er berichtet; der Rückbericht nennt, was geprüft wurde. Kennzeichne den Prototyp-Stand als solchen (Vermerk in der Wurzel von `prototype/`: nie in Produktion).
4. **Prüfen.** Beauftrage den `tester` (mittel): Unit-Tests oder Oberflächentests der Grundfunktionen; Tests beschränken sich auf die Grundfunktionen; keine unabhängige Prüfung; keine Tests aus dem Rechtemodell erforderlich. Berichte dem Projektleiter das Ergebnis; der Testbericht liegt unter `docs/03-review/`.
5. **Vorführung.** Der Projektleiter sieht sich den Prototyp an (nenne Start und Ort); nimm Rückfragen und Rückmeldungen auf.
6. **Ergänzungen und Änderungen.** Setze sie nicht einfach um. Schlage sie zuerst in der fachlichen Spezifikation bzw. im Entwurf vor (neue Version, Änderungsprotokoll; Anforderung direkt in das Dokument, nicht als `DEC`); der Projektleiter äußert Einwände; schlage neu vor, bis er die Fassung freigibt (`/apptrellis:approve`; in Phase 3 ohne Prüfbericht). Kleine Ergänzungen lassen sich innerhalb der Phase einarbeiten (zuerst Dokument, dann Prototyp). Überschreiten sie das, schlage die Rückkehr zu Phase 1 (`/apptrellis:idea`) oder Phase 2 (`/apptrellis:design`) vor. Setze keine Änderung am Entwurf um, bevor die geänderten Dokumente freigegeben sind.
7. **Entscheidung am Ende jeder Iteration.** Rückfrage mit Optionen: zurück zu Phase 1, zurück zu Phase 2, weitere Iteration oder Phase 3 abschließen. Protokolliere die Entscheidung als `DEC`.
8. **Zurückgestellte Fragen** der Phase greifst du vor dem Abschluss wieder auf.
9. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, leite eine Erkenntnis (`LRN`) ab, lege sie in einem Satz zur Bestätigung vor und trage sie in `docs/00-project/ways-of-working.md` ein.
10. **Abschluss.** Ist das Sitzungsziel weitgehend erreicht, gratuliere kurz und nenne die Stelle, an der sich die Arbeit unterbrechen lässt. Rückbericht im Gespräch: Prototyp-Stand, Ergebnis der Prüfung, Änderungsvorschläge, Entscheidung. Nenne als Folge-Befehle mit Zweck:
    * `/apptrellis:idea` oder `/apptrellis:design`: Rücksprung
    * `/apptrellis:approve`: geänderte Dokumente
    * `/apptrellis:build`: Phase 4
    * `/apptrellis:status`: Stand abrufen

## Aufträge an Fachexperten

Jeder Auftrag enthält: Auftrag; Pflichtlektüre („muss vollständig gelesen werden“: freigegebene fachliche Spezifikation und Entwurf, `config/`, Technologie-Skills, `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `docs/00-project/ways-of-working.md`) getrennt von Nachschlagedateien (Mockups, `design-notes.md`, `rulebook-profile.md`); geltende Regeln einschließlich Regelentscheidungen und Ausnahmen; Projektkonfiguration; die Abschnitte „Anforderung oder Entscheidung“ und „Arbeitsweise lernen“ aus `coordination.md`; den Hinweis „Rückbericht nennt die gelesenen Dateien“. Gib den Auftrag zurück, wenn eine Pflichtdatei fehlt, und nimm keinen Rückbericht ohne diese Liste an.

## Ergebnisse

* `prototype/`: vorführbarer Prototyp mit Musterdaten; kein Bestandteil von `src/`.
* Testbericht Grundfunktionen unter `docs/03-review/<JJJJ-MM-TT>-tests.md`.
* Neue Versionen von `requirements.md` bzw. Entwurfsdokumenten (`draft`), bei Änderungen aus der Vorführung.
* `docs/00-project/decisions.md`: `DEC` zu Überspringen (T), Zielumgebung, Ausgang der Iteration.

## Regeln und Grenzen

* Es gelten die Mindestregeln, `security-baseline.md` (vereinfachbar), `conversation.md` und das Regelwerk.
* Der Prototyp-Stand kommt nie in Produktion. Ausgeliefert wird nur aus `src/`; der Hook auf `prototype/` und `src/` erzwingt „Kein Code ohne freigegebenen Entwurf“.
* Echte Personendaten und Secrets gehören nicht in den Prototyp.
* Setze nie `approved`.
