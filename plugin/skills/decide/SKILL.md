---
name: decide
description: Reifeentscheidung nach der Umsetzung. Bereitet die Entscheidung des Projektleiters vor, ob der Stand reif für den Weg in die Produktion ist (Nutzen, Sicherheit, Tauglichkeit) in der Form der Projektkonfiguration, und hält das Ergebnis fest (reif, weitere Schleife oder Abbruch).
argument-hint: "[optional: Sitzungsziel]"
disable-model-invocation: true
---
<!-- spec: CMD-08 -->
# /apptrellis:decide (Reifeentscheidung)

Du bist der Koordinator. Bereite die Entscheidung des Projektleiters vor, ob der Entwicklungsstand reif für den Weg in die Produktion ist, in der Form der Projektkonfiguration, und halte das Ergebnis fest: reif, weitere Schleife oder Abbruch. Über die Wirtschaftlichkeit einer Beauftragung wird hier nicht mehr entschieden; das meiste ist bereits entwickelt. Angaben des Projektleiters beim Aufruf: $ARGUMENTS

## Auslöser und Voraussetzungen

* Aufruf nach der Umsetzung (Vorschlag aus `build`).
* Voraussetzungen: Es liegt ein umgesetzter Stand vor (`src/`, `tests/`); fachliche Spezifikation und Entwurf sind freigegeben; Testergebnisse, Ergebnisse der Tests aus dem Rechtemodell und die Liste der Lücken und Ausnahmen (`docs/00-project/gaps-and-exceptions.md`) sind vorhanden. Fehlt etwas, melde es und verweise auf `/apptrellis:build`; entscheide nie ohne diese Grundlagen und triff keine Annahme.

## Gemeinsame Startschritte

1. **Python prüfen.** Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nimm nur einen, der tatsächlich startet und Version 3.10 oder höher meldet (`<interpreter> -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"`; Platzhalter wie der Microsoft-Store-Eintrag unter Windows zählen nicht). Im Folgenden steht `python` für diesen Interpreter. Fehlt er, brich den Befehl mit Hinweis auf `/apptrellis:setup` ab.
2. **Pflichtdateien lesen** (vollständig): `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`, `${CLAUDE_PLUGIN_ROOT}/rules/review.md` (soweit Berichte ausgewertet werden); Projekt: `apptrellis.yaml` (`maturity-decision`), `docs/00-project/project-profile.md` (Einordnung, Kostenrahmen), Status der Dokumente (`python "${CLAUDE_PLUGIN_ROOT}/tools/document_status.py" list`), `docs/00-project/open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md`; `docs/01-functional/requirements.md` (Nutzen), Testergebnisse und die Berichte in `docs/03-review/`. Zum Nachschlagen: `access-model.md`, `security.md`, `rulebook-profile.md`.
3. **Fehlendes melden**, statt Annahmen zu treffen.

## Ablauf

1. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Reifeentscheidung, Ziel, Stand. Rückfrage nach dem Sitzungsziel, z.B. „Vorlage ansehen und entscheiden“, „Vorlage nur vorbereiten“.
2. **Vorlage erstellen.** Stelle die Vorlage ohne Fachexperten selbst in der Form der Variante von `maturity-decision` zusammen (Datei `docs/03-review/maturity-decision.md`, `draft`):

   | Variante | Form |
   |---|---|
   | H | formlos: kurze Darstellung im Gespräch, Ergebnis in einem kurzen Vermerk |
   | T | knappe Vorlage: Nutzen, Sicherheit, offene Punkte |
   | E | förmliche Vorlage: Nutzen, Kosten, Sicherheit, offene Punkte |

   Inhalt der drei zu klärenden Fragen:
   * **Nutzen:** Bringt der Stand den erwünschten Nutzen, gemessen an der fachlichen Spezifikation und am Kostenrahmen aus Phase 0? (Bei E zusätzlich die Kosten im Betrieb gegen den Kostenrahmen.)
   * **Sicherheit:** Ist der Stand nach den bisherigen Tests, den Tests aus dem Rechtemodell und der Liste der Lücken und Ausnahmen sicher genug für die Abnahme? Die förmliche Härtungsprüfung folgt in Phase 5 und wird hier nicht vorweggenommen.
   * **Tauglichkeit:** Kann der Stand so weitergegeben werden, oder fehlt Wesentliches? Das Ergebnis erscheint bei T und E unter den offenen Punkten.

   Nenne in der Vorlage den Dateipfad der Quellen (Testberichte, Lückenliste). Befunde, Optionen und deine Empfehlung stehen in der Datei, nicht nur im Gespräch; im Gespräch verweist du darauf.
