---
status: approved
version: 1.2.1
date: 2026-12-16
---

# CMD-14 `/apptrellis:configure`

Ziel in `plugin/`: `skills/configure/SKILL.md`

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

Projektkonfiguration (`apptrellis.yaml`) anzeigen und ändern: einzelne Prozesselemente, Schutzbedarf oder Klasse. Bei jeder Änderung benennt der Befehl die Projektergebnisse, die der neuen Festschreibung nicht entsprechen, und legt dem Projektleiter das Nachziehen zur Entscheidung vor.

## Quellen

* Konzept: Grundsätze „Projektklassen“ (Tabelle der Prozesselemente), „Schutzbedarf“ (Untergrenzen, zwei Abweichungen nur als Ausnahme), „Projektkonfiguration“ (Änderung jederzeit, Entscheidung jetzt/später/bewusst nicht, Protokoll); Mindestregel 9.
* KI-Umsetzung: 3.3 (`configure`, letzter Absatz), 3.6 (Projektkonfiguration, `process-elements.yaml`, `DEC`/`EXC`, Wert `reduced`, Hook auf Schreibzugriff), 4, 5, 6; Entscheidung B-01.

## Auslöser und Voraussetzungen

* Auslöser: Befehl des Projektleiters, jederzeit; Folge-Befehl von `setup`, `status`, `sync`.
* Voraussetzung: `apptrellis.yaml` existiert (erzeugt durch `/apptrellis:setup`). Fehlt sie, melden und auf `setup` verweisen.
* Der Befehl ohne gewünschte Änderung zeigt die Projektkonfiguration nur an.

## Eingaben

* Start (KI-Umsetzung 3.3, letzter Absatz): `tools/brief.py start configure` (TOL-09) prüft Voraussetzungen (Zeilen `STOP`, `HINWEIS`) und gibt den Stand in Kurzform aus: Konfiguration mit vermerkten Fassungen, alle Prozesselemente mit Variante und Inhalt, Untergrenzen des Schutzbedarfs, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen; fehlende Voraussetzungen werden gemeldet, statt Annahmen zu treffen.
* Pflichtlektüre: die Leseliste aus der Ausgabe (Lesetabelle `rules/reading.yaml`: `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`; `docs/00-project/ways-of-working.md`, soweit Einträge vorhanden). Klassen, Schutzbedarfsstufen, Varianten H, T, E und Untergrenzen nennt `tools/brief.py elements`; `rules/process-elements.yaml` und `project_config.py show` liest der Befehl nicht zur Anzeige. `decisions.md` und `gaps-and-exceptions.md` nur bei Bedarf (Kurzfassung in der Ausgabe).
* Nachschlagen: Köpfe und Inhalte der Projektergebnisse, die von einem geänderten Prozesselement abhängen.
* Angaben des Projektleiters: welches Prozesselement, welcher Schutzbedarf, welche Klasse; Begründung der Abweichung.

## Ablauf

1. **Startschritte.** Start über `tools/brief.py` ausführen (Annahme A1: keine Eröffnung und kein Sitzungsziel).
2. **Anzeigen.** Projektkonfiguration als Tabelle: Prozesselement, Variante, Inhalt (Ausgabe von `tools/brief.py elements`); Abweichungen vom Standard der Klasse gekennzeichnet (mit `DEC`-ID); Schutzbedarf, Klasse, Fassungen (`synced`).
3. **Änderung erfragen.** Rückfrage mit Optionen: Prozesselement ändern, Schutzbedarf ändern, Klasse ändern, nichts ändern, eigene Antwort. Wird das Prozesselement nicht genannt, bietet der Befehl die Elemente an.
4. **Neue Festschreibung bestimmen.**
   * Prozesselement: Variante H, T oder E; für `design-mockups` zusätzlich `reduced` (nur Kernansichten und Baustein-Mockups; immer eine Abweichung).
   * Schutzbedarf: `low`, `normal`, `high`; der Befehl schlägt die Stufe vor, die dem Merkmal der Daten entspricht; die Entscheidung trifft der Projektleiter.
   * Klasse: ändert den Standard aller Prozesselemente; welche Abweichungen erhalten bleiben, wird erfragt (Annahme A2).
5. **Prüfen.**
   * Jede Abweichung vom Standard der Klasse braucht einen Vermerk mit `DEC`-ID.
   * Eine Variante unterhalb der Untergrenze des Schutzbedarfs (`normal`: Abnahme mindestens T; `high`: technischer Entwurf, unabhängige Prüfung, Tests und Abnahme mindestens E) ist nur als dokumentierte Ausnahme möglich: `EXC`-ID in `gaps-and-exceptions.md` (was, warum, wer, bis wann; Überprüfungsanlass).
   * Ebenso eine Schutzbedarfsstufe unterhalb des Merkmals der Daten (z.B. `low` trotz personenbezogener Daten), mit Überprüfungsanlass (z.B. weitere Nutzer, neue Datenarten, Go-live).
   * Ohne Vermerk bzw. Ausnahme wird die Änderung nicht geschrieben.
