---
status: approved
version: 1.3.1
date: 2026-12-16
---

# CMD-17 `/apptrellis:learn-promote`

Ziel in `plugin/`: `skills/learn-promote/SKILL.md`

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Ablauf](#ablauf)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Modellklasse und Werkzeuge](#modellklasse-und-werkzeuge)
9. [Abnahme](#abnahme)
10. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)
11. [Änderungsprotokoll](#änderungsprotokoll)

## Zweck

Das „Zurückführen“ des Lernens aus der Zusammenarbeit: Erkenntnisse zur Arbeitsweise mit Geltung „allgemein“ aus dem Projekt verallgemeinern (ohne Projektinhalte und Personendaten), dem Projektleiter zeigen und per Pull Request in den Eingang der Erkenntnisse des Plugin-Repos übernehmen. Im Projekt werden sie als übernommen gekennzeichnet.

## Quellen

* Konzept: „Lernen aus der Zusammenarbeit“ (Beobachten, Festhalten, Anwenden, Zurückführen, Konsolidieren); Mindestregel 7; Grundsatz Eigenständigkeit.
* KI-Umsetzung: 3.1 (`learnings/inbox/`), 3.2 (Regel „Arbeitsweise lernen“), 3.3 (`learn-promote`, letzter Absatz), 4 (`ways-of-working.md`), 5 (`LRN`-ID), 8 (GitHub CLI).
* Plattformbegriff „Pull Request anlegen“.

## Auslöser und Voraussetzungen

* Auslöser: Befehl des Projektleiters; Hinweis aus `/apptrellis:status` auf noch nicht übernommene allgemeine Erkenntnisse.
* Voraussetzungen: `docs/00-project/ways-of-working.md` mit bestätigten Erkenntnissen (`LRN`), mindestens eine mit Geltung „allgemein“, die nicht schon als übernommen gekennzeichnet ist; GitHub CLI und Zugriff auf das Plugin-Repo. Gibt es keine, melden und beenden.

## Eingaben

* Start (KI-Umsetzung 3.3, letzter Absatz): `tools/brief.py start learn-promote` (TOL-09) prüft Voraussetzungen (Zeilen `STOP`, `HINWEIS`) und gibt den Stand des Projekts in Kurzform aus (Konfiguration, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen); fehlende Voraussetzungen werden gemeldet, statt Annahmen zu treffen.
* Pflichtlektüre: die Leseliste aus der Ausgabe (Lesetabelle `rules/reading.yaml`: `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`), `ways-of-working.md` (immer vollständig). Weitere Register unter `docs/00-project/` nur bei Bedarf.
* Nachschlagen: Dokumente im Projekt, soweit zur Prüfung auf Projektbezug nötig (nur zum Erkennen, nicht zum Übernehmen); Eingang `learnings/inbox/` des Plugin-Repos zur Vermeidung von Dubletten.
* Angaben des Projektleiters: Auswahl der zu übernehmenden Erkenntnisse, Bestätigung der verallgemeinerten Fassung, Bestätigung zum Anlegen des Pull Requests.

## Ablauf

1. **Startschritte.** Start über `tools/brief.py` ausführen (Annahme A1: keine Eröffnung und kein Sitzungsziel).
2. **Kandidaten ermitteln.** Erkenntnisse mit Geltung „allgemein“ und ohne Kennzeichen „übernommen“ auflisten (`LRN`-ID, Anlass, Regel). Erkenntnisse mit Geltung „Projekt“ werden nicht angeboten. Rückfrage mit Optionen: alle, Auswahl, keine. **Fehler im Plugin** (KI-Umsetzung 3.8, „Rückweg aus der Nutzung“): Nennt der Projektleiter im Aufruf oder auf Rückfrage ein Fehlverhalten des Plugins, wird es als Kandidat aufgenommen (betroffener Befehl, Fachexperte, Hook oder betroffenes Werkzeug; erwartetes und tatsächliches Verhalten; Fassung des Plugins; Plattform). Verallgemeinern, Prüfen, Zeigen, Bestätigung und Pull Request gelten wie für eine Erkenntnis; die Kennzeichnung im Projekt entfällt.
3. **Verallgemeinern.** Je Erkenntnis eine Fassung bilden: Anlass und Regel ohne Projektinhalte, Namen, Personendaten, Organisationsangaben, Dateinamen des Projekts und ohne Zitate aus Projektdokumenten. Inhalt bleibt Anlass, Regel, Geltung; neutral und kurz. Im Zweifel auslassen.
4. **Prüfen.** Der Koordinator prüft jede Fassung auf Reste von Projektbezug und Personendaten (Mindestregel 7); der Befund wird benannt.
5. **Zeigen.** Dem Projektleiter wird jede verallgemeinerte Fassung mit der Original-`LRN` gegenübergestellt (Dateipfad relativ). Rückfrage mit Optionen je Erkenntnis: übernehmen, ändern, zurückhalten (eigene Antwort möglich).
6. **Arbeitskopie.** Arbeitskopie des Plugin-Repos beschaffen (Fork oder Klon außerhalb des Projektordners; Annahme A2). Die bestätigten Fassungen werden nach `plugin/learnings/inbox/` abgelegt (Dateiform: offener Punkt O1).
7. **Bestätigung.** Ausdrückliche Zustimmung zum Anlegen des Pull Requests (er sendet Inhalt nach außen).
8. **Pull Request anlegen.** Zweig, Commit, Pull Request mit den Erkenntnissen. Kein Merge. Ob Version und `plugin/CHANGELOG.md` zu ändern sind, ist offen (O2).
9. **Kennzeichnen.** Erst nach angelegtem Pull Request werden die Erkenntnisse in `ways-of-working.md` als übernommen gekennzeichnet (mit Verweis auf den Pull Request). Die Erkenntnisse gelten im Projekt unverändert weiter.
10. **Abschluss.** Folge-Befehle je mit Zweck: `/apptrellis:status`; `/apptrellis:learn-consolidate` (nur im Plugin-Repo, durch den Betreiber).

Rückfragen und Freigaben: Auswahl (2), Fassung (5), Anlegen des Pull Requests (7).

## Ergebnisse

* Pull Request im Plugin-Repo mit Dateien unter `plugin/learnings/inbox/`.
* `docs/00-project/ways-of-working.md`: Kennzeichnung „übernommen“.
* Rückbericht an den Koordinator: Zahl und IDs der übernommenen, geänderten und zurückgehaltenen Erkenntnisse, Adresse des Pull Requests.

## Regeln und Grenzen

* Geltende Regeln: `rules/core-rules.md` (Mindestregeln 6, 7), `rules/conversation.md`.
* Keine Projektinhalte, keine Personendaten, keine Organisationsnamen, keine Secrets in der Übernahme.
* Nichts ohne Zustimmung des Projektleiters nach außen; kein Merge. Die Entscheidung, ob eine Erkenntnis Regel wird, fällt nicht hier, sondern bei der Konsolidierung durch einen Menschen.
* Erkenntnisse mit Geltung „Projekt“ bleiben im Projekt. Die Erkenntnisse im Projekt gehen den Vorgaben des Plugins vor, nie den Mindestregeln.

## Modellklasse und Werkzeuge

Keine Fachexperten beauftragt (Verallgemeinern und Prüfen durch den Koordinator; Annahme A3). Werkzeuge: Datei lesen und schreiben, Befehl ausführen (Git, GitHub CLI), „Pull Request anlegen“, Rückfrage mit Optionen.

## Abnahme

* Es werden nur Erkenntnisse mit Geltung „allgemein“ und ohne Kennzeichen „übernommen“ angeboten.
* Die übernommenen Fassungen enthalten keine Projektinhalte, Namen oder Personendaten und wurden dem Projektleiter vor dem Anlegen des Pull Requests gezeigt.
* Der Pull Request ändert nur `plugin/learnings/inbox/`; er wird erst nach ausdrücklicher Zustimmung angelegt und nicht gemergt.
* Nach dem Pull Request sind die Erkenntnisse in `ways-of-working.md` als übernommen gekennzeichnet; vorher nicht.
* Ohne passende Erkenntnisse endet der Befehl mit einer Meldung ohne Änderung.

## Annahmen und offene Punkte

* A1: Kein Phasen-Befehl: keine Eröffnung und kein Sitzungsziel.
* A2: Der Projektleiter hat Schreibrechte oder arbeitet über einen Fork; Arbeitskopie liegt außerhalb des Projektordners.
* A3: Verallgemeinern und Prüfen übernimmt der Koordinator; ein eigener Fachexperte ist in 3.4 nicht vorgesehen.
* O1: Format der Dateien in `learnings/inbox/` (eine Datei je Erkenntnis, je Projekt oder je Pull Request) und Benennung sind festzulegen.
* O2: Ob der Eingang `learnings/inbox/` eine erhöhte Version und einen Eintrag in `plugin/CHANGELOG.md` verlangt (KI-Umsetzung 3.1: eine Version für alles; 3.8: Änderungsweg), ist nicht ausdrücklich gesagt. Annahme: nein, erst bei der Konsolidierung.
* O3: Format der Kennzeichnung „übernommen“ in `ways-of-working.md` ist festzulegen (Vorlage).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-04 (`plugin/CHANGELOG.md`) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`; `ways-of-working.md` weiterhin vollständig |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.3.0 | 2026-12-14 | DEC-002: überträgt auch Fehler im Plugin (Bestandteil, erwartetes und tatsächliches Verhalten, Fassung, Plattform) in den Eingang |
| 1.3.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