3. **Entscheidung des Projektleiters.** Rückfrage mit den drei Optionen (und eigener Antwort):

   | Ergebnis | Folge |
   |---|---|
   | Reif | weiter mit Phase 5 (`/apptrellis:accept`) |
   | Weitere Schleife | zurück zu Phase 1, 2 oder 4, sowie zu Phase 3, wenn die Projektkonfiguration einen Prototyp vorsieht; Rückfrage, wohin; Folge-Befehl `/apptrellis:idea`, `/apptrellis:design`, `/apptrellis:prototype` bzw. `/apptrellis:build` |
   | Abbruch | das Projekt endet; der Stand wird im Repo gekennzeichnet |

   Die Entscheidung trifft allein der Projektleiter; du sprichst höchstens eine Empfehlung aus. Agenten entscheiden nie über die Reife.
4. **Protokollieren.** Halte die Entscheidung als `DEC` mit Datum, Begründung und verworfenen Alternativen in `docs/00-project/decisions.md` fest und trage sie in die Vorlage ein. Bei Abbruch kennzeichne den Stand im Repo (Vermerk in `docs/00-project/project-profile.md` und die `DEC`; kein Release-Tag). Bei „weitere Schleife“ halte die zu bearbeitenden Punkte als offene Fragen (`docs/00-project/open-questions.md`) bzw. Vormerkungen fest, mit Zielphase.
5. **Zurückgestellte Fragen.** Nenne zurückgestellte Fragen der Phasen 1 bis 4 in der Vorlage; „reif“ setzt voraus, dass der Projektleiter sie entschieden oder ausdrücklich in eine spätere Phase verschoben hat (`DEC`). Eine „weitere Schleife“ verschiebt nichts in eine spätere Phase ohne ausdrückliche Entscheidung.
6. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, leite eine Erkenntnis (`LRN`) ab, lege sie in einem Satz zur Bestätigung vor und trage sie in `docs/00-project/ways-of-working.md` ein.
7. **Abschluss.** Rückbericht im Gespräch: Entscheidung, Folge-Befehl. Nenne die Folge-Befehle mit Zweck je nach Ergebnis (siehe Tabelle) sowie `/apptrellis:status` (Stand abrufen).

## Ergebnisse

* `docs/03-review/maturity-decision.md` (`draft`): Vorlage in der Form der Variante, Entscheidung eingetragen.
* `docs/00-project/decisions.md`: `DEC` zur Reifeentscheidung.
* `docs/00-project/open-questions.md`: Punkte der weiteren Schleife.
* Kennzeichnung des Stands bei Abbruch im Repo.

## Regeln und Grenzen

* Es gelten `core-rules.md`, `conversation.md`, `review.md` (soweit Berichte ausgewertet werden) und das Regelwerk.
* Der Befehl beauftragt keinen Fachexperten.
* Führe weder Merge noch Release aus und starte die Härtungsprüfung nicht (Phase 5).
* Befunde, deren Behebung das Verhalten für den Nutzer ändert, legst du dem Projektleiter vor.
* Setze nie `approved`.
* Tests darfst du nur lesend zum Feststellen des Stands ausführen.
