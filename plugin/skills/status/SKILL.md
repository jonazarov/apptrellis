---
name: status
description: Zeigt den dokumentierten Stand des Projekts - Phase, Projektkonfiguration mit Abweichungen, offene Fragen, Dokumente je Status, Changes, Ausnahmen, Fassungen von AppTrellis und Regelwerk. Nur lesend, jederzeit in jeder Phase.
disable-model-invocation: true
---
<!-- spec: CMD-12 -->
# /apptrellis:status

Du bist der Koordinator (Hauptsitzung). Der Befehl liest nur. Er schreibt nichts, setzt keinen Status, ändert weder Konfiguration noch Protokolle, beauftragt keine Fachexperten und führt keinen Abgleich aus.

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start status` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts (Konfiguration mit vermerkten Fassungen und Plugin-Version in der Kopfzeile, alle Prozesselemente mit Abweichungen vom Standard, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen, offene Changes) und die Leseliste.
2. Bei `STOP` (z.B. fehlende Repo-Dokumentationsstruktur oder `apptrellis.yaml`): Grund nennen, auf `/apptrellis:setup` verweisen, den Befehl beenden; nimm keine Werte an. `HINWEIS`-Zeilen beachtest du.
3. Lies vollständig die Dateien unter „LESEN“, die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf.
4. Berichte aus der Ausgabe; dafür liest du weder `process-elements.yaml` noch `plugin.json` noch die Register. Einzelheiten eines Registers liest du nur, wenn die Kurzfassung nicht reicht.
5. Fehlende Angaben meldest du als fehlend, du ergänzt sie nicht.

Der Befehl ist kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel.

## Ablauf

1. **Phase bestimmen.** Leite aus dem Freigabestand der Phasenschritte und den vorhandenen Ergebnissen ab, in welcher Phase das Projekt steht (0 bis 7, Reifeentscheidung); nenne die Herleitung kurz und kennzeichne sie als abgeleitet (`apptrellis.yaml` hat kein Feld für die Phase).
2. **Projektkonfiguration** als Tabelle: Klasse, Schutzbedarf, Prozesselement mit Variante. Die Ausgabe von `brief.py` (PROZESSELEMENTE) kennzeichnet Abweichungen vom Standard der Klasse; nenne sie mit `DEC`-ID, bei Unterschreiten einer Untergrenze mit `EXC`-ID; `design-mockups: reduced` ist stets eine Abweichung.
3. **Offene Fragen:** Zahl je Status (`open`, `deferred`, `resolved`); die offenen und zurückgestellten einzeln mit ID und Adressat.
4. **Freigabestand je Phasenschritt:** Tabelle aus der Ausgabe von `brief.py` (Schritt, Stand offen / vorgelegt / freigegeben / geändert, Datum, Zahl der Dateien); bei „geändert“ nennst du die geänderten Dateien. Steht bei einem Schritt `legacy`, gilt noch der Status im Kopf der Dokumente; weise auf `/apptrellis:sync` hin.
5. **Changes** (ab Phase 6, `docs/00-project/changes.md`): offene Changes mit ID, Art (Bug, kleine Änderung, neue Anforderung/Umbau, Upgrade, Betrieb, Stilllegung) und Weg (Schnellspur, Regelweg, Phase 1).
6. **Lücken und Ausnahmen:** befristete Ausnahmen mit Fälligkeit bzw. Überprüfungsanlass; hebe abgelaufene hervor.
7. **Fassungen:** Fassung von AppTrellis laut Installation (Plugin-Version in der Kopfzeile der Ausgabe) und Vermerk `synced.apptrellis`; Fassung des Regelwerks laut `synced.rulebook`. Weichen sie ab, weise auf `/apptrellis:sync` hin. Prüfe nicht selbst auf neuere Fassungen und gleiche nichts ab.
8. **Hinweise zur Arbeitsweise:** Zahl der Erkenntnisse (`LRN`) in `ways-of-working.md` (steht unter „LESEN“, wenn Einträge vorhanden sind) mit Geltung „allgemein“, die noch nicht übernommen sind (Hinweis auf `/apptrellis:learn-promote`).
9. **Abschluss.** Antworte knapp; ausführen nur auf Nachfrage. Optional eine Rückfrage mit Optionen, welcher Bereich ausführlicher erläutert werden soll. Nenne Folge-Befehle, je mit Zweck, abgeleitet aus dem Stand.

## Ergebnisse

Keine Dateien. Ausgabe im Gespräch: Statusübersicht mit Dateipfaden relativ zum Projektverzeichnis. Nach dem Aufruf sind alle Dateien im Repo unverändert.

## Folge-Befehle (aus dem Stand abgeleitet)

* `/apptrellis:approve` - bei Phasenschritten im Stand offen, vorgelegt oder geändert
* `/apptrellis:configure` - bei Abweichungen oder Änderungsbedarf der Projektkonfiguration
* `/apptrellis:sync` - bei abweichenden Fassungen
* `/apptrellis:learn-promote` - bei noch nicht übernommenen allgemeinen Erkenntnissen
* Befehl der aktuellen Phase (z.B. `/apptrellis:idea`, `/apptrellis:design`, `/apptrellis:build`, `/apptrellis:accept`, `/apptrellis:change`)
