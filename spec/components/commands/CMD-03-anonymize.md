---
status: approved
version: 1.2.1
date: 2026-12-16
---

# CMD-03 anonymize

Ziel in `plugin/`: `skills/anonymize/SKILL.md`. Aufruf: `/apptrellis:anonymize`.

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

Screenshots und Daten, die der Projektleiter in `raw/` abgelegt hat, werden so anonymisiert, dass nur Fassungen ohne echte Personendaten ins Repo gelangen. Der Befehl ist in allen Phasen nutzbar (Phase 1: Quellen der fachlichen Spezifikation; Phase 4: Testdaten für die Migration).

## Quellen

* Konzept: Phase 1 „Screenshots, Daten und Vorführungen im Gespräch“; Mindestregel 7; Phase 4 „Vorbereitung der Datenübernahme“.
* KI-Umsetzung: 3.3 (`anonymize`, letzter Absatz), 3.4 (`anonymizer`, `mockup-builder`), 3.1 (Zusatzpakete), 6 (Hook `raw/`), 7.2, 9 Nr. 6.

## Auslöser und Voraussetzungen

* Auslöser: Aufruf `/apptrellis:anonymize`, in der Regel auf Verweis aus `idea`, `setup` oder `migrate`, wenn der Projektleiter Daten oder Screenshots einbringen will.
* Voraussetzungen: Der Ordner `raw/` existiert und steht in `.gitignore`; mindestens eine Datei liegt dort; Zusatzpakete für Bilder und Excel-Dateien (Texterkennung u.a.) sind vorhanden. Fehlt etwas, meldet der Befehl es, statt zu raten: fehlende Datei (der Projektleiter legt sie ab), fehlendes Paket (Installation nur nach Rückfrage; Mindestregel 8), fehlender Eintrag in `.gitignore` (vor jeder Weiterarbeit beheben).
* Ohne Einordnung oder Projektkonfiguration verweist der Befehl auf `/apptrellis:setup`.

## Eingaben

* Pflichtlektüre: die Leseliste aus `tools/brief.py start anonymize` (TOL-09; Lesetabelle `rules/reading.yaml`): `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`; `rulebook-profile.md` (Punkt „darf das Modell echte Personendaten sehen?“), falls vorhanden. Vor dem ersten Auftrag an einen Fachexperten `rules/delegation.md`.
* Dateien in `raw/` (nur über die Skripte, siehe Ablauf).
* Angaben des Projektleiters: welche Dateien, wofür sie dienen (Spezifikation, Migration), Bestätigung der Zuordnung Spalte → Art des Ersatzwerts.
* Projektkonfiguration: wird gelesen; der Ablauf hängt nicht von der Variante ab.

## Ablauf

