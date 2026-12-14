---
status: approved
version: 1.0.0
date: 2026-12-14
---

# TOL-03 – `set_status.py`: Status eines Dokuments setzen

## Zweck

Einziger vorgesehener Weg, den Status im Kopf eines Dokuments zu ändern, insbesondere auf `approved`. Der Hook HOK-02 lässt genau diesen Aufruf zu.

## Quellen

* KI-Umsetzung: 5 (Status; nur `/apptrellis:approve` setzt `submitted` (beim Zeigen der Freigabevorlage) und `approved` (nur nach ausdrücklicher Zustimmung des Projektleiters)); 3.3 (`approve`: „Freigabevorlage zeigen, Status setzen“); 6 (Hook auf Statusänderung).
* Konzept: Status und Versionierung der Dokumente.

## Auslöser und Voraussetzungen

* **Auslöser:** `/apptrellis:approve` (Status `submitted` beim Zeigen der Freigabevorlage, nach ausdrücklicher Zustimmung `approved`; auch für einzelne Dateien oder Gruppen, B-02, B-16); Befehle und Fachexperten, die ein Dokument nach einer Änderung auf `draft` zurücksetzen.
* **Voraussetzungen:** Python, nur Standardbibliothek; Dokument mit gültigem Kopf (TOL-02).

## Eingaben

* Dokumentpfad, Zielstatus.
* Aufrufoptionen.

## Ablauf

**Aufruf**

```
python set_status.py <Datei> <draft|submitted|approved> [--dry-run]
```

1. Kopf lesen (wie TOL-02). Fehlt er oder ist er ungültig: Abbruch, Exitcode 3.
2. Übergang prüfen: `draft` aus jedem Status; `submitted` aus `draft` (und aus `submitted`, ohne Änderung); `approved` nur aus `submitted`. Andere Übergänge (z.B. `draft` → `approved`) sind Fehler, Exitcode 1.
3. Nur die Zeile `status:` im Kopf ersetzen; Zeilenenden, BOM, Reihenfolge und übrige Zeilen bleiben unverändert. Atomar schreiben (in Zwischendatei schreiben, dann ersetzen).
4. Mit `--dry-run` nur ausgeben, was geändert würde.

## Ergebnisse

* Ausgabe: `<Datei>: <alt> -> <neu>`.
* **Exitcodes:** 0 geändert oder unverändert; 1 Übergang nicht zulässig; 2 Aufruf- oder Schreibfehler; 3 Kopf ungültig.
* Verändert nur diese eine Zeile; Version und Datum setzt das Werkzeug nicht (siehe Annahmen).

## Regeln und Grenzen

* Das Werkzeug prüft nicht, ob der Projektleiter zugestimmt hat. Dass `approved` erst nach seiner ausdrücklichen Zustimmung gesetzt wird, ist Sache des Befehls `/apptrellis:approve` (Prozess) und der Hooks (HOK-02, die jeden anderen Weg blockieren). Der Aufruf kann von jedem Agenten der Sitzung erfolgen; der Hook unterscheidet den Aufrufer nicht (Grenze, KI-Umsetzung 9 Nr. 1).
* Jede Freigabe ist ein eigener Commit (KI-Umsetzung 5); das Werkzeug committet nicht.

## Abnahme

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | `draft` → `submitted` | Zeile geändert, sonst Datei unverändert (Byte-Vergleich ohne diese Zeile) |
| 2 | `submitted` → `approved` | geändert |
| 3 | `draft` → `approved` | Exitcode 1, Datei unverändert |
| 4 | `approved` → `draft` | geändert |
| 5 | Datei mit CRLF und BOM | Zeilenenden und BOM bleiben |
| 6 | Kopf fehlt | Exitcode 3, Datei unverändert |
| 7 | Text im Dokument enthält `status: draft` weiter unten | nur die Kopfzeile ändert sich |
| 8 | `--dry-run` | keine Änderung an der Datei, Ausgabe nennt Übergang |
| 9 | Datei schreibgeschützt | Exitcode 2, Datei unverändert |
| 10 | Pfad mit Leerzeichen und Umlauten | funktioniert |

## Annahmen und offene Punkte

* **Erledigt (B-16):** `approve` setzt `submitted`, sobald die Freigabevorlage gezeigt wird, und nach Zustimmung `approved`. Die Übergangsregeln (`approved` nur aus `submitted`) sind Festlegung dieser Spezifikation.
* **Annahme (Werkzeug statt Freigabemarke):** siehe HOK-02.
* **Offen:** Ob beim Setzen auf `approved` auch Datum im Kopf aktualisiert wird; angenommen: nein, `version` und `date` pflegen die Fachexperten und der Koordinator beim Ändern des Dokuments.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-02, B-16 (`approve` setzt `submitted` und `approved`) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
