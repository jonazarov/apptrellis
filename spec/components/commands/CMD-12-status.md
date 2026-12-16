---
status: approved
version: 1.3.0
date: 2026-12-16
---

# CMD-12 `/apptrellis:status`

Ziel in `plugin/`: `skills/status/SKILL.md`

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Ablauf](#ablauf)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Abnahme](#abnahme)
9. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)
10. [Änderungsprotokoll](#änderungsprotokoll)

## Zweck

Den dokumentierten Stand des Projekts jederzeit abrufbar machen, auch in einer neuen Sitzung oder für eine andere Person: Phase, Projektkonfiguration mit Abweichungen, offene Fragen, Freigabestand je Phasenschritt, Fassungen von AppTrellis und Regelwerk. Der Befehl liest nur.

## Quellen

* Konzept: Grundsätze „Projektkonfiguration“ und „Abgleich der Grundlagen“; Phasenüberblick; Querschnittsthemen „Freigabestand und Versionierung“, „Entscheidungsprotokoll und offene Fragen“, „Gesprächsführung“ (Folge-Befehle, allgemeine Anweisungen).
* KI-Umsetzung: 3.3 (`status`, letzter Absatz), 3.6, 3.7, 4, 5, 7.1 (Punkt 5).

## Auslöser und Voraussetzungen

* Auslöser: Befehl des Projektleiters, jederzeit in jeder Phase.
* Voraussetzung: Repo mit Dokumentationsstruktur und `apptrellis.yaml`. Fehlt sie, meldet der Befehl das und verweist auf `/apptrellis:setup`; es werden keine Werte angenommen.

## Eingaben

* Start (KI-Umsetzung 3.3, letzter Absatz): `tools/brief.py start status` (TOL-09) prüft Voraussetzungen (Zeilen `STOP`, `HINWEIS`) und gibt den Stand in Kurzform aus: Konfiguration mit vermerkten Fassungen `synced` und Plugin-Version (Kopfzeile), alle Prozesselemente mit Variante, Inhalt und gekennzeichneten Abweichungen vom Standard der Klasse, Freigabestand je Phasenschritt, offene und zurückgestellte Fragen, Lücken und Ausnahmen, Regelentscheidungen, Zahl der Entscheidungen, offene Changes. Fehlende Voraussetzungen werden gemeldet.
* Pflichtlektüre: die Leseliste aus der Ausgabe (Lesetabelle `rules/reading.yaml`: `rules/core-rules.md`, `rules/conversation.md`; `docs/00-project/ways-of-working.md`, soweit Einträge vorhanden). Der Befehl berichtet aus der Ausgabe und liest dafür weder `rules/process-elements.yaml` noch das Manifest des Plugins noch die Register.
* Nachschlagen: Einzelheiten eines Registers unter `docs/00-project/` nur, wenn die Kurzfassung nicht reicht.
* Keine Angaben des Projektleiters erforderlich.

## Ablauf

1. Start über `tools/brief.py` ausführen. Der Befehl ist kein Phasen-Befehl; Eröffnung und Sitzungsziel entfallen (Annahme A1).
2. **Phase bestimmen.** Aus dem Freigabestand der Phasenschritte und den vorhandenen Ergebnissen ableiten, in welcher Phase das Projekt steht (0 bis 7, Reifeentscheidung); die Herleitung kurz benennen (Annahme A2).
3. **Projektkonfiguration** als Tabelle: Klasse, Schutzbedarf, Prozesselement mit Variante; Abweichungen vom Standard der Klasse gekennzeichnet, mit `DEC`-ID, bzw. `EXC`-ID bei Unterschreiten einer Untergrenze; `design-mockups: reduced` als Abweichung.
4. **Offene Fragen:** Zahl je Status (`open`, `deferred`, `resolved`), die offenen und zurückgestellten einzeln mit ID und Adressat.
5. **Freigabestand je Phasenschritt:** Tabelle aus der Ausgabe von `brief.py` (Schritt, Stand offen / vorgelegt / freigegeben / geändert, Datum, Zahl der Dateien); bei „geändert“ werden die geänderten Dateien genannt. Steht bei einem Schritt `legacy`, gilt noch der Status im Kopf der Dokumente; Hinweis auf `/apptrellis:sync`.
6. **Changes** (ab Phase 6, `docs/00-project/changes.md`): offene Changes mit ID, Art (Bug, kleine Änderung, neue Anforderung/Umbau, Upgrade, Betrieb, Stilllegung) und Weg (Schnellspur, Regelweg, Phase 1).
7. **Lücken und Ausnahmen:** befristete Ausnahmen mit Fälligkeit bzw. Überprüfungsanlass; abgelaufene hervorheben.
8. **Fassungen:** Fassung von AppTrellis laut Installation (Plugin-Version in der Kopfzeile der Ausgabe) und Vermerk `synced.apptrellis`, Fassung des Regelwerks laut `synced.rulebook`; Abweichung als Hinweis auf `/apptrellis:sync`. Der Befehl prüft nicht selbst auf neuere Fassungen und gleicht nichts ab.
9. **Hinweise zur Arbeitsweise:** Anzahl der Erkenntnisse (`LRN`) mit Geltung „allgemein“, die noch nicht übernommen sind (Hinweis auf `learn-promote`).
10. **Abschluss.** Antwort knapp, ausgeführt wird nur auf Nachfrage; Folge-Befehle je mit Zweck, abgeleitet aus dem Stand (z.B. `approve` bei Phasenschritten im Stand offen, vorgelegt oder geändert, `configure` bei Abweichungen, `sync` bei abweichenden Fassungen).

Rückfragen: keine zwingenden; am Ende optional eine Rückfrage mit Optionen, welcher Bereich ausführlicher erläutert werden soll.

## Ergebnisse

* Keine Dateien. Ausgabe im Gespräch: Statusübersicht mit Dateipfaden relativ zum Projektverzeichnis.
* Rückbericht an den Koordinator: nicht zutreffend (Hauptsitzung; kein Fachexperte).

## Regeln und Grenzen

* Geltende Regeln: `rules/core-rules.md`, `rules/conversation.md`.
* Schreibt nichts, setzt keinen Freigabestand, ändert weder Konfiguration noch Protokolle, beauftragt keine Fachexperten, führt keinen Abgleich aus.
* Fehlen Angaben, werden sie als fehlend gemeldet, nicht ergänzt.

## Abnahme

* Die Ausgabe enthält: Phase, Projektkonfiguration mit gekennzeichneten Abweichungen, offene und zurückgestellte Fragen, Freigabestand je Phasenschritt, Fassungen von AppTrellis und Regelwerk.
* Nach dem Aufruf sind alle Dateien im Repo unverändert.
* Ohne `apptrellis.yaml` wird gemeldet und auf `setup` verwiesen.
* Abweichende Fassungen führen zu einem Hinweis auf `sync`, nicht zu einem Abgleich.
* Die Ausgabe nennt Folge-Befehle mit Zweck und folgt den allgemeinen Anweisungen (knapp, formell, Pfade relativ).

## Annahmen und offene Punkte

* A1: `status` ist nicht an eine Phase gebunden, daher keine Eröffnung und kein Sitzungsziel.
* A2: Die Phase wird aus dem Freigabestand der Phasenschritte und vorhandenen Ergebnissen abgeleitet; `apptrellis.yaml` hat kein Feld für die aktuelle Phase.
* O1: Die Quellen legen nicht fest, woher die „Fassung von AppTrellis“ stammt (Plugin-Version der Installation gilt als Annahme).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | Changes aus `changes.md` angezeigt (B-03, A-09) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`; der Bericht stützt sich auf die Ausgabe von `brief.py` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.3.0 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
