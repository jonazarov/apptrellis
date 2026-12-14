---
status: approved
version: 1.0.0
date: 2026-12-14
---

# TOL-01 – `check_config.py`: Konfiguration gegen Baustein-Katalog und Rechtemodell

## Zweck

Prüft maschinell, dass die Modul-Konfiguration (`config/modules/`) nur Bausteine und Einstellungen nutzt, die der Baustein-Katalog (`config/components/`) kennt, und dass jede Ansicht und jede Aktion auf eine Regel in `config/permissions.yaml` verweist. Die Prüfung läuft rekursiv über alle Ebenen der Konfiguration.

## Quellen

* Konzept: Phase 2, „Baustein-Katalog: Einheitlichkeit durch Bauweise“ (erste Prüfung: Konfiguration der Module maschinell gegen den Katalog, über alle Ebenen) und „Rechtemodell“ (erste Prüfung: Verweis jeder Ansicht und Aktion auf eine Regel; jede genannte Rolle, Operation und jeder Sichtbarkeitsbereich ist definiert).
* KI-Umsetzung: 6 (Zeilen „Konfiguration entspricht dem Baustein-Katalog“ und „Rechte nur über das Rechtemodell“); 3.3 (`design`, `build`); 5 (Rechtemodell); 3.9 (plattformunabhängig); 9 Nr. 10 und 11.
* Ad-hoc-Prüfungen übersehen leicht verschachtelte Schlüssel; das Werkzeug muss jede Ebene prüfen und belegen, dass es sie geprüft hat.

## Auslöser und Voraussetzungen

* **Auslöser:** Aufruf durch `/apptrellis:design` (laufend und vor jeder Freigabe des Entwurfs; auch schon in Phase 3 bei einem Prototyp, der Konfiguration nutzt) und `/apptrellis:build`; durch den `drift-checker` auf Wunsch; durch den Projektleiter von Hand.
* **Voraussetzungen:** Python ab 3.10; Zusatzpaket PyYAML (Werkzeuge außerhalb der Hooks dürfen Zusatzpakete nutzen, B-15; `setup` prüft es). Unter `config/components/` liegt je Baustein eine Definition; `config/modules/` enthält mindestens eine Modul-Datei; `config/permissions.yaml` ist vorhanden.
* **Fehlt etwas:** Fehlt `config/components/` oder enthält es keine Definition, ist das ein Aufrufproblem (Exitcode 2), kein „bestanden“. Fehlt `config/permissions.yaml`, wird nur die Katalogprüfung ausgeführt und die Rechteprüfung mit einem Hinweis übersprungen, sofern `--only catalog` nicht ohnehin gilt; bei Anwendungen mit mehr als einer fachlichen Rolle ist das ein Befund des Aufrufers (Exitcode 2 bei `--require-rights`). Bei nur einer fachlichen Rolle gibt es kein Rechtemodell (`access-model.md` und `permissions.yaml` sind bedingt, B-14); die Rechteprüfung entfällt dann mit Hinweis.

## Eingaben

* `config/components/*.yaml`: Definition je Baustein, die als Schema dient (Format siehe unten, Annahme).
* `config/modules/**/*.yaml`: Konfiguration je Modul (und `.yml`).
* `config/permissions.yaml`: Rechtemodell in maschinenlesbarer Form (Format siehe unten, Annahme).
* Aufrufoptionen (siehe Ablauf).

**Format der Baustein-Definition (Annahme, schließt KI-Umsetzung 9 Nr. 10)**

Eine Datei je Baustein, mit Wurzelschlüsseln `component` (Name), `settings` (Schema der Einstellungen) und optional `variants` (Namen). Ein Schema-Knoten hat `type` und je nach Typ weitere Schlüssel:

| `type` | Bedeutung | weitere Schlüssel |
|---|---|---|
| `string`, `number`, `bool` | einfacher Wert | `required` |
| `enum` | einer aus einer Liste | `values` |
| `list` | Liste | `items` (Schema-Knoten jedes Elements), `min`, `max` |
| `map` | Zuordnung mit festen Schlüsseln | `keys` (Schlüssel → Schema-Knoten), `required` je Schlüssel |
| `map-of` | Zuordnung mit beliebigen Schlüsseln | `values` (Schema-Knoten der Werte) |
| `component` | eingebetteter Baustein | `allowed` (Liste zulässiger Bausteine); der Wert trägt `use: <Baustein>` und dessen Einstellungen |
| `rule` | Verweis auf eine Regel in `permissions.yaml` | – |

