---
status: approved
version: 1.0.0
date: 2026-12-14
---

# TOL-04 – `project_config.py`: Projektkonfiguration lesen und schreiben

## Zweck

Liest `apptrellis.yaml` ohne Zusatzpaket (für Hooks und Befehle) und ist der einzige vorgesehene Weg, die Datei zu erzeugen oder zu ändern. Der Hook HOK-03 lässt genau diese Aufrufe zu.

## Quellen

* KI-Umsetzung: 3.6 (Aufbau von `apptrellis.yaml`; Vermerk mit `DEC`-ID bei Abweichung, `EXC`-ID unterhalb der Untergrenze, `reduced`; die Datei wird nur über `tools/project_config.py` geschrieben (Hook auf Schreibzugriff): `init` durch `setup`, `set` durch `configure`, `mark-synced` durch `sync`; B-01); 3.7 (`synced`); 3.1 (Hooks nur Standardbibliothek); 3.3 (`setup`, `configure`, `status`, `sync`).
* Konzept: Projektklassen, Schutzbedarf, Projektkonfiguration.

## Auslöser und Voraussetzungen

* **Auslöser:** `/apptrellis:setup` (`init`), `/apptrellis:configure` (`set`), `/apptrellis:sync` (`mark-synced`); lesend: alle Befehle, Hooks (`get`, `show`), `status`, `check`.
* **Voraussetzungen:** Python, nur Standardbibliothek. Projektwurzel: Verzeichnis mit `apptrellis.yaml`; bei `init` das angegebene Verzeichnis.

## Eingaben

* `apptrellis.yaml` (Format siehe KI-Umsetzung 3.6).
* Dateien für Verweisprüfung: `docs/00-project/decisions.md` (`DEC`), `docs/00-project/gaps-and-exceptions.md` (`EXC`).
* Aufrufoptionen.

## Ablauf

**Aufruf**

```
python project_config.py show  [--root R] [--format text|json]
python project_config.py get   <Schlüssel> [--root R]          # z.B. class, elements.prototype, synced.apptrellis
python project_config.py validate [--root R]
python project_config.py init  --class H|T|E --protection low|normal|high [--root R]
python project_config.py set   <Schlüssel> <Wert> [--dec DEC-nnn] [--exc EXC-nnn] [--root R]
python project_config.py mark-synced --apptrellis <Version> --rulebook <Fassung|none> [--root R]
```

**Gelesenes Format (Teilmenge von YAML, Standardbibliothek).** Zeilenweise: Zuordnungen mit zwei Leerzeichen Einrückung (höchstens zwei Ebenen), Werte als einfache Zeichenketten, Zahlen, Versionsnummern; Kommentare ab `#`. Andere Konstrukte (Listen, Verankerungen, mehrzeilige Werte) sind in dieser Datei nicht vorgesehen und führen zu Fehler `Format`.

**Unterbefehle**

1. `show`/`get`: Werte ausgeben. Für Hooks und Befehle: `class`, `protection`, `elements.<Name>`, `synced.apptrellis`, `synced.rulebook`. Ein Element mit Kommentar behält seinen Vermerk in der Ausgabe von `show` als Feld `note`.
2. `validate`: prüft Syntax und Werte: `class` ∈ {H,T,E}; `protection` ∈ {low,normal,high}; jedes Element ∈ {H,T,E}, `design-mockups` zusätzlich `reduced`; bekannte Elementnamen (Liste in 3.6: `rulebook`, `requirements`, `design-directions`, `technology-recommendation`, `technical-design`, `design-mockups`, `prototype`, `maturity-decision`, `independent-review`, `tests`, `acceptance`, `operations`); `synced` vorhanden. Abweichung vom Standard der Klasse ohne Vermerk mit `DEC`-ID ist Befund `NOTE_MISSING`; `design-mockups: reduced` ohne `DEC` ebenfalls. Die Prüfung der Untergrenzen je Schutzbedarf (`EXC`) braucht `rules/process-elements.yaml`, dessen Format nicht festgelegt ist (siehe Annahmen); bis dahin entfällt sie.
3. `init`: legt `apptrellis.yaml` aus Klasse und Schutzbedarf an: jedes Element auf die Variante der Klasse; `synced` mit leeren Werten. Abbruch, wenn die Datei existiert.
4. `set`: ändert genau einen Wert. `--dec` bzw. `--exc` ist Pflicht, wenn das Ergebnis vom Standard der Klasse abweicht (bzw. wenn `class` oder `protection` geändert wird und Abweichungen bestehen bleiben); die ID wird als Vermerk in einen Kommentar der Zeile geschrieben (`# abweichend, DEC-004`). Existiert die ID nicht in `decisions.md` bzw. `gaps-and-exceptions.md`, Abbruch. Kommentare und Reihenfolge der übrigen Zeilen bleiben erhalten. Atomar schreiben.
5. `mark-synced`: setzt `synced.apptrellis` und `synced.rulebook`.

