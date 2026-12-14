---
status: approved
version: 1.0.1
date: 2026-12-14
---

# TOL-08 – `redact_image.py`: Text in Bildern unkenntlich machen

## Zweck

Macht in einem Screenshot den gesamten erkennbaren Text unkenntlich (lokale Texterkennung, vollflächige Schwärzung), damit das Modell nur das unkenntlich gemachte Bild sieht. Nur nötig, wenn das Regelwerk-Profil das Sehen echter Daten durch das Modell verbietet.

## Quellen

* Konzept: „Screenshots, Daten und Vorführungen im Gespräch“ (Screenshots: Verbietet ein Regelwerk, dass das Modell die echten Daten sieht, macht ein lokales Skript den Text im Bild unkenntlich); Mindestregel 7.
* KI-Umsetzung: 7.2 (Zeile „Screenshot, wenn das Regelwerk-Profil das Sehen echter Daten verbietet“: Texterkennung; erst das Ergebnis wird dem Modell gezeigt; Absatz zu eingefügten Screenshots); 3.7 (Regelwerk-Profil Ziffer 6); 3.1 (Zusatzpakete für Bilder); 9 Nr. 6 (Texterkennung: Auswahl und Trefferquote offen; Test); `spec/evolution.md` W-12.

## Auslöser und Voraussetzungen

* **Auslöser:** `/apptrellis:anonymize`, wenn das Regelwerk-Profil das Sehen echter Daten verbietet; durch den `anonymizer`. Das Original liegt in `raw/`, nie im Gespräch (`/apptrellis:setup` weist darauf hin).
* **Voraussetzungen:** Python ab 3.10; Zusatzpakete (Annahme): Pillow (Bildverarbeitung) und `pytesseract`; zusätzlich das Programm Tesseract mit den Sprachdaten `deu` und `eng` (kein Python-Paket). `setup` prüft Pakete und Programm. Fehlt etwas: Abbruch ohne Ausgabe, Hinweis auf `setup`.

## Eingaben

* Bild in `raw/` (PNG, JPEG, BMP, TIFF, WebP).
* Optionen: `--lang deu+eng`, `--padding 4` (Pixel, Vorgabe), `--extra-box x,y,w,h` (mehrfach; zusätzliche Schwärzung, die der Projektleiter vorgibt), `--out`, `--force`, `--no-verify`.

## Ablauf

**Aufruf**

```
python redact_image.py <Bild> [--lang deu+eng] [--padding 4] [--extra-box x,y,w,h]...
                       [--out <Zieldatei>] [--force] [--no-verify]
```

1. Pfade prüfen: Quelle unter `raw/`; Ausgabe unter `docs/01-functional/attachments/` (Vorgabe `<Name>-redacted.png`), nicht unter `raw/`. Sonst Exitcode 3.
2. Bild laden, in RGB umwandeln.
3. Texterkennung in mehreren Durchläufen mit unterschiedlicher Vorverarbeitung (Originalgröße, doppelte Größe, Graustufen, invertiert für dunkle Oberflächen); die Rechtecke aller Durchläufe werden vereinigt. Es zählt jedes erkannte Wort, unabhängig von der Konfidenz.
4. Jedes Rechteck um den Abstand erweitern und vollflächig mit einer Farbe füllen (kein Weichzeichnen, kein Verpixeln: beides kann lesbar bleiben). `--extra-box`-Rechtecke ebenso.
5. **Verifikation** (außer `--no-verify`): Texterkennung auf dem Ergebnis; sind noch Wörter mit mindestens drei Zeichen erkennbar, schwärzt das Werkzeug sie nach und wiederholt höchstens zweimal. Bleiben danach Wörter erkennbar: Warnung, Exitcode 1, Ausgabe wird dennoch geschrieben, aber mit dem Hinweis, das Bild dem Modell nicht zu zeigen.
6. Ergebnis als PNG schreiben, ohne Metadaten (EXIF, Textblöcke, Farbprofile mit Beschreibung).
7. Bericht ausgeben.

## Ergebnisse

* **Bild** unter `docs/01-functional/attachments/` (Anlage).
* **Bericht** (ohne erkannten Text): Zahl der geschwärzten Rechtecke je Durchlauf, geschwärzter Flächenanteil, Ergebnis der Verifikation, Hinweis: „Prüfe das Ergebnis selbst, bevor das Modell es sieht. Text, den die Erkennung nicht findet (z.B. sehr kleine, verzerrte oder stark verzierte Schrift, Grafiken mit Text), bleibt sichtbar.“
* **Exitcodes:** 0 Ergebnis erstellt, Verifikation ohne Rest; 1 Verifikation mit Rest oder keine Texte erkannt (Verdacht; Ausgabe nur mit `--force`); 2 Aufruf- oder Lesefehler; 3 Pfadregel verletzt; 4 Ausgabedatei existiert; 5 Abhängigkeit fehlt (Paket oder Tesseract).

