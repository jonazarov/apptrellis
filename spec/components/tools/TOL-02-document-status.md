---
status: approved
version: 1.1.0
date: 2026-12-16
---

# TOL-02 – `document_status.py`: Kopfstatus und Pflichtdokumente

## Zweck

Liest Kopf und Kopfstatus eines Dokuments und bestimmt die Pflichtdokumente für einen Schreibzugriff auf Code. Freigegeben wird je Phasenschritt (TOL-11); der Kopfstatus gilt nur noch in bestehenden Projekten für Schritte ohne Eintrag im Freigabestand (Legacy). Dient TOL-11 (Stand `legacy`, Torprüfung ohne Eintrag), HOK-01, HOK-02 und TOL-10.

## Quellen

* KI-Umsetzung: 5 (Bestehende Projekte: Kopfstatus `status: draft | submitted | approved` gilt weiter, solange der Schritt keinen Eintrag hat; Kopf und Versionen); 6 (Hook „Kein Code ohne freigegebenen Entwurf“); 3.1 (Hooks nur Standardbibliothek); 9 Nr. 2; `spec/evolution.md` W-17.
* Konzept: Freigabestand und Versionierung.

## Auslöser und Voraussetzungen

* **Auslöser:** Aufruf durch TOL-11, TOL-10, HOK-01 und HOK-02 (als Python-Modul); Kommandozeile bei Bedarf.
* **Voraussetzungen:** Python ab 3.10, nur Standardbibliothek. Projektwurzel mit `apptrellis.yaml`.

## Eingaben

* Dokumentdateien (Markdown; für den Kopfstatus früherer Fassungen auch YAML und HTML), Dateinamen der Repo-Vorlage (KI-Umsetzung 4).
* Aufrufoptionen.

## Ablauf

**Aufruf**

```
python document_status.py status   <Datei>
python document_status.py list     [--root <Projektordner>] [--format text|json]
python document_status.py required <Pfad> [--root <Projektordner>]
python document_status.py gate     <Pfad> [--root <Projektordner>] [--format text|json]
```

**Kopf lesen.** Der Kopf ist ein Block am Dateianfang zwischen zwei Zeilen `---` (optional nach BOM; Zeilenenden LF oder CRLF). Gelesen werden die Schlüssel `status`, `version`, `date` (`Schlüssel: Wert`, ohne Anführungszeichen oder mit). Nur der erste Block am Dateianfang zählt; ein später im Text stehendes „status: approved“ zählt nicht. Gültige Statuswerte sind genau `draft`, `submitted`, `approved` (klein geschrieben). Ein Kopf ohne `status` ist zulässig und ergibt `none`. Fehlender Kopf, anderer Wert oder mehrfacher `status`-Schlüssel ergeben `invalid`.

**Kopfstatus früherer Fassungen** (Funktion `legacy_status`, für TOL-11): Markdown wie oben (nur gültige Werte); YAML: Kommentarzeilen am Dateianfang, Zeile `# status: <wert>`; HTML: erster Kommentar `<!-- … -->` am Dateianfang (nach optionalem `<!DOCTYPE …>`), Zeile `status: <wert>`. Sonst kein Kopfstatus.

**Unterbefehle**

1. `status`: gibt den Kopfstatus einer Datei aus (`draft`, `submitted`, `approved`, `none`, `invalid`, `missing`).
2. `list`: gibt für alle Dokumente unter `docs/` (Markdown mit Kopf) Pfad, Kopfstatus, Version, Datum aus.
3. `required`: gibt für einen Zielpfad unter `src/` oder `prototype/` die Pflichtdokumente aus. Regeln wie in HOK-01: immer `requirements.md`, `data-model.md`, `component-catalog.md`, `design-basis.md`, `security.md`; `access-model.md`, wenn `access-model.md` oder `config/permissions.yaml` existiert; für `src/` zusätzlich das Modul-Dokument, wenn der erste Ordner unter `src/` ein Modul ist (`docs/02-technical/modules/<ordner>.md` oder `config/modules/<ordner>.*` existiert).
4. `gate`: ruft `required` auf, liest je Dokument den Kopfstatus und gibt die Liste aus; die Entscheidung steht im Exitcode. Das ist nur die Legacy-Regel; maßgeblich für Code ist die Torprüfung in TOL-11 (`approval.py gate`).

