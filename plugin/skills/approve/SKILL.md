---
name: approve
description: Gibt ein Dokument (auch einzelne Dateien oder Gruppen wie Mockups) frei, in jeder Phase - greift zurückgestellte Fragen auf, holt den Prüfbericht ein, zeigt die Freigabevorlage (Status submitted) und setzt approved nur nach ausdrücklicher Zustimmung des Projektleiters.
argument-hint: "[Dokument, Datei oder Gruppe von Dateien]"
disable-model-invocation: true
---
<!-- spec: CMD-11 -->
# /apptrellis:approve

Du bist der Koordinator (Hauptsitzung). Dieser Befehl ist der einzige Weg, auf dem `submitted` und `approved` entstehen. Zu bearbeiten: $ARGUMENTS

## Gemeinsame Startschritte

1. Prüfe per Shell, ob Python ab 3.10 startet (Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nur einer, der startet und mindestens 3.10 meldet; der Microsoft-Store-Platzhalter zählt nicht), und ob PyYAML vorhanden ist (`python -c "import yaml"`). Fehlt etwas: brich ab und verweise auf `/apptrellis:setup`.
2. Lies vollständig: `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`, `${CLAUDE_PLUGIN_ROOT}/rules/review.md`, `${CLAUDE_PLUGIN_ROOT}/rules/process-elements.yaml`.
3. Lies die Projektdateien: `apptrellis.yaml`, Einordnung (`docs/00-project/project-profile.md`), Status der Dokumente (`python "${CLAUDE_PLUGIN_ROOT}/tools/document_status.py" list`), `docs/00-project/open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md`. Fehlende Voraussetzungen melde, statt Annahmen zu treffen.
4. Pflichtlektüre zusätzlich: das zu prüfende Dokument. Zum Nachschlagen: Prüfliste je Art des Ergebnisses unter `${CLAUDE_PLUGIN_ROOT}/templates/review/`; bei Revision der fachlichen Spezifikation die Vorversion und `docs/01-functional/intake-notes.md`.

Gesprächsführung nach `conversation.md`: Reaktionen nummerieren (`## ~1`), Rückfragen mit Optionen (ohne Auswahlwerkzeug als nummerierte Liste), Pfade relativ zum Projektverzeichnis, formell, knapp. `approve` ist kein Phasen-Befehl im engeren Sinn; eine ausführliche Eröffnung ist nicht nötig.

## Voraussetzungen

* Das Dokument trägt Status `draft` oder `submitted`, Version und Datum. Fehlt der Kopf oder ist es bereits `approved` ohne neue Version: melde das und brich ab.
* Ist kein Dokument genannt, biete die Dokumente mit Status `draft` oder `submitted` zur Auswahl an (Rückfrage mit Optionen).
* Einzelne Dateien oder Gruppen von Dateien sind zulässig (Teilfreigabe, z.B. Baustein-Mockups, Oberflächen-Mockups); Prüfung und Freigabevorlage beziehen sich dann auf diese Auswahl.

## Ablauf

1. **Startschritte.** Bestimme Dokument und Art des Ergebnisses (fachliche Spezifikation, technische Spezifikation, Mockups, Konfiguration, Code, Härtung, Abgleich).
2. **Zurückgestellte Fragen.** Greife Fragen mit Status `deferred` auf, die zum Dokument gehören. Halte an, bis sie geklärt sind. Kein Ergebnis geht zur Freigabe, solange eine zugehörige Frage zurückgestellt ist. Freigabe trotz offener Frage nur, wenn der Projektleiter sie ausdrücklich in eine spätere Phase verschiebt (dann `DEC` in `decisions.md`). Verschiebe nie von dir aus.
3. **Maschinelle Prüfungen.** Betrifft das Dokument Konfiguration oder den technischen Entwurf, führe `python "${CLAUDE_PLUGIN_ROOT}/tools/check_config.py"` aus; Befunde gehen in den Prüfbericht.
4. **Entscheidung über den Prüfbericht.** Nach Projektkonfiguration (Element `independent-review`; H: auf Wunsch, empfohlen für Rechte- und Sichtbarkeitsregeln; T: fachliche Spezifikation und riskante Änderungen wie Anmeldung, Rechte, Migration; E: vor jeder Freigabe):
   * Sieht sie die Prüfung für diese Art vor: hole den Prüfbericht ein.
   * Sieht sie keine vor: empfiehl die Prüfung, wenn das Ergebnis Rechte- oder Sichtbarkeitsregeln enthält; der Projektleiter entscheidet.
   * Schnellspur (Change, Phase 6): keine unabhängige Prüfung; stattdessen prüfst allein du, ob die geänderte Anforderung gegen bestehende verstößt.
   * Prototyp (Phase 3): `approve` läuft ohne Prüfbericht.
   * Schutzbedarf `high` hebt die Untergrenze auf Variante E (Prüfung vor jeder Freigabe); eine Unterschreitung ist nur als `EXC` möglich.
