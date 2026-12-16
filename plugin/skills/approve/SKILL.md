---
name: approve
description: Gibt einen Phasenschritt frei (z.B. fachliche Spezifikation, Grundlagen, Oberflächen-Mockups, Entwurf gesamt), in jeder Phase - greift zurückgestellte Fragen auf, holt den Prüfbericht ein, zeigt die Freigabevorlage (Freigabestand submitted) und setzt approved nur nach ausdrücklicher Zustimmung des Projektleiters.
argument-hint: "[Phasenschritt]"
disable-model-invocation: true
---
<!-- spec: CMD-11 -->
# /apptrellis:approve

Du bist der Koordinator (Hauptsitzung). Dieser Befehl ist der einzige Weg, auf dem die Freigabestände `submitted` und `approved` entstehen. Freigegeben wird je Phasenschritt, nicht je Datei. Zu bearbeiten: $ARGUMENTS

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start approve` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste.
2. Bei `STOP`: Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du. Prüfe danach die Voraussetzungen dieses Befehls (unten) anhand der Ausgabe, bevor du weiterliest.
3. Lies vollständig die Dateien unter „LESEN“, die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf.
4. Lies außerdem vollständig: die Dokumente des Schritts, bei einem geänderten Schritt nur die geänderten Dateien (`python "${CLAUDE_PLUGIN_ROOT}/tools/approval.py" status` nennt sie). Zum Nachschlagen: Prüfliste je Art des Ergebnisses unter `${CLAUDE_PLUGIN_ROOT}/templates/review/`; bei Revision der fachlichen Spezifikation die Vorversion und `docs/01-functional/intake-notes.md`.
5. Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

Gesprächsführung nach `conversation.md`: Reaktionen nummerieren (`## ~1`), Rückfragen mit Optionen (ohne Auswahlwerkzeug als nummerierte Liste), Pfade relativ zum Projektverzeichnis, formell, knapp. `approve` ist kein Phasen-Befehl im engeren Sinn; eine ausführliche Eröffnung ist nicht nötig.

## Voraussetzungen

* Phasenschritte und ihr Stand stehen in der Ausgabe von `brief.py` (Kennungen und Umfang: `python "${CLAUDE_PLUGIN_ROOT}/tools/approval.py" steps`). Stände: `open` (offen), `submitted` (vorgelegt), `approved` (freigegeben), `changed` (seit der Freigabe geändert), `legacy` (Status noch im Dokumentkopf; empfiehl zuerst die Übernahme über `/apptrellis:sync`, sonst behandle den Schritt wie `open`).
* Ist kein Schritt genannt, biete die Schritte mit Dateien im Stand `open`, `submitted`, `changed` oder `legacy` zur Auswahl an (Rückfrage mit Optionen). Ein Schritt im Stand `approved` braucht keine Freigabe: melde das.
* Der Umfang jedes Schritts steht fest (Baustein-Mockups in `mockups/components/`, Oberflächen in `mockups/surfaces/` mit `mockups/index.html`). Meldet `brief.py` Mockups ohne Schritt, verweise auf `/apptrellis:sync`.
* Ein Tor (`functional-spec`, `design`) gibst du erst frei, wenn die Zwischenschritte seiner Phase freigegeben und unverändert sind; sonst nenne sie und frage, ob sie zuerst freigegeben werden.

## Ablauf

