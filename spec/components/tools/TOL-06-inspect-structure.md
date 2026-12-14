---
status: approved
version: 1.0.0
date: 2026-12-14
---

# TOL-06 – `inspect_structure.py`: Struktur von Daten auslesen

## Zweck

Liest aus CSV-, Excel- und Datenbankdateien nur die Struktur (Tabellen, Spaltenköpfe, Datentypen, Kennzahlen), niemals Werte. Der `anonymizer` stützt darauf die Zuordnung Spalte → Art des Ersatzwerts, ohne echte Daten zu sehen.

## Quellen

* Konzept: „Screenshots, Daten und Vorführungen im Gespräch“ (Daten: Der Fachexperte sieht nur die Struktur); Mindestregel 7.
* KI-Umsetzung: 7.2 (Zeile „Daten“: „liest nur Spaltenköpfe und Datentypen (per Skript)“); 3.1 (Zusatzpakete für Excel; `setup` prüft); 3.3 (`anonymize`); 3.4 (`anonymizer`).

## Auslöser und Voraussetzungen

* **Auslöser:** `/apptrellis:anonymize`, durch den `anonymizer`, bevor die Spaltenzuordnung entsteht; auch beim Vergleich von Quellstruktur und Zielstruktur (`migration-expert`) an anonymisierten Daten.
* **Voraussetzungen:** Python ab 3.10; die Eingabe liegt in `raw/`. Für Excel (`.xlsx`, `.xlsm`) das Zusatzpaket `openpyxl` (`setup` prüft es). CSV und SQLite (`.db`, `.sqlite`, `.sqlite3`) nur mit der Standardbibliothek.

## Eingaben

* Datei in `raw/` (Pfad als Argument).
* Optionen: `--delimiter`, `--encoding`, `--header-row` (Vorgabe 1), `--format json|text`.

## Ablauf

**Aufruf**

```
python inspect_structure.py <Datei> [--header-row N] [--delimiter ;] [--encoding utf-8] [--format json|text]
```

1. Dateityp aus der Endung bestimmen; unbekannte Endung: Exitcode 2.
2. Tabellen ermitteln: CSV eine Tabelle; Excel je Blatt; SQLite je Tabelle (ohne Systemtabellen). Trennzeichen und Zeichenkodierung bei CSV erkennen, soweit nicht angegeben; bei Unsicherheit melden.
3. Spaltenköpfe aus der Kopfzeile (Excel, CSV) bzw. dem Schema (SQLite) lesen.
4. Je Spalte aus den Daten **ohne Ausgabe von Werten** ableiten: Datentyp (`text`, `integer`, `decimal`, `date`, `datetime`, `boolean`, `empty`, `mixed`), bei Text die größte Länge, Anteil leerer Zellen in Prozent, ob alle Werte verschieden sind (`unique: true/false`), Zahl verschiedener Werte, Format von Datumsangaben (Muster, z.B. `TT.MM.JJJJ`), Hinweis `looks-like: email|phone|iban|postal-code|name` aus dem Format (Muster, kein Wert).
5. Zwischen Tabellen (und Spalten derselben Datei) Kandidaten für Beziehungen ermitteln: Spaltenpaare mit überlappenden Wertemengen; ausgegeben wird nur die Überlappung als Anteil (Prozent), nie ein Wert.
6. Ausgabe auf der Standardausgabe.

## Ergebnisse

* **JSON** (Standard): `tables[]` mit `name`, `rows` (Anzahl), `columns[]` (`name`, `type`, `max-length`, `empty-percent`, `unique`, `distinct`, `format`, `looks-like`) und `relations[]` (`from`, `to`, `overlap-percent`).
* **Text:** gleiche Angaben als Tabelle.
* **Exitcodes:** 0 Erfolg; 2 Aufruf- oder Lesefehler (unbekannter Typ, Datei fehlt, Zusatzpaket fehlt: Hinweis auf `setup`); 3 Datei liegt nicht unter `raw/`.
* Das Werkzeug schreibt keine Dateien.

## Regeln und Grenzen

* **Keine Werte in der Ausgabe.** Weder Beispielwerte noch Wertelisten, auch nicht für Spalten mit wenigen verschiedenen Werten (Statusfelder). Die Zahl verschiedener Werte ist zulässig; welche Werte es sind, erfährt der Fachexperte nicht. Ob eine Spalte Werte behalten darf, legt der Projektleiter fest (siehe TOL-07).
* Spaltenköpfe werden ausgegeben, wie sie sind. Enthält ein Kopf selbst Personendaten (z.B. wenn die erste Zeile keine Kopfzeile ist), kann das Werkzeug das nicht erkennen; Option `--header-row` und Hinweis `looks-like` auf Kopfzeilen mit Formaten wie E-Mail-Adresse oder Telefonnummer (Warnung, Ausgabe der Köpfe wird dann unterdrückt, Exitcode 1).
* Die Eingabe muss unter `raw/` liegen.
* Die Quelle schreibt keine Prüfung der Dateien auf Metadaten (Autor, Kommentare) vor; die Ausgabe enthält keine solchen.

## Abnahme

Fixtures: erfundene CSV, Excel mit zwei Blättern, SQLite mit zwei Tabellen und Fremdschlüssel.

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | CSV mit Spalten Name, E-Mail, Geburtsdatum, Betrag | Ausgabe nennt vier Spalten mit Typen `text`, `text` (`looks-like: email`), `date` (Format), `decimal`; kein Wert aus der Datei kommt in der Ausgabe vor |
| 2 | Ausgabe nach den erfundenen Werten der Fixture durchsuchen (alle Zellwerte ab drei Zeichen) | keine Fundstelle |
| 3 | Spalte mit drei verschiedenen Werten (Status) | `distinct: 3`, keine Werteliste |
| 4 | Spalte mit nur leeren Zellen | `empty`, 100 % |
| 5 | Gemischte Typen in einer Spalte | `mixed` |
| 6 | Excel mit zwei Blättern | zwei Tabellen; ohne `openpyxl`: Exitcode 2 mit Hinweis |
| 7 | SQLite mit Fremdschlüsselspalte | `relations` enthält das Spaltenpaar mit Überlappung |
| 8 | CSV mit Semikolon und Windows-Kodierung | richtig erkannt |
| 9 | Erste Zeile enthält E-Mail-Adressen (keine Kopfzeile) | Warnung, Köpfe nicht ausgegeben, Exitcode 1 |
| 10 | Datei außerhalb `raw/` | Exitcode 3 |
| 11 | Sehr große CSV (z.B. eine Million Zeilen) | läuft zeilenweise ohne die Datei vollständig im Speicher zu halten |
| 12 | Unbekannte Endung | Exitcode 2 |

## Annahmen und offene Punkte

* **Annahme:** Ausgabeumfang (Typen, Kennzahlen, Beziehungsüberlappung) wie oben; die Quelle nennt nur „Spaltenköpfe und Datentypen“. Kennzahlen und Überlappungen sind Zusatz, der dem `migration-expert` bzw. der Zuordnung dient; wer sie ablehnt, kann sie weglassen (Eingriff nur an dieser Spezifikation).
* **Annahme:** Unterstützt werden CSV, Excel und SQLite. „Datenbankauszug“ (Konzept, KI-Umsetzung) wird als eines dieser Formate gedeutet; SQL-Dumps und andere Datenbanksysteme sind offen (Projektleiter exportiert sie als CSV je Tabelle).
* **Offen:** Format der Kopfzeile bei Excel mit Titelzeilen oder mehreren Kopfebenen: nur über `--header-row`.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-15 (Python ab 3.10) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
