---
status: approved
version: 1.0.0
date: 2026-12-14
---

# TOL-07 – `anonymize_data.py`: Daten anonymisieren

## Zweck

Ersetzt in CSV-, Excel- und Datenbankdateien aus `raw/` die Werte durch erfundene, behält dabei die Beziehungen (derselbe Wert erhält überall dasselbe Pseudonym) und legt nur die anonymisierte Fassung im Repo ab. Die Pseudonymtabelle bleibt in `raw/`.

## Quellen

* Konzept: „Screenshots, Daten und Vorführungen im Gespräch“ (Daten: lokales Skript ersetzt Werte durch synthetische und erhält die Beziehungen; Fachexperte sieht nur die Struktur; ins Repo gelangen nur anonymisierte Fassungen); Mindestregel 7; Phase 4 (Datenübernahme: Vergleich anhand anonymisierter Daten).
* KI-Umsetzung: 7.2 (Zeile „Daten“; „Ins Repo gelangen nur die Fassungen unter `docs/01-functional/attachments/`… Die Zuordnungstabelle der Pseudonyme bleibt in `raw/`.“); 3.1 (Zusatzpakete für Excel; `setup` prüft); 3.3 (`anonymize`); 3.4 (`anonymizer`).

## Auslöser und Voraussetzungen

* **Auslöser:** `/apptrellis:anonymize`; der `anonymizer` startet es, nachdem die Spaltenzuordnung (TOL-06) vorliegt. Der Projektleiter kann es selbst ausführen.
* **Voraussetzungen:** Python ab 3.10; Eingabedatei in `raw/`; Spaltenzuordnung vorhanden; für Excel `openpyxl` (Zusatzpaket, `setup` prüft). CSV und SQLite mit der Standardbibliothek. Fehlt eine Voraussetzung: Abbruch ohne Ausgabe.

## Eingaben

* **Quelldatei** in `raw/`.
* **Spaltenzuordnung** (Datei, JSON): je Tabelle (bzw. Blatt) und Spalte die Art des Ersatzwerts. Sie enthält nur Namen aus der Struktur, keine Werte, und darf unter `docs/01-functional/attachments/<name>.mapping.json` liegen.
* **Pseudonymtabelle** in `raw/` (Standard `raw/pseudonyms.json`): Original → Pseudonym je Art; wird beim ersten Lauf angelegt und bei jedem weiteren Lauf erweitert, damit Beziehungen auch über Dateien und Läufe hinweg erhalten bleiben.
* Optionen.

**Arten des Ersatzwerts** (Annahme): `first-name`, `last-name`, `full-name`, `email`, `phone`, `street`, `postal-code`, `city`, `iban`, `date-of-birth`, `id` (Schlüssel: gleiches Original → gleiche erfundene Kennung), `number`, `free-text` (Ersatz durch Fülltext ähnlicher Länge), `keep` (Wert bleibt, vom Projektleiter als unkritisch bestätigt, z.B. Status), `drop` (Spalte entfällt).

## Ablauf

**Aufruf**

```
python anonymize_data.py <Quelldatei> --mapping <Spaltenzuordnung> [--out <Zieldatei>]
                         [--pseudonyms raw/pseudonyms.json] [--force] [--dry-run]
```