## Ergebnisse

* Ausgabe auf der Standardausgabe (Text oder JSON; JSON: Liste mit `path`, `status`, `version`, `date`, `required`, `ok`).
* **Exitcodes:** `status`: 0 gültig oder `none` (Wert gedruckt), 3 `invalid` oder `missing`; `gate`: 0 alle Pflichtdokumente `approved`, 1 mindestens eines nicht; `required`/`list`: 0; bei allen: 2 für Aufruffehler (z.B. Datei nicht lesbar, Projektwurzel nicht auffindbar).
* Das Werkzeug schreibt nie.

## Regeln und Grenzen

* Es bewertet nur den Kopf, nicht den Inhalt; ob ein Dokument nach der Freigabe geändert wurde, erkennt TOL-11.
* Die Pflichtliste ist eine Konstante im Werkzeug (Annahme zu KI-Umsetzung 9 Nr. 2); sie wird nicht aus der Projektkonfiguration gebildet.
* Lesen im Modus „nicht verändern“: keine Sperren, kein Zwischenspeichern; jeder Aufruf liest neu.

## Abnahme

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Kopf mit `status: approved`, LF | `approved`, Exitcode 0 |
| 2 | Wie 1, mit CRLF und BOM | `approved` |
| 3 | `status: "approved"` (Anführungszeichen) | `approved` |
| 4 | `status: Approved`, `status: approved ` (nachgestelltes Leerzeichen), `status: freigegeben` | `Approved` und `freigegeben` sind `invalid`; mit nachgestelltem Leerzeichen `approved` |
| 5 | Datei ohne Kopf | `invalid` (`status`: Exitcode 3) |
| 6 | Kopf nicht am Dateianfang (Leerzeile oder Text davor) | `invalid` |
| 7 | Kopf `draft`, im Text eine Zeile `status: approved` | `draft` |
| 8 | Datei fehlt | `missing` |
| 9 | Zwei `status`-Zeilen im Kopf | `invalid` |
| 9a | Kopf mit `version`, ohne `status` | `none`, Exitcode 0 |
| 9b | `legacy_status` für Markdown, YAML mit `# status: draft`, HTML mit Kopfkommentar, Datei ohne Status | Wert bzw. keiner (geprüft in `tests/tools/test_approval.py`, Fall 17) |
| 10 | `required src/persons/list.py` mit `modules/persons.md` vorhanden | enthält die fünf Standarddokumente und das Modul-Dokument; kein `access-model.md`, wenn weder Datei noch `permissions.yaml` existiert |
| 11 | `required src/shared/x.py`, kein Modul `shared` | nur Standarddokumente |
| 12 | `required prototype/a.html` | Standarddokumente, kein Modul-Dokument |
| 13 | `required tests/a.py` | leere Liste |
| 14 | `gate` mit allen `approved` / eines `draft` / eines fehlend | Exitcode 0 / 1 / 1 |
| 15 | `list` mit gemischten Status | Tabelle in stabiler Reihenfolge |
| 16 | Pfade mit Leerzeichen und Umlauten | funktioniert |

## Annahmen und offene Punkte

* **Annahme:** Format des Kopfes wie in KI-Umsetzung 5 und in den Spezifikationen dieses Repos (`---`-Block mit `status`, `version`, `date`).
* **Annahme:** Pflichtliste und Modul-Zuordnung wie oben (KI-Umsetzung 9 Nr. 2 ist hier und in HOK-01 festgelegt).
* **Erledigt (W-17):** Dokumente anderer Formate tragen keinen Status mehr; ihr Freigabestand steht in `approvals.yaml` (TOL-11). Ein früherer Kopfstatus wird nur für den Stand `legacy` gelesen.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-15 (Python ab 3.10) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-16 | W-17: Kopf ohne `status` zulässig (`none`); Kopfstatus früherer Fassungen in YAML und HTML (`legacy_status`); Rolle als Legacy-Regel neben TOL-11; freigegeben durch den Projektleiter |