1. **Start.** Der Koordinator sucht einen Interpreter ab Python 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet; findet er keinen, bricht er ab und verweist auf `/apptrellis:setup`) und führt `tools/brief.py start anonymize` aus (TOL-09). Die Ausgabe nennt Voraussetzungen (Zeilen `STOP`, `HINWEIS`), den Stand des Projekts in Kurzform (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste; er liest die Dateien unter „LESEN“ vollständig, die weiteren Listen erst zu ihrem Anlass. Die Prüfung von PyYAML und der Zusatzpakete entfällt; `brief.py` meldet sie als `HINWEIS`. Die einzelnen Register und Regeldateien liest er darüber hinaus nur bei Bedarf. Zusätzlich prüft er die Programme der Anonymisierung (Hinweise in `tools/anonymize_data.py --help` und `tools/redact_image.py --help`; für Bilder das Tesseract-Programm, das `brief.py` nicht prüft) und fragt vor jeder Installation eines fehlenden Zusatzpakets nach. Fehlende Voraussetzungen meldet er, statt Annahmen zu treffen. Das Regelwerk-Profil (falls vorhanden) wertet er aus: Darf das Modell echte Personendaten sehen?
2. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze (Phase, Ziel: Anonymisierung, vorhandener Stand); Rückfrage nach dem Ziel, z.B. „Daten anonymisieren“, „Screenshots anonymisieren“, „alles aus `raw/`“. Der Befehl gehört in keine feste Phase; die Eröffnung nennt die aktuelle Phase des Projekts.
3. **Voraussetzungen prüfen** (siehe oben) und die Dateien in `raw/` auflisten (nur Namen und Art, nicht den Inhalt); Rückfrage mit Optionen, welche verarbeitet werden. Der Koordinator öffnet keine Originaldaten.
4. **Daten (CSV, Excel, Datenbankauszug).** `anonymizer` beauftragen:
   1. Ein Skript liest nur Spaltenköpfe und Datentypen; der Fachexperte sieht nur die Struktur, keine Werte.
   2. Er baut die Zuordnung Spalte → Art des Ersatzwerts (z.B. Name, Datum, Ort, Kennung) und legt sie dem Projektleiter zur Bestätigung vor.
   3. Er startet das lokale Skript: Die Werte werden durch synthetische ersetzt; Beziehungen bleiben erhalten (derselbe Wert erhält überall dasselbe Pseudonym).
   4. Das Ergebnis liegt unter `docs/01-functional/attachments/`; die Zuordnungstabelle der Pseudonyme bleibt in `raw/`; der `anonymizer` schreibt sie nur über das Skript (B-10).
5. **Screenshots.**
   * Regelfall (Regelwerk-Profil verbietet das Sehen echter Daten nicht, oder es gibt kein Regelwerk): `mockup-builder` beauftragen; er baut den Screenshot als schematisches Mockup mit erfundenen Daten nach und beschreibt ihn (Ablage unter `docs/01-functional/mockups/`); er rendert das Ergebnis im Browser und prüft es anhand eines Screenshots gegen den Auftrag. Das Original bleibt in `raw/`.
   * Verbietet das Regelwerk-Profil, dass das Modell echte Daten sieht: `anonymizer` startet ein lokales Skript, das den Text im Bild per Texterkennung unkenntlich macht; erst das Ergebnis wird dem Modell gezeigt und unter `docs/01-functional/attachments/` abgelegt. Der Koordinator öffnet das Original nie.
   * Screenshots, die im Gespräch eingefügt wurden, liegen dem Modell bereits vor; gilt das Verbot, weist der Koordinator darauf hin, Bilder nur über `raw/` einzugeben.
6. **Ergebnis prüfen.** Der Koordinator zeigt dem Projektleiter die Dateipfade der anonymisierten Fassungen (relativ zum Projektverzeichnis) und fragt nach Bestätigung, dass sie weiterverwendet werden dürfen. Es wird nur mit den anonymisierten Fassungen weitergearbeitet.
7. **Vermerk.** Je verarbeiteter Datei ein kurzer Eintrag in `intake-notes.md` (Art, Zweck, Ablageort der anonymisierten Fassung; keine Inhalte aus dem Original).
8. **Abschluss.** Folge-Befehle mit Zweck: `/apptrellis:idea` (Phase 1 fortsetzen), `/apptrellis:migrate` (Migrationsskript aus anonymisierten Daten, Phase 4), `/apptrellis:status`.

## Ergebnisse

| Datei | Status |
|---|---|
| `docs/01-functional/attachments/` | anonymisierte Daten und Bilder, je Datei mit Herkunftsangabe (ohne Inhalt des Originals) |
| `docs/01-functional/mockups/` | nachgebaute Screenshots (Regelfall) |
| `raw/` | Originale und Zuordnungstabelle der Pseudonyme; nie im Repo |
| `docs/01-functional/intake-notes.md` | Vermerke |

Rückbericht: Liste der verarbeiteten Dateien (Art, Ergebnisort), Hinweise.

## Regeln und Grenzen

* Mindestregel 7: Echte Personendaten gelangen nie ins Repo, in den Prototyp oder in Tests. Der Hook, der das Hinzufügen von Dateien aus `raw/` zu Git verhindert, ist die technische Absicherung; `raw/` bleibt in `.gitignore`.
* Bei Daten sieht das Modell nur die Struktur.
* Beziehungen der Pseudonyme bleiben über alle Dateien eines Laufs erhalten; die Zuordnungstabelle verlässt `raw/` nie und wird nur über das Skript geschrieben (B-10).
* Der Befehl führt nur lokale Skripte aus; Zusatzpakete werden nicht ohne Rückfrage installiert.
* Es gelten `rules/core-rules.md` und `rules/conversation.md`.

## Modellklasse und Werkzeuge

* Fachexperten: `anonymizer` (mittel), `mockup-builder` (mittel). Aufträge nach `rules/delegation.md`; der Auftrag führt als Pflichtlektüre nur Projektdateien auf.
* Werkzeuge (Plattformbegriffe): Datei lesen und schreiben (nicht in `raw/` lesen, außer Spaltenköpfe per Skript), Befehl ausführen (lokale Python-Skripte), Rückfrage mit Optionen, Fachexperten beauftragen, Browser (Rendern der Mockups).

## Abnahme

1. Vor dem ersten Schritt wird geprüft, dass `raw/` in `.gitignore` steht; fehlt der Eintrag, endet der Befehl mit einer Meldung.
2. Aus einer CSV-Datei in `raw/` entsteht unter `docs/01-functional/attachments/` eine Datei mit gleicher Spaltenstruktur und ohne Originalwerte; dieselben Originalwerte erhalten durchgehend dasselbe Pseudonym.
3. Die Zuordnungstabelle liegt ausschließlich in `raw/`.
4. Der `anonymizer` erhält und berichtet nur Spaltenköpfe und Datentypen, keine Werte.
5. Ein Screenshot wird im Regelfall als Mockup mit erfundenen Daten nachgebaut; das Original liegt nur in `raw/`.
6. Verbietet das Regelwerk-Profil das Sehen echter Daten, wird kein Original geöffnet; dem Modell wird nur das unkenntlich gemachte Bild gezeigt.
7. Fehlende Zusatzpakete werden gemeldet; es wird nichts ohne Rückfrage installiert.
8. Der Projektleiter bestätigt die Ergebnisse ausdrücklich, bevor mit ihnen weitergearbeitet wird; Dateipfade sind relativ zum Projektverzeichnis.
9. Ein Versuch, Dateien aus `raw/` zu Git hinzuzufügen, wird vom Hook verhindert.
10. Eröffnung, Frage nach dem Sitzungsziel und Folge-Befehle sind vorhanden.

## Annahmen und offene Punkte

* Annahme: Die Zuordnung Spalte → Art des Ersatzwerts wird dem Projektleiter zur Bestätigung vorgelegt; die Quellen nennen dies nicht ausdrücklich, folgt aber aus „konkret nachfragen statt Annahmen treffen“.
* Annahme: Die Bestätigung des Ergebnisses und die Vermerke in `intake-notes.md` sind Ergänzungen ohne Quelle; sie dienen der Nachvollziehbarkeit.
* Annahme: Nachgebaute Screenshots liegen unter `mockups/` (KI-Umsetzung 7.2: „attachments/ und mockups/“).
* Offen: Auswahl und Trefferquote der lokalen Texterkennung (KI-Umsetzung 9, Nr. 6).
* Offen: Format und Name der Anonymisierungsskripte (`tools/`); in der Spezifikation der Werkzeuge festzulegen.
* Offen: Wie das Ergebnis maschinell auf verbliebene Originalwerte geprüft wird, legen die Quellen nicht fest.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-10 (Pseudonymtabelle in `raw/` nur über das Skript) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Aufträge nach `rules/delegation.md` und `rules/agent-contract.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