6. **Betroffene Projektergebnisse.** Alt- und Neufestschreibung vergleichen und listen, welche vorhandenen Ergebnisse der neuen Festschreibung nicht entsprechen (z.B. fehlende Abnahmekriterien bei Wechsel auf T, fehlende Prototyp-Phase, Umfang der Mockups, Prüfpflicht, Tests). Je Ergebnis: Pfad, Abweichung, nötige Arbeit.
7. **Entscheidung.** Dem Projektleiter wird zur Entscheidung vorgelegt (Rückfrage mit Optionen, je Gegenstand oder als Ganzes): nachziehen jetzt, später oder bewusst nicht.
8. **Schreiben.** Nach Bestätigung der neuen Festschreibung schreibt der Befehl `apptrellis.yaml` über `tools/project_config.py set` (einziger Schreibweg für diese Änderungen; der Hook auf Schreibzugriff lässt ihn zu) und zeigt das Ergebnis erneut als Tabelle (wieder über `brief.py elements`).
9. **Protokollieren.** Die Entscheidung steht in `decisions.md` (`DEC`; bei „später“ zusätzlich Eintrag in `gaps-and-exceptions.md`; bei Unterschreitung `EXC`). Jetzt: Nachziehen wird als Folgearbeit mit den passenden Befehlen angestoßen.
10. **Abschluss.** Folge-Befehle je mit Zweck, z.B. `/apptrellis:design`, `/apptrellis:idea`, `/apptrellis:approve`, `/apptrellis:status`.

Verzweigung nach Projektkonfiguration: Maßgeblich ist stets die Projektkonfiguration, nicht die Klasse; die Variante je Element bestimmt, was die übrigen Befehle verlangen.

## Ergebnisse

* `apptrellis.yaml` (neue Festschreibung; Abweichungen mit Vermerk).
* Einträge in `decisions.md` (`DEC`), `gaps-and-exceptions.md` (`EXC`, „später“).
* Liste der betroffenen Projektergebnisse mit Entscheidung (Ablage im Gespräch und in `decisions.md`; Annahme A3).
* Rückbericht an den Koordinator: geänderte Elemente, Ausnahmen, Entscheidung zum Nachziehen.

## Regeln und Grenzen

* Geltende Regeln: `rules/core-rules.md`, `rules/conversation.md`; Prozesselemente über `tools/brief.py elements` (Quelle `rules/process-elements.yaml`).
* Die Datei wird nur über `tools/project_config.py` geschrieben: `set` durch diesen Befehl, `init` durch `setup`, `mark-synced` durch `sync` (B-01). Inhaltlich ändert nur dieser Befehl die Konfiguration; Fachexperten schreiben sie nie.
* Keine Änderung ohne ausdrückliche Bestätigung des Projektleiters. Eine Klassenänderung ändert nicht automatisch die Abweichungen ohne Rückfrage.
* Der Befehl zieht Projektergebnisse nicht selbst nach; er legt die Entscheidung vor.
* Mindestregeln können durch die Konfiguration nicht abgeschwächt werden.

## Abnahme

* Ohne gewünschte Änderung bleibt die Datei unverändert; die Anzeige enthält Variante je Prozesselement und gekennzeichnete Abweichungen.
* Jede Abweichung vom Klassenstandard trägt eine `DEC`-ID; eine Variante unterhalb der Untergrenze des Schutzbedarfs eine `EXC`-ID; eine Schutzbedarfsstufe unterhalb des Merkmals eine `EXC`-ID mit Überprüfungsanlass.
* `design-mockups: reduced` wird nur als Abweichung mit `DEC`-ID geschrieben; kein anderes Element akzeptiert diesen Wert.
* Nach einer Änderung liegt eine Liste betroffener Projektergebnisse vor; die Entscheidung (jetzt, später, bewusst nicht) steht in `decisions.md`, „später“ zusätzlich in `gaps-and-exceptions.md`.
* Geschrieben wird erst nach ausdrücklicher Bestätigung.

## Annahmen und offene Punkte

* A1: Kein Phasen-Befehl, daher keine Eröffnung und kein Sitzungsziel.
* A2: Bei einer Klassenänderung werden bestehende Abweichungen einzeln bestätigt (behalten oder an den neuen Standard angleichen).
* A3: Die Liste der betroffenen Ergebnisse wird nicht als eigene Datei geführt.
* O1: Erledigt (B-01): Alle Schreibzugriffe laufen über `tools/project_config.py` (`init`, `set`, `mark-synced`); der Hook lässt genau diese Aufrufe zu.
* O2: Das Format von `process-elements.yaml` (Varianten, Untergrenzen) ist nicht festgelegt; Prüfung der Untergrenze setzt es voraus.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-01 (Schreibweg `project_config.py set`, O1 erledigt) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Anzeige der Konfiguration über `brief.py elements` statt `project_config.py show` und `process-elements.yaml` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