Jeder Schema-Knoten darf `requires-rule: true` tragen; dann muss der Konfigurationswert dieses Knotens (eine Zuordnung) den Schlüssel `rule` mit einer oder mehreren Regel-IDs haben. Ein Schlüssel, ein Typ oder ein Baustein, der im Schema nicht steht, ist unbekannt. Es gibt keinen Typ „beliebig“.

**Format der Modul-Datei (Annahme)**

Wurzelschlüssel `module` (Name) und `views` (Liste der Ansichten und Dialoge); jede Ansicht hat `id`, `use` (Baustein), `rule` und `settings` nach dem Schema des Bausteins. Aktionen stehen als Schema-Knoten mit `requires-rule: true` innerhalb der Bausteine (z.B. Zeilenaktionen einer Tabelle, Schaltflächen eines Formulars).

**Format von `config/permissions.yaml` (Annahme, schließt KI-Umsetzung 9 Nr. 11 für dieses Werkzeug)**

Wurzelschlüssel: `roles` (Liste technischer Rollen; die Berechtigungsmatrix gilt je technischer Rolle, B-13), `operations` (Liste), `scopes` (Sichtbarkeitsbereiche, Name → Beschreibung), optional `objects` (Liste), `rules` (Regel-ID → `{role, operation, object, scope}`; `role` und `scope` dürfen Listen sein). Die Zugriffsschicht und die Tests lesen dieselbe Datei; ihr Format über das hier Geprüfte hinaus legt die Spezifikation des Rechtemodells fest.

## Ablauf

**Aufruf**

```
python check_config.py [--root <Projektordner>] [--only catalog|rights]
                       [--format text|json] [--require-rights] [--strict]
```

* `--root`: Projektwurzel; Vorgabe Arbeitsverzeichnis.
* `--only`: nur Katalogprüfung oder nur Rechteprüfung.
* `--format json`: maschinenlesbarer Bericht für Fachexperten.
* `--require-rights`: fehlende `permissions.yaml` ist Fehler (Exitcode 2).
* `--strict`: Warnungen wie Befunde behandeln.

**Schritte**

1. **Laden.** Dateien mit PyYAML lesen, mit eigenem Lader, der doppelte Schlüssel in einer Zuordnung als Fehler meldet und Zeilennummern je Knoten merkt. Ungültiges YAML ist Befund `YAML_ERROR` (Datei, Zeile), kein Abbruch der übrigen Dateien.
2. **Schema prüfen.** Jede Baustein-Definition auf Wohlgeformtheit prüfen (bekannter `type`, `keys`/`items` vorhanden, `allowed` verweist auf vorhandene Bausteine). Fehler: `SCHEMA_ERROR`.
3. **Katalogprüfung.** Jede Modul-Datei vollständig durchlaufen. Das Werkzeug geht **jeden Knoten** an, nicht nur bekannte Schlüssel: für jede Zuordnung jeden Schlüssel, für jede Liste jedes Element, für jeden eingebetteten Baustein sein Schema, bis zu den Blättern, ohne Tiefenbegrenzung. Befunde:
   * `UNKNOWN_COMPONENT`: `use` nennt einen Baustein ohne Definition, oder einen nicht zugelassenen Baustein an dieser Stelle;
   * `UNKNOWN_KEY`: Schlüssel steht im Schema des Knotens nicht (auf jeder Ebene);
   * `MISSING_REQUIRED`: ein erforderlicher Schlüssel fehlt;
   * `TYPE_MISMATCH`: Wert hat den falschen Typ (z.B. Zahl statt Liste);
   * `INVALID_VALUE`: Wert nicht in `values`, außerhalb `min`/`max`;
   * `DUPLICATE_KEY`: doppelter Schlüssel in einer Zuordnung.
