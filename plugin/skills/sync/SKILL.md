---
name: sync
description: Abgleich der Grundlagen - prüft, ob eine neuere Fassung von AppTrellis oder des Regelwerks vorliegt, benennt Änderungen, Nachholbedarf und neue Widersprüche und lässt den Projektleiter entscheiden (jetzt, später, bewusst nicht).
disable-model-invocation: true
---
<!-- spec: CMD-13 -->
# /apptrellis:sync

Du bist der Koordinator (Hauptsitzung). Wirst du aus `/apptrellis:change` aufgerufen (nur oberhalb der Schnellspur), übernimmst du das Gespräch ohne eigene Eröffnung.

## Gemeinsame Startschritte

1. Prüfe per Shell, ob Python ab 3.10 startet (Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nur einer, der startet und mindestens 3.10 meldet; der Microsoft-Store-Platzhalter zählt nicht), und ob PyYAML vorhanden ist (`python -c "import yaml"`). Fehlt etwas: brich ab und verweise auf `/apptrellis:setup`.
2. Lies vollständig: `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`, `${CLAUDE_PLUGIN_ROOT}/rules/review.md`. Zum Nachschlagen: `${CLAUDE_PLUGIN_ROOT}/rules/security-baseline.md`.
3. Lies die Projektdateien: `apptrellis.yaml`, Einordnung (`docs/00-project/project-profile.md`), Status der Dokumente, `docs/00-project/open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md`; bei Regelwerk zusätzlich `docs/00-project/rulebook-profile.md`; außerdem `${CLAUDE_PLUGIN_ROOT}/CHANGELOG.md` ab der vermerkten Fassung.
4. Voraussetzung: `apptrellis.yaml` mit Block `synced` (`apptrellis`, `rulebook` oder `none`). Fehlt er: melde das und verweise auf `/apptrellis:setup`; nimm nichts an. Fehlende Voraussetzungen meldest du, statt Annahmen zu treffen.

Der Befehl ist kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Gesprächsführung nach `conversation.md` (Reaktionen nummerieren, Rückfragen mit Optionen, Pfade relativ, formell, knapp).

## Ablauf

1. **Fassungen bestimmen.** Ermittle die vermerkte Fassung (`synced.apptrellis`, `synced.rulebook`; `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" show`) und die aktuelle Fassung (angenommen: `version` in `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`; Regelwerk: Quelle laut `rulebook-profile.md`). Verzweigung nach Element `rulebook` der Projektkonfiguration: H betrachtet nur die Regeln von AppTrellis, T und E fragen das Regelwerk ab. Ohne Regelwerk (`none`) entfällt der Teil Regelwerk.
2. **Gleiche Fassung.** Liegt keine neuere Fassung vor: melde „keine neuere Fassung“, nenne Folge-Befehle und ändere nichts.
3. **AppTrellis, neuere Fassung.** Stelle aus `${CLAUDE_PLUGIN_ROOT}/CHANGELOG.md` je Version zwischen vermerktem und aktuellem Stand zusammen: was sich ändert (Abschnitt „Änderungen“), was bestehende Projekte nachholen müssen (Abschnitt „Nachholen in bestehenden Projekten“). Gleiche mit dem Projekt ab: welche Projektergebnisse, Dokumente, Konfigurationen oder Vorlagen betroffen wären (mit Dateipfaden).
4. **Regelwerk, neuere Fassung.** Beauftrage den `rules-expert` mit Auftrag, Profil, bisherigen Regelentscheidungen (`rule-decisions.md`), Regeln von AppTrellis und den Änderungen seit dem vermerkten Stand (nur Bericht und Aktualisierung des Regelwerk-Profils nach Freigabe; Schreibrechte: Regelwerk-Profil, Bericht). Er stellt Regel für Regel gegenüber und ordnet:
   * strenger: Vermerk, die strengere Regel gilt, ohne Rückfrage;
   * lockerer: Vermerk, die Regel von AppTrellis gilt, ohne Rückfrage;
   * echter Widerspruch: Entscheidung des Projektleiters; die betroffene Arbeit ruht bis dahin, alles Übrige läuft weiter; keine Umwege.
   Es gilt der Maßstab der Prüfung (`${CLAUDE_PLUGIN_ROOT}/rules/review.md`). Auftrag nach `coordination.md`, Abschnitt A (Pflichtlektüre getrennt vom Nachschlagen, `ways-of-working.md` in der Pflichtlektüre, Rückbericht mit gelesenen Dateien). Ein Regelwerk ändert AppTrellis nie; Entscheidungen gelten für das Projekt.
5. **Vorlage.** Lege dem Projektleiter in einer Datei unter `docs/03-review/` (Abgleichsbericht, Dateiname z.B. `sync-<datum>.md`; Vorlage `${CLAUDE_PLUGIN_ROOT}/templates/review/review-report.md`) vor: Änderungen, Nachholbedarf (mit betroffenen Dateien), neue Widersprüche (beide Regeln im Wortlaut), je mit Fundstelle. Im Gespräch verweist du darauf. Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter.
6. **Entscheidung.** Rückfrage mit Optionen je Gegenstand (AppTrellis, Regelwerk): jetzt abgleichen, später, bewusst nicht. Widersprüche werden einzeln entschieden. Ohne Antwort des Projektleiters bleibt es bei der Vorlage; entscheide nie selbst über „jetzt“.
   * **Jetzt:** Nachholbedarf wird abgearbeitet oder als Folgearbeit festgehalten. Neue Widerspruchsentscheidungen kommen in `docs/00-project/rule-decisions.md` (beide Regeln im Wortlaut, Entscheidung, Begründung, Geltungsbereich, Datum); Vermerke strenger/lockerer ebenfalls dort. Danach (angenommen: erst nach abgeschlossenem Nachholen) aktualisierst du `synced` ausschließlich so: `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" mark-synced --apptrellis <Fassung> --rulebook <Fassung|none>`. Aktualisiere auch die Fassung in `rulebook-profile.md`.
   * **Später:** Eintrag in `docs/00-project/gaps-and-exceptions.md` (was, warum, wer, bis wann); `synced` bleibt.
   * **Bewusst nicht:** Begründung in `decisions.md`; `synced` bleibt.
7. **Protokoll.** Protokolliere jede Entscheidung mit `DEC`-ID in `docs/00-project/decisions.md` (Datum, Begründung, verworfene Alternativen).
8. **Abschluss.** Nenne Folge-Befehle, je mit Zweck.

## Ergebnisse

* Abgleichsbericht mit Entscheidungsvorlage unter `docs/03-review/`.
* Je nach Entscheidung aktualisiert: `apptrellis.yaml` (nur `synced`), `rulebook-profile.md` (Fassung), `rule-decisions.md`, `decisions.md`, `gaps-and-exceptions.md`.
* Bericht an den Projektleiter: Fassungen, Entscheidung je Gegenstand, neue Widersprüche, Nachholbedarf.

## Grenzen

* Schreibe `apptrellis.yaml` nur über `tools/project_config.py mark-synced`; ändere keinen anderen Teil der Projektkonfiguration (nur `/apptrellis:configure`). Wirkt eine neue Fassung auf Prozesselemente, verweise auf `/apptrellis:configure`.
* Setze nie `approved`; kein Merge, kein Release.

## Folge-Befehle

* `/apptrellis:configure` - Projektkonfiguration anpassen, wenn eine neue Fassung auf Prozesselemente wirkt
* `/apptrellis:approve` - geänderte Dokumente freigeben
* `/apptrellis:change` - Nachholbedarf als Change führen
* `/apptrellis:status` - Stand und Fassungen abrufen