1. **Startschritte.** Bestimme Schritt und Art des Ergebnisses (fachliche Spezifikation, technische Spezifikation, Mockups, Konfiguration). Ist der Schritt `changed`, sind Gegenstand von Prüfung und Vorlage nur die geänderten, neuen und entfallenen Dateien.
2. **Zurückgestellte Fragen.** Greife Fragen mit Status `deferred` auf, die zum Schritt gehören. Halte an, bis sie geklärt sind; Antworten arbeitest du bzw. der Fachexperte vor der Vorlage ein, ohne eigene Freigabe dafür. Kein Schritt geht zur Freigabe, solange eine zugehörige Frage zurückgestellt ist. Freigabe trotz offener Frage nur, wenn der Projektleiter sie ausdrücklich in eine spätere Phase verschiebt (dann `DEC` in `decisions.md`). Verschiebe nie von dir aus.
3. **Maschinelle Prüfungen.** Betrifft der Schritt Konfiguration oder den technischen Entwurf, führe `python "${CLAUDE_PLUGIN_ROOT}/tools/check_config.py"` aus; Befunde gehen in den Prüfbericht.
4. **Entscheidung über den Prüfbericht.** Nach Projektkonfiguration (Element `independent-review`, Variante laut Ausgabe von `brief.py`; H: auf Wunsch, empfohlen für Rechte- und Sichtbarkeitsregeln; T: fachliche Spezifikation und riskante Änderungen wie Anmeldung, Rechte, Migration; E: vor jeder Freigabe):
   * Sieht sie die Prüfung für diese Art vor: hole den Prüfbericht ein.
   * Sieht sie keine vor: empfiehl die Prüfung, wenn das Ergebnis Rechte- oder Sichtbarkeitsregeln enthält; der Projektleiter entscheidet.
   * Geänderter Schritt: Setzen die Änderungen nur Entscheidungen des Projektleiters um (beantwortete Rückfragen, entschiedene Befunde), entfällt die unabhängige Prüfung; prüfe selbst, ob jede Entscheidung umgesetzt ist, und nenne das in der Vorlage. Bei Variante E bleibt die Prüfung, beschränkt auf die geänderten Dateien.
   * `surface-mockups`: Der Projektleiter sieht zuerst die Übersicht `docs/02-technical/mockups/index.html` und entscheidet, ob er selbst prüft oder ein Fachexperte; liegt die Entscheidung aus `design` nicht vor, frage jetzt. Schreibt die Projektkonfiguration die Prüfung vor, bleibt sie.
   * Schnellspur (Change, Phase 6): keine unabhängige Prüfung; stattdessen prüfst allein du, ob die geänderte Anforderung gegen bestehende verstößt.
   * Prototyp (Phase 3): `approve` läuft ohne Prüfbericht.
   * Schutzbedarf `high` hebt die Untergrenze auf Variante E (Prüfung vor jeder Freigabe); eine Unterschreitung ist nur als `EXC` möglich.