4. **Abdeckung.** Während des Durchlaufs wird gezählt: besuchte Knoten und Knoten, die durch einen Schema-Knoten geprüft oder als Befund gemeldet wurden. Weichen die Zahlen ab, ist das ein Werkzeugfehler: Befund `COVERAGE_GAP` (Exitcode 1) mit Pfad der ungeprüften Knoten. Der Bericht nennt die Zahlen („Knoten besucht: n, geprüft: n, davon Befunde: m“). Ein Ergebnis ohne Befund ist so belegt.
5. **Rechteprüfung** (außer `--only catalog`):
   * Jeder Knoten mit `requires-rule: true` und jede Ansicht hat `rule`; fehlt es: `MISSING_RULE`.
   * Jede genannte Regel-ID steht in `permissions.yaml` unter `rules`: sonst `UNKNOWN_RULE`.
   * In `rules`: jede genannte Rolle in `roles`, jede Operation in `operations`, jeder Bereich in `scopes`, jedes Objekt in `objects` (wenn dort angegeben): sonst `UNDEFINED_ROLE`, `UNDEFINED_OPERATION`, `UNDEFINED_SCOPE`, `UNDEFINED_OBJECT`.
   * Nicht verwendete Regeln, Rollen, Operationen, Bereiche: Warnung `UNUSED_*` (kein Befund).
6. **Ausgabe** nach Format, mit Befunden sortiert nach Datei und Zeile.

## Ergebnisse

* **Textbericht** auf der Standardausgabe: je Befund eine Zeile `<Datei>:<Zeile>  <Code>  <Pfad im Baum>  <Meldung>`, z.B. Pfad `views[2].settings.columns[0].colour`; am Ende Zusammenfassung und Abdeckungszahlen.
* **JSON:** Liste der Befunde (`file`, `line`, `code`, `path`, `message`), `warnings`, `coverage` (`visited`, `checked`), `summary`.
* **Exitcodes:** 0 keine Befunde (Warnungen erlaubt, außer `--strict`); 1 Befunde; 2 Aufruf- oder Lesefehler (fehlende Eingaben, Zusatzpaket fehlt, keine Definition vorhanden).
* Das Werkzeug schreibt keine Dateien im Projekt.

## Regeln und Grenzen

* Plattformunabhängig, reine Lese-Prüfung; kein Netzwerkzugriff.
* Das Werkzeug beweist nur die Übereinstimmung der Konfiguration mit dem Katalog und der Matrix. Dass ein Modul nicht am Katalog oder an der Zugriffsschicht vorbei im **Code** arbeitet, prüft der `drift-checker` (KI-Umsetzung 6).
* Der Katalog im Sinne dieser Prüfung sind die Definitionen unter `config/components/`; der Fließtext `component-catalog.md` wird nicht gelesen. Dass beide übereinstimmen, ist Aufgabe der Entwurfsprüfung.
* Prüfungen von `config/app.yaml` und `config/components/` auf fachliche Richtigkeit gibt es nicht.

## Abnahme