## Ergebnisse

* Ausgabe auf der Standardausgabe; Änderungen schreiben nur `apptrellis.yaml`.
* **Exitcodes:** 0 Erfolg; 1 Prüfbefund bzw. unzulässige Änderung (fehlender Vermerk, unbekannter Wert, unbekannte `DEC`-ID); 2 Aufruf-, Lese- oder Schreibfehler; 3 Datei fehlt (bei lesenden Unterbefehlen), bzw. existiert bereits (`init`).

## Regeln und Grenzen

* Das Werkzeug prüft nicht, ob die Änderung vom Projektleiter entschieden wurde; das ist Sache von `/apptrellis:configure` (Vergleich mit dem Bestand, Vorlage zur Entscheidung). Hook HOK-03 sorgt dafür, dass keine Änderung an diesem Werkzeug vorbei erfolgt; er kann den aufrufenden Befehl nicht erkennen (Grenze, KI-Umsetzung 9 Nr. 1).
* Das Werkzeug listet nicht die betroffenen Projektergebnisse (Konzept: Änderung der Projektkonfiguration); das tut der Befehl.
* Der Lesepfad ist bewusst klein gehalten, weil Hooks nur die Standardbibliothek nutzen. Fachliche Auswertung (Variante je Element, Untergrenzen) liegt bei den Befehlen und `rules/process-elements.yaml`.

## Abnahme

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | `get class` bei Beispiel aus KI-Umsetzung 3.6 | `H` |
| 2 | `get elements.technical-design` (mit Kommentar) | `E`; `show --format json` enthält `note` mit `DEC-004` |
| 3 | `get synced.apptrellis` | `1.2.0` |
| 4 | Datei fehlt: `get class` | Exitcode 3 |
| 5 | Datei mit Liste oder mehrzeiligem Wert | Exitcode 2 (`Format`) |
| 6 | `init --class T --protection normal` | Datei mit allen Elementen `T`, `synced` leer; zweiter Aufruf Exitcode 3 |
| 7 | `set elements.prototype T` bei Klasse H ohne `--dec` | Exitcode 1, Datei unverändert |
| 8 | wie 7 mit `--dec DEC-004` (in `decisions.md` vorhanden) | Wert geändert, Kommentar `DEC-004` gesetzt |
| 9 | wie 8 mit nicht vorhandener ID | Exitcode 1 |
| 10 | `set elements.design-mockups reduced --dec DEC-009` | erlaubt, Vermerk gesetzt |
| 11 | `set elements.prototype X` | Exitcode 1 (unbekannter Wert) |
| 12 | `set elements.unbekannt H` | Exitcode 1 |
| 13 | Änderung der übrigen Zeilen und Kommentare nach `set` | byteweise unverändert |
| 14 | `validate`: Abweichung ohne Vermerk | `NOTE_MISSING`, Exitcode 1 |
| 15 | `mark-synced --apptrellis 1.3.0 --rulebook none` | beide Werte gesetzt |
| 16 | CRLF-Datei | Zeilenenden bleiben |

## Annahmen und offene Punkte

* **Erledigt (B-01):** Schreibende Zugriffe nur über dieses Werkzeug (Unterbefehle `init`, `set`, `mark-synced`); KI-Umsetzung 3.6 ist entsprechend formuliert.
* **Annahme:** Das Werkzeug liest und schreibt eine kleine YAML-Teilmenge selbst (kein PyYAML, damit Hooks ohne Zusatzpaket auskommen).
* **Offen:** Format von `rules/process-elements.yaml` (Regeldatei) und damit die Prüfung der Untergrenzen je Schutzbedarf (`EXC`) in `validate`/`set`.
* **Erledigt (A-01):** Autonomiestufen entfallen; es gibt kein Feld dafür in `apptrellis.yaml`.
* **Offen:** `DEC`-/`EXC`-Prüfung setzt voraus, dass die IDs im Dateikopf-Format von `decisions.md` und `gaps-and-exceptions.md` auffindbar sind (Vorlagen).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-01 (Autonomiestufe entfällt), B-01 (alleiniger Schreibweg) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