1. Pfade prüfen: Quelle und Pseudonymtabelle liegen unter `raw/`; die Ausgabe liegt unter `docs/01-functional/attachments/` (Vorgabe `<Name>-anon.<Endung>`) und nicht unter `raw/`. Sonst Abbruch (Exitcode 3).
2. Spaltenzuordnung gegen die Struktur prüfen: Jede Spalte der Quelle muss eine Art haben. Eine Spalte ohne Eintrag ist ein Abbruch (Exitcode 1), nie ein stillschweigendes „bleibt“.
3. Pseudonymtabelle laden (oder anlegen).
4. Datei zeilenweise lesen; je Zelle nach Art ersetzen:
   * Vergleichsschlüssel: Leerraum am Rand entfernen, Unicode normalisieren; bei `email`, `first-name`, `last-name`, `full-name`, `city`, `street` ohne Beachtung der Groß-/Kleinschreibung; bei `id` und `iban` genau.
   * Bekanntes Original: bekanntes Pseudonym. Neues Original: neuen erfundenen Wert aus den eingebauten Wörterlisten bzw. Mustern erzeugen (plausibles Format der Art, z.B. E-Mail-Adresse mit der reservierten Domäne `example.invalid`), der weder dem Original noch einem bereits vergebenen Pseudonym gleicht; bei erschöpfter Liste Zähler anhängen.
   * Leere Zellen bleiben leer.
   * `date-of-birth`: erfundenes Datum im selben Format; Alter ändert sich nicht über die Zielgruppe hinaus (Annahme: Jahr ±2, Tag und Monat erfunden); `number`: Wert mit gleicher Stellenzahl erfunden, es sei denn die Spalte wird mit `keep` markiert.
   * Zellen mit Formeln (Excel): Formel entfernen, Ergebnis nach der Art des Wertes ersetzen oder leeren.
5. Ausgabe im Format der Quelle schreiben. Excel: neue Arbeitsmappe aus den ersetzten Werten, ohne Metadaten der Quelle (Autor, Kommentare, Dokumenteigenschaften, versteckte Blätter, Namen). SQLite: neue Datenbank mit demselben Schema, Fremdschlüssel bleiben konsistent, weil gleiche Originale dieselben Pseudonyme erhalten. CSV: gleiches Trennzeichen und gleiche Kodierung.
6. **Selbstprüfung** (immer, außer `--dry-run` ohne Ausgabe): jede Zelle der Ausgabe und jede Zeichenkette ab drei Zeichen aus der Pseudonymtabelle (Schlüsselseite) gegen die Ausgabe suchen; Fund: Ausgabe löschen, Abbruch (Exitcode 1).
7. Pseudonymtabelle speichern (nach erfolgreicher Selbstprüfung); Bericht ausgeben.

## Ergebnisse

* **Anonymisierte Datei** unter `docs/01-functional/attachments/` (Status: Anlage, kein Dokumentkopf).
* **Pseudonymtabelle** `raw/pseudonyms.json` (bleibt in `raw/`, nie im Repo; HOK-05 schützt davor).
* **Bericht** auf der Standardausgabe, ohne Werte: je Tabelle und Spalte Art, Zahl ersetzter, leerer, entfallener Zellen; Zahl neuer Pseudonyme; Ergebnis der Selbstprüfung.
* **Exitcodes:** 0 Erfolg; 1 Abbruch wegen unvollständiger Spaltenzuordnung oder Selbstprüfung gefunden; 2 Aufruf- oder Lesefehler (u.a. Zusatzpaket fehlt, Hinweis auf `setup`); 3 Pfadregel verletzt; 4 Ausgabedatei existiert (ohne `--force`).

## Regeln und Grenzen

* Der Fachexperte (`anonymizer`) sieht weder die Quelle noch die Pseudonymtabelle noch die Berichte mit Werten; er sieht die Struktur (TOL-06) und den wertfreien Bericht dieses Werkzeugs.
* Das Werkzeug erkennt nicht, ob eine Spalte, der der Projektleiter `keep` zugewiesen hat, Personendaten enthält. Die Verantwortung dafür liegt beim Projektleiter.
* Es erkennt nicht, ob in Freitext-Spalten Personendaten stehen: Freitext ist `free-text` (vollständig ersetzt) oder `drop`; eine Art, die Namen innerhalb von Freitext sucht und ersetzt, gibt es nicht.
* Auch anonymisierte Daten können über seltene Wertekombinationen (z.B. Geburtsdatum, Wohnort, Beruf zusammen) auf Personen zurückführbar sein; das Werkzeug prüft das nicht.
* Ob zwei Spalten verschiedener Arten (z.B. `full-name` und `first-name` + `last-name`) widerspruchsfrei zueinander passen, ist nicht zugesichert.
* Die Pseudonymtabelle enthält Originale im Klartext; sie bleibt lokal, wird nicht gesichert außerhalb von `raw/`, nicht in Chat oder Log ausgegeben.
* Läuft lokal; keine Netzwerkzugriffe.