Fixtures: ein kleiner Katalog (`table`, `form`, `modal`, `filter`) mit mehrstufig verschachtelten Einstellungen, eine Matrix, mehrere Modul-Dateien.

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Gültige Konfiguration, alle Regeln vorhanden | Exitcode 0; Abdeckung `visited == checked` |
| 2 | Unbekannter Schlüssel auf oberster Ebene einer Ansicht | `UNKNOWN_KEY`, Pfad und Zeile |
| 3 | Unbekannter Schlüssel in Tiefe 5 (Ansicht → Einstellungen → Spalten → Element → Formatierung → Option) | `UNKNOWN_KEY` mit vollständigem Pfad |
| 4 | 30 verschiedene unbekannte Schlüssel auf unterschiedlichen Ebenen (Zuordnungen in Listen in Zuordnungen) | genau 30 Befunde `UNKNOWN_KEY` |
| 5 | Eingebetteter Baustein (`use: modal`) im Element eines Bausteins, der `modal` nicht zulässt | `UNKNOWN_COMPONENT` (nicht zugelassen an dieser Stelle) |
| 6 | `use: carousel`, kein Eintrag in `config/components/` | `UNKNOWN_COMPONENT` |
| 7 | Erforderlicher Schlüssel `columns` fehlt | `MISSING_REQUIRED` |
| 8 | `columns` ist Zahl statt Liste | `TYPE_MISMATCH` |
| 9 | Wert außerhalb `enum` | `INVALID_VALUE` |
| 10 | Doppelter Schlüssel in einer Zuordnung | `DUPLICATE_KEY` |
| 11 | Ungültiges YAML in einer Modul-Datei, andere Dateien gültig | `YAML_ERROR` für diese, übrige Dateien werden geprüft; Exitcode 1 |
| 12 | Beliebige Schlüssel in `map-of` (z.B. Beschriftungen), unbekannter Schlüssel in deren Wert-Zuordnung | nur der unbekannte Schlüssel im Wert ist Befund |
| 13 | Ansicht ohne `rule` | `MISSING_RULE` |
| 14 | Zeilenaktion (`requires-rule`) ohne `rule` | `MISSING_RULE` |
| 15 | `rule` nennt nicht vorhandene Regel-ID | `UNKNOWN_RULE` |
| 16 | Regel in `permissions.yaml` nennt Rolle, Operation oder Bereich, die nicht definiert sind | `UNDEFINED_ROLE` / `UNDEFINED_OPERATION` / `UNDEFINED_SCOPE` |
| 17 | Regel nicht verwendet | Warnung `UNUSED_RULE`, Exitcode 0 (mit `--strict`: 1) |
| 18 | `--only catalog` bei fehlender `permissions.yaml` | Katalogprüfung läuft, Exitcode je Ergebnis |
| 19 | `--require-rights` bei fehlender `permissions.yaml` | Exitcode 2 |
| 20 | Keine Dateien in `config/components/` | Exitcode 2 |
| 21 | Zusatzpaket PyYAML nicht installiert | Exitcode 2, Hinweis auf `setup` |
| 22 | Schema mit unbekanntem `type` | `SCHEMA_ERROR` |
| 23 | Konstruierter Fall, in dem ein Knotentyp vom Durchlauf nicht erreicht würde (Selbsttest mit absichtlich lückenhaftem Walker) | `COVERAGE_GAP` |
| 24 | `--format json` | gültiges JSON mit `coverage` und allen Befunden aus Fall 2 bis 10 |
| 25 | Unter Windows mit Pfaden mit Leerzeichen und Umlauten | gleiches Ergebnis wie unter Linux |

## Annahmen und offene Punkte

* **Erledigt (B-15):** PyYAML für Werkzeuge außerhalb der Hooks; `setup` prüft das Paket (TOL-04 liest nur den einfachen `apptrellis.yaml`-Teil ohne Zusatzpaket). Grund: Die Standardbibliothek liest kein YAML, und ein eigener Leser riskiert Fehler wie übersehene verschachtelte Schlüssel.
* **Annahme:** Format der Baustein-Definition, der Modul-Datei und von `permissions.yaml` wie oben. Das ist ein Vorschlag zu KI-Umsetzung 9 Nr. 10 und 11; die endgültige Festlegung (auch für Technologien, in denen Konfiguration anders gelesen wird) steht aus, ebenso die Umsetzung der Zugriffsschicht je Technologie.
* **Annahme:** Ansichten und Dialoge einer Modul-Datei zählen beide als „Ansicht“ (Konzept nennt „jede Ansicht und jeden Dialog“, die KI-Umsetzung „jede Ansicht und jede Aktion“).
* **Offen:** Ob `config/app.yaml` ebenfalls gegen ein Schema geprüft wird.
* **Offen:** Sonderregeln eines Moduls (KI-Umsetzung 5: verweisen auf `EXC`- oder `DEC`-ID) prüft das Werkzeug nicht; die Existenz der ID in `gaps-and-exceptions.md` bzw. `decisions.md` wäre eine mögliche Erweiterung.
* **Erledigt (B-15):** Mindestversion von Python ist 3.10.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-13 (technische Rolle), B-14 (Rechtemodell bedingt), B-15 (Python ab 3.10, PyYAML) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