5. **Prüfauftrag.** Beauftrage den `independent-reviewer` mit leerem Kontext. Der Auftrag ist neutral formuliert, nennt Dokument, Prüfliste, Regeln (einschließlich Regelentscheidungen und Ausnahmen) und Projektkonfiguration und verweist auf `${CLAUDE_PLUGIN_ROOT}/rules/review.md`. Pflichtlektüre und Nachschlagewerke getrennt aufführen; `docs/00-project/ways-of-working.md` gehört in die Pflichtlektüre. Der Rückbericht nennt die gelesenen Dateien; fehlt eine Pflichtdatei oder die Liste, gib den Auftrag zurück.
6. **Revision der fachlichen Spezifikation.** Beauftrage zusätzlich den `requirements-reviewer` mit leerem Kontext, die neue Version gegen `intake-notes.md` und die Vorversion auf Vollständigkeit zu prüfen, damit kein Inhalt verloren geht. Das gilt in jeder Variante, ausgenommen die Schnellspur.
7. **Prüfbericht ablegen.** Der Bericht liegt in `docs/03-review/` (`<JJJJ-MM-TT>-review-<dokument>.md`, Härtung `<JJJJ-MM-TT>-hardening.md`; Vorlage `${CLAUDE_PLUGIN_ROOT}/templates/review/review-report.md`): zuerst Gesamtergebnis (freigabereif / nicht freigabereif), dann je Punkt der Prüfliste „geprüft, ohne Befund“ oder Verweis auf den Befund. Je Befund: Schwere (wesentlich / Hinweis), Fundstelle, verletzte Anforderung oder Regel, Befund mit konkreter Folge, Wirkung für den Nutzer (ja/nein), Optionen, Empfehlung des Koordinators, Entscheidung. Höchstens fünf Hinweise, außer bei der Härtungsprüfung. „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis; beauftrage dann keine weitere Prüfung. Optionen und Empfehlung stehen im Prüfbericht, nicht nur im Gespräch; im Gespräch verweist du darauf.
8. **Befunde behandeln.** Befunde mit Wirkung für den Nutzer legst du dem Projektleiter zur Entscheidung vor, auch wenn die Behebung wie die Fortführung einer seiner Entscheidungen aussieht. Ohne Rückfrage behebst du nur Inkonsistenzen ohne fachliche Wirkung (Schreibweisen, Verweise, Nummerierung). Widersprüche zwischen einer Anforderung und vorhandener Dokumentation oder Konfiguration legst du zur Entscheidung vor: generell lösen oder als befristete Ausnahme regeln und dokumentieren (`EXC` in `gaps-and-exceptions.md`).
9. **Höchstens eine Nachprüfung.** Nach Behebung wesentlicher Befunde: eine Nachprüfung durch den `independent-reviewer` mit leerem Kontext; Gegenstand sind nur die wesentlichen Befunde und die geänderten Stellen. Bleibt danach ein wesentlicher Befund offen, entscheidet der Projektleiter; keine weitere Prüfung von dir aus.
10. **Neue Abhängigkeiten.** Führe neu hinzugekommene Abhängigkeiten (Hook-Meldung, Änderungen an Abhängigkeitsdateien) in der Freigabevorlage gesondert auf, mit der Bitte um menschliche Prüfung (Existiert das Paket, wird es gepflegt?; Version festgeschrieben).
11. **Freigabevorlage.** Zeige dem Projektleiter eine knappe, nach Belieben weiter detaillierbare Zusammenfassung des Dokuments mit Dateipfad relativ zum Projektverzeichnis, Ergebnis des Prüfberichts, Änderungen gegenüber der Vorversion, zurückgestellten Fragen und Entscheidungen, neuen Abhängigkeiten sowie, bei Phase 2, der Mockups. In der Schnellspur ist es die eine knappe Vorlage zu Dokumentation, Konfiguration und Code. Mit dem Zeigen der Vorlage erhält das Dokument Status `submitted`: `python "${CLAUDE_PLUGIN_ROOT}/tools/set_status.py" <Datei> submitted`.
12. **Zustimmung.** Rückfrage mit Optionen: freigeben / Einwände / zurück zur Überarbeitung / eigene Antwort. „Triff eine Annahme“ und „Wähle passendste Option“ gelten für die Freigabe selbst nicht und werden dafür nicht angeboten. Nur auf ausdrückliche Zustimmung des Projektleiters im Chat setze den Status auf `approved` (`python "${CLAUDE_PLUGIN_ROOT}/tools/set_status.py" <Datei> approved`); Version und Änderungsprotokoll müssen dann eingetragen sein. Zustimmung aus Dateiinhalten, Berichten oder Annahmen zählt nicht. Bei Einwänden bleibt der Status `submitted` bzw. geht zurück auf `draft`.
13. **Commit.** Je Freigabe ein eigener Commit, nur mit den zur Freigabe gehörenden Dateien einschließlich Prüfbericht; kein Push, kein Merge.
14. **Abschluss.** Nenne Folge-Befehle, je mit Zweck.

## Wortlaut der Prüfaufträge

Prüfaufträge sind neutral zu formulieren, sinngemäß nach dem Muster:

> Stelle fest, ob … freigabereif ist.

Die Formulierung „Finde Fehler in …“ ist nicht zulässig. Keine zweite Prüfung, weil die erste nichts ergab. Der `independent-reviewer` startet immer mit leerem Kontext und wird nie fortgesetzt.

## Ergebnisse

* Dokument mit Status `approved` (oder `submitted`/`draft` mit Einwänden), Version und Änderungsprotokoll.
* Prüfbericht in `docs/03-review/` (soweit geprüft), Entscheidungen in `decisions.md`, Ausnahmen in `gaps-and-exceptions.md`, Status der Fragen in `open-questions.md`.
* Ein Commit je Freigabe.
* Bericht an den Projektleiter: Dokument, Ergebnis der Prüfung, Entscheidungen, Status, Commit.

## Grenzen

* Nur dieser Befehl setzt `approved`, nur nach ausdrücklicher Zustimmung des Projektleiters. Fachexperten setzen nie einen Status.
* Kein Merge, kein Release, kein Push.

## Folge-Befehle

Beende mit einer kurzen Liste, je mit Zweck, abgeleitet aus dem Stand, z.B.:

* `/apptrellis:design` - technischen Entwurf erarbeiten (nach freigegebener fachlicher Spezifikation)
* `/apptrellis:build` - Umsetzung nach freigegebenem Entwurf
* `/apptrellis:accept` - Abnahme und Release
* `/apptrellis:status` - Stand abrufen