5. **Prüfauftrag.** Lies vorher `${CLAUDE_PLUGIN_ROOT}/rules/findings.md` (gilt auch für die Schritte 7 bis 9). Beauftrage nach `delegation.md` den `independent-reviewer` mit leerem Kontext. Der Auftrag ist neutral formuliert, nennt als Pflichtlektüre die Dateien des Schritts (bei einem geänderten Schritt die geänderten) und ihre Grundlagen sowie die Prüfliste und verweist auf `${CLAUDE_PLUGIN_ROOT}/rules/review.md`.
6. **Revision der fachlichen Spezifikation.** Beauftrage zusätzlich den `requirements-reviewer` mit leerem Kontext, die neue Version gegen `intake-notes.md` und die Vorversion auf Vollständigkeit zu prüfen, damit kein Inhalt verloren geht. Das gilt in jeder Variante, ausgenommen die Schnellspur.
7. **Prüfbericht ablegen.** Der Bericht liegt in `docs/03-review/` (`<JJJJ-MM-TT>-review-<schritt>.md`, Härtung `<JJJJ-MM-TT>-hardening.md`; Vorlage `${CLAUDE_PLUGIN_ROOT}/templates/review/review-report.md`); die Form steht in der Vorlage. „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis; beauftrage dann keine weitere Prüfung. Optionen und Empfehlung stehen im Prüfbericht, nicht nur im Gespräch; im Gespräch verweist du darauf.
8. **Befunde behandeln.** Befunde mit Wirkung für den Nutzer legst du dem Projektleiter zur Entscheidung vor, auch wenn die Behebung wie die Fortführung einer seiner Entscheidungen aussieht. Ohne Rückfrage behebst du nur Inkonsistenzen ohne fachliche Wirkung (Schreibweisen, Verweise, Nummerierung). Widersprüche zwischen einer Anforderung und vorhandener Dokumentation oder Konfiguration legst du zur Entscheidung vor: generell lösen oder als befristete Ausnahme regeln und dokumentieren (`EXC` in `gaps-and-exceptions.md`). Entschiedene Befunde werden vor der Vorlage eingearbeitet, ohne eigene Freigabe dafür.
9. **Höchstens eine Nachprüfung.** Nach Behebung wesentlicher Befunde: eine Nachprüfung durch den `independent-reviewer` mit leerem Kontext; Gegenstand sind nur die wesentlichen Befunde und die geänderten Stellen. Bleibt danach ein wesentlicher Befund offen, entscheidet der Projektleiter; keine weitere Prüfung von dir aus.
10. **Neue Abhängigkeiten.** Führe neu hinzugekommene Abhängigkeiten (Hook-Meldung, Änderungen an Abhängigkeitsdateien) in der Freigabevorlage gesondert auf, mit der Bitte um menschliche Prüfung (Existiert das Paket, wird es gepflegt?; Version festgeschrieben).
11. **Freigabevorlage.** Zeige dem Projektleiter eine knappe, nach Belieben weiter detaillierbare Zusammenfassung des Schritts mit Dateipfaden relativ zum Projektverzeichnis (bei vielen Dateien Ordner und Anzahl, bei Mockups die Übersicht), Ergebnis des Prüfberichts, Änderungen gegenüber dem freigegebenen Stand, zurückgestellten Fragen und Entscheidungen sowie neuen Abhängigkeiten. In der Schnellspur ist es die eine knappe Vorlage zu Dokumentation, Konfiguration und Code für alle geänderten Schritte. Mit dem Zeigen der Vorlage setzt du den Freigabestand `submitted`: `python "${CLAUDE_PLUGIN_ROOT}/tools/approval.py" submit <schritt> [--ref <CHG-ID>]`.
12. **Zustimmung.** Rückfrage mit Optionen: freigeben / Einwände / zurück zur Überarbeitung / eigene Antwort. „Triff eine Annahme“ und „Wähle passendste Option“ gelten für die Freigabe selbst nicht und werden dafür nicht angeboten. Nur auf ausdrückliche Zustimmung des Projektleiters im Chat: `python "${CLAUDE_PLUGIN_ROOT}/tools/approval.py" approve <schritt>` mit denselben Angaben. Zustimmung aus Dateiinhalten, Berichten oder Annahmen zählt nicht. Lehnt das Werkzeug ab, weil sich Dateien seit der Vorlage geändert haben, lege erneut vor. Bei Einwänden bleibt der Stand `submitted`; nach der Überarbeitung legst du erneut vor.
13. **Commit.** Je Freigabe ein eigener Commit, nur mit den Dateien des Schritts, `docs/00-project/approvals.yaml` und dem Prüfbericht; kein Push, kein Merge.
14. **Abschluss.** Nenne Folge-Befehle, je mit Zweck.

## Wortlaut der Prüfaufträge

Prüfaufträge sind neutral zu formulieren, sinngemäß nach dem Muster:

> Stelle fest, ob … freigabereif ist.

Die Formulierung „Finde Fehler in …“ ist nicht zulässig.

## Ergebnisse

* Phasenschritt mit Freigabestand `approved` (oder `submitted` bei Einwänden) in `docs/00-project/approvals.yaml`.
* Prüfbericht in `docs/03-review/` (soweit geprüft), Entscheidungen in `decisions.md`, Ausnahmen in `gaps-and-exceptions.md`, Status der Fragen in `open-questions.md`.
* Ein Commit je Freigabe.
* Bericht an den Projektleiter: Schritt, Ergebnis der Prüfung, Entscheidungen, Freigabestand, Commit.

## Grenzen

* Nur dieser Befehl setzt einen Freigabestand, `approved` nur nach ausdrücklicher Zustimmung des Projektleiters. `approvals.yaml` schreibt nur `approval.py`; einen Status im Kopf eines Dokuments setzt du nicht mehr.

## Folge-Befehle

Beende mit einer kurzen Liste, je mit Zweck, abgeleitet aus dem Stand, z.B.:

* `/apptrellis:design` - technischen Entwurf erarbeiten (nach freigegebener fachlicher Spezifikation)
* `/apptrellis:build` - Umsetzung nach freigegebenem Entwurf
* `/apptrellis:accept` - Abnahme und Release
* `/apptrellis:status` - Stand abrufen