## Regeln und Grenzen

* Das Werkzeug sichert nicht zu, dass sämtlicher Text unkenntlich ist. Die Trefferquote der Texterkennung ist offen (KI-Umsetzung 9 Nr. 6). Der Projektleiter sieht das Ergebnis, bevor es dem Modell gezeigt wird (Annahme, siehe unten). Erst danach liest der Fachexperte das Bild.
* Es werden alle erkannten Texte unkenntlich gemacht, nicht nur Personendaten; Bildinhalte ohne Text (Fotos, Grafiken, Gesichter, Barcodes, QR-Codes) bleiben unverändert.
* Das Bild wird nicht an Dienste außerhalb gesendet; die Texterkennung läuft lokal.
* Im Original bleiben die Rohdaten in `raw/`; das Werkzeug ändert nur die Kopie.
* Die Vorführung eines Altsystems fällt nicht unter dieses Werkzeug: Sie ist bei diesem Verbot nicht zulässig (KI-Umsetzung 7.2).

## Abnahme

Testbasis: eine Sammlung erfundener Referenz-Screenshots (Tabellen, Formulare, dunkle und helle Oberfläche, kleine und große Schrift, Umlaute), je mit Liste der enthaltenen Texte (Quelle für Referenztexte: erzeugte Bilder, keine echten Daten).

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Referenzbild hell mit Tabelle und Formular | Re-Erkennung auf dem Ergebnis findet keines der Referenzwörter ab drei Zeichen; Exitcode 0 |
| 2 | Dunkle Oberfläche (helle Schrift auf dunklem Grund) | wie 1 |
| 3 | Kleine Schrift (z.B. 8 Pixel Zeichenhöhe) | Ergebnis und Quote werden gemessen und im Testbericht festgehalten; Bestehensgrenze wird bei der Auswahl der Erkennung festgelegt (offener Punkt 6) |
| 4 | Umlaute und Sonderzeichen, Schrift verschiedener Größen | wie 1 |
| 5 | Ausgabedatei: keine Metadaten (EXIF, Textblöcke) | geprüft |
| 6 | Ausgabe zeigt keine Weichzeichnung oder Verpixelung, Rechtecke sind einfarbig | geprüft (Pixelwerte) |
| 7 | Bild ohne Text | keine Texte erkannt: Exitcode 1; keine Datei ohne `--force` |
| 8 | Bild mit erkanntem Rest nach Nachschwärzung | Exitcode 1, Warnung |
| 9 | `--extra-box` | zusätzliche Fläche geschwärzt |
| 10 | Quelle außerhalb `raw/` / Ausgabe in `raw/` | Exitcode 3 |
| 11 | Ausgabedatei existiert ohne `--force` | Exitcode 4 |
| 12 | Tesseract nicht installiert oder Pillow fehlt | Exitcode 5 mit Hinweis auf `setup` |
| 13 | Bericht und Konsole enthalten keinen erkannten Text | geprüft |
| 14 | Pfade mit Leerzeichen und Umlauten unter Windows | funktioniert |
| 15 | Großes Bild (z.B. 4K) | läuft in vertretbarer Zeit (Obergrenze beim Bau festlegen) |

## Annahmen und offene Punkte

* **Annahme (Texterkennung):** Tesseract (über `pytesseract`) als Engine, weil sie lokal läuft und deutsche Sprachdaten kennt. Die Quelle nennt nur „lokale Texterkennung“; Auswahl und Trefferquote sind offen (KI-Umsetzung 9 Nr. 6, W-12). Die Engine ist austauschbar zu halten (Funktion `detect_text_boxes`).
* **Annahme (Sichtprüfung):** Der Projektleiter prüft das Ergebnis, bevor das Modell es sieht. Die KI-Umsetzung 7.2 sagt, erst das Ergebnis werde dem Modell gezeigt; eine Sichtprüfung ist dort nicht vorgesehen, folgt aber aus der offenen Trefferquote.
* **Annahme:** Schwärzung aller erkannten Wörter, nicht nur von Personendaten, weil die Erkennung von Personendaten im Bild nicht zuverlässiger ist als die Texterkennung selbst.
* **Beim Bau ergänzt (3g):** Unter Windows sucht das Werkzeug Tesseract außer im Suchpfad in `%ProgramFiles%`, `%ProgramFiles(x86)%` und `%LOCALAPPDATA%\Programs` (Installation nur für den Nutzer), jeweils unter `Tesseract-OCR\`.
* **Annahme:** Zusatzpakete: Pillow und `pytesseract`; Programm Tesseract. Die KI-Umsetzung 3.1 nennt nur „Zusatzpakete für Bilder“.
* **Offen:** Bestehensgrenze für die Trefferquote und Referenzbilder (Test, offener Punkt 6); Verhalten bei Schrift in Grafiken, QR-Codes und Gesichtern.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-15 (Python ab 3.10) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Tesseract |