## Abnahme

Fixtures: erfundene CSV mit Personen, Bestellungen (Fremdschlüssel auf Person), Excel mit zwei Blättern, SQLite mit Fremdschlüssel.

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | CSV anonymisieren | Ausgabe unter `attachments/`; Selbstprüfung bestanden; Zeilenzahl gleich |
| 2 | Dieselbe Person in zwei Zeilen | gleiches Pseudonym |
| 3 | Dieselbe Person in zwei Dateien (zwei Läufe) | gleiches Pseudonym durch Pseudonymtabelle |
| 4 | Zwei verschiedene Personen | verschiedene Pseudonyme |
| 5 | Bestellungen verweisen per Schlüssel auf Person (`id`) | Beziehung bleibt: gleiche Kennung in beiden Tabellen |
| 6 | Schreibweise `Anna@Beispiel.de` und `anna@beispiel.de` | gleiches Pseudonym |
| 7 | Kein Originalwert (ab drei Zeichen) kommt in der Ausgabe vor | Selbstprüfung bestanden; absichtlich in Ausgabe eingeführtes Original: Abbruch, Exitcode 1, Ausgabe gelöscht |
| 8 | Spalte ohne Eintrag in der Spaltenzuordnung | Exitcode 1, keine Ausgabe |
| 9 | Spalte mit `drop` | Spalte fehlt in der Ausgabe |
| 10 | Spalte mit `keep` | Werte unverändert |
| 11 | Excel: Ausgabe enthält keine Autoren-, Kommentar- oder Eigenschaftsdaten der Quelle, keine Formeln | geprüft; Blätter erhalten Namen |
| 12 | SQLite: Schema gleich, Fremdschlüsselprüfung der Ausgabe fehlerfrei | bestanden |
| 13 | Quelle außerhalb `raw/` / Ausgabe in `raw/` / Pseudonymtabelle außerhalb `raw/` | Exitcode 3 |
| 14 | Ausgabedatei existiert, ohne `--force` | Exitcode 4 |
| 15 | Bericht und Ausgabe der Konsole enthalten keinen Wert aus Quelle oder Pseudonymtabelle | geprüft |
| 16 | Pseudonym gleicht Originalwert einer anderen Zeile | wird vermieden |
| 17 | Zeichen mit Umlauten, Sonderzeichen, Kodierung der CSV | bleibt erhalten |
| 18 | Leere Zellen | bleiben leer |
| 19 | `--dry-run` | schreibt nichts, auch nicht die Pseudonymtabelle; Bericht |
| 20 | `openpyxl` fehlt bei Excel | Exitcode 2 |

## Annahmen und offene Punkte

* **Annahme:** Spaltenzuordnung als JSON mit den Arten wie oben, Pseudonymtabelle als JSON in `raw/`; die Quellen nennen „Zuordnung Spalte → Art des Ersatzwerts“ und „Zuordnungstabelle der Pseudonyme“, nicht Format, Ablage der Spaltenzuordnung oder die Menge der Arten. Zur Unterscheidung heißen sie hier Spaltenzuordnung und Pseudonymtabelle.
* **Annahme:** Datenbankauszug = SQLite oder CSV je Tabelle (siehe TOL-06).
* **Annahme:** Wörterlisten für Namen und Orte sind klein, deutschsprachig, erfunden und im Werkzeug enthalten; die Länge der Listen ist beim Bau festzulegen.
* **Annahme:** Bei `date-of-birth` und `number` gelten die Regeln aus Ablauf Ziffer 4; sie sind ein Vorschlag.
* **Offen:** Anonymisierung von Namen im Freitext.
* **Offen:** Ob die Spaltenzuordnung als Anlage im Repo bleibt (nur Struktur, ohne Werte) oder in `raw/`; angenommen: im Repo.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-15 (Python ab 3.10) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
