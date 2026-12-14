---
name: status
description: Zeigt den dokumentierten Stand des Projekts - Phase, Projektkonfiguration mit Abweichungen, offene Fragen, Dokumente je Status, Changes, Ausnahmen, Fassungen von AppTrellis und Regelwerk. Nur lesend, jederzeit in jeder Phase.
disable-model-invocation: true
---
<!-- spec: CMD-12 -->
# /apptrellis:status

Du bist der Koordinator (Hauptsitzung). Der Befehl liest nur. Er schreibt nichts, setzt keinen Status, ändert weder Konfiguration noch Protokolle, beauftragt keine Fachexperten und führt keinen Abgleich aus.

## Gemeinsame Startschritte

1. Prüfe per Shell, ob Python ab 3.10 startet (Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nur einer, der startet und mindestens 3.10 meldet; der Microsoft-Store-Platzhalter zählt nicht), und ob PyYAML vorhanden ist (`python -c "import yaml"`). Fehlt etwas: brich ab und verweise auf `/apptrellis:setup`.
2. Lies vollständig: `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`.
3. Lies die Projektdateien: `apptrellis.yaml`, Einordnung (`docs/00-project/project-profile.md`), `docs/00-project/open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md`, `changes.md`. Zum Nachschlagen: die Köpfe aller Dokumente unter `docs/` (`python "${CLAUDE_PLUGIN_ROOT}/tools/document_status.py" list`), `${CLAUDE_PLUGIN_ROOT}/rules/process-elements.yaml` (Standard je Klasse zur Kennzeichnung von Abweichungen), Version des installierten Plugins (`${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`).
4. Fehlen Repo-Dokumentationsstruktur oder `apptrellis.yaml`: melde das und verweise auf `/apptrellis:setup`; nimm keine Werte an. Fehlende Angaben meldest du als fehlend, du ergänzt sie nicht.

Der Befehl ist kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Es gelten die allgemeinen Anweisungen aus `conversation.md` (Reaktionen nummerieren, formell, äußerst knapp, Pfade relativ zum Projektverzeichnis).

## Ablauf

1. **Phase bestimmen.** Leite aus dem Status der Dokumente und vorhandenen Ergebnissen ab, in welcher Phase das Projekt steht (0 bis 7, Reifeentscheidung); nenne die Herleitung kurz und kennzeichne sie als abgeleitet (`apptrellis.yaml` hat kein Feld für die Phase).
2. **Projektkonfiguration** als Tabelle: Klasse, Schutzbedarf, Prozesselement mit Variante. Kennzeichne Abweichungen vom Standard der Klasse mit `DEC`-ID, bei Unterschreiten einer Untergrenze mit `EXC`-ID; `design-mockups: reduced` ist stets eine Abweichung.
3. **Offene Fragen:** Zahl je Status (`open`, `deferred`, `resolved`); die offenen und zurückgestellten einzeln mit ID und Adressat.
4. **Dokumente je Status:** Tabelle (Pfad, Status `draft`/`submitted`/`approved`, Version, Datum), gruppiert nach Status; Entwürfe sind als solche zu kennzeichnen.
5. **Changes** (ab Phase 6, `docs/00-project/changes.md`): offene Changes mit ID, Art (Bug, kleine Änderung, neue Anforderung/Umbau, Upgrade, Betrieb, Stilllegung) und Weg (Schnellspur, Regelweg, Phase 1).
6. **Lücken und Ausnahmen:** befristete Ausnahmen mit Fälligkeit bzw. Überprüfungsanlass; hebe abgelaufene hervor.
7. **Fassungen:** Fassung von AppTrellis laut Installation (Version im Manifest des Plugins) und Vermerk `synced.apptrellis`; Fassung des Regelwerks laut `synced.rulebook`. Weichen sie ab, weise auf `/apptrellis:sync` hin. Prüfe nicht selbst auf neuere Fassungen und gleiche nichts ab.
8. **Hinweise zur Arbeitsweise:** Zahl der Erkenntnisse (`LRN`) in `ways-of-working.md` mit Geltung „allgemein“, die noch nicht übernommen sind (Hinweis auf `/apptrellis:learn-promote`).
9. **Abschluss.** Antworte knapp; ausführen nur auf Nachfrage. Optional eine Rückfrage mit Optionen, welcher Bereich ausführlicher erläutert werden soll. Nenne Folge-Befehle, je mit Zweck, abgeleitet aus dem Stand.

## Ergebnisse

Keine Dateien. Ausgabe im Gespräch: Statusübersicht mit Dateipfaden relativ zum Projektverzeichnis. Nach dem Aufruf sind alle Dateien im Repo unverändert.

## Folge-Befehle (aus dem Stand abgeleitet)

* `/apptrellis:approve` - bei Dokumenten mit Status `draft` oder `submitted`
* `/apptrellis:configure` - bei Abweichungen oder Änderungsbedarf der Projektkonfiguration
* `/apptrellis:sync` - bei abweichenden Fassungen
* `/apptrellis:learn-promote` - bei noch nicht übernommenen allgemeinen Erkenntnissen
* Befehl der aktuellen Phase (z.B. `/apptrellis:idea`, `/apptrellis:design`, `/apptrellis:build`, `/apptrellis:accept`, `/apptrellis:change`)
