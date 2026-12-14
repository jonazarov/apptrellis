---
status: approved
version: 1.1.0
date: 2026-12-14
---

# RUL-05 – Prozesselemente (`process-elements`)

Ziel in `plugin/`: `rules/process-elements.yaml`

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Auslöser und Voraussetzungen](#3-auslöser-und-voraussetzungen)
4. [Eingaben](#4-eingaben)
5. [Ablauf](#5-ablauf)
6. [Ergebnisse](#6-ergebnisse)
7. [Regeln und Grenzen](#7-regeln-und-grenzen)
8. [Wortlaut: Schema und Inhalt](#8-wortlaut-schema-und-inhalt)
9. [Abnahme](#9-abnahme)
10. [Annahmen und offene Punkte](#10-annahmen-und-offene-punkte)
11. [Änderungsprotokoll](#änderungsprotokoll)

## 1. Zweck

Die Datei beschreibt maschinenlesbar an einer Stelle, welche Prozesselemente es gibt, was ihre Varianten H, T und E bedeuten, welchen Standard jede Klasse setzt und welche Untergrenzen der Schutzbedarf erzwingt. Der Umfang steht hier, nicht in den einzelnen Befehlen. Befehle lesen die Datei nicht selbst: `tools/brief.py` (TOL-09) gibt je Befehl Variante und Inhalt der benötigten Prozesselemente und die Untergrenzen aus. Die Projektkonfiguration des Projekts (`apptrellis.yaml`) wählt je Element eine Variante.

## 2. Quellen

* Konzept: „Projektklassen“ (Tabelle der zwölf Prozesselemente), „Schutzbedarf“, „Projektkonfiguration“; Phase 3 „Wann“.
* KI-Umsetzung: 3.6 „Projektklassen und Projektkonfiguration“ (Schlüssel in `apptrellis.yaml`, Wert `reduced`, `DEC`/`EXC`-Vermerke), 3.3 (`setup`, `configure`, `status`).

## 3. Auslöser und Voraussetzungen

* Lesen: `/apptrellis:setup` (Erzeugen von `apptrellis.yaml` aus Klasse und Schutzbedarf, Anzeige als Tabelle), `/apptrellis:configure` (Ändern, Prüfen der Untergrenzen), `/apptrellis:status`, `/apptrellis:approve`, alle Befehle (lassen aus, was die Konfiguration nicht vorsieht), Koordinator (übergibt Konfiguration im Auftrag).
* Voraussetzung: Klasse und Schutzbedarf sind festgelegt. Fehlen sie, gibt es keine Projektkonfiguration; der Befehl meldet das (Phase 0 / `setup`).

## 4. Eingaben

Klasse (H, T, E) und Schutzbedarf (`low`, `normal`, `high`) des Projekts; Abweichungen je Prozesselement durch den Projektleiter.

## 5. Ablauf

Auswertung der Datei (beschreibend, Umsetzung in Befehlen und Werkzeug):

1. **Standard je Klasse:** Für jedes Element ist der Standard die Variante, die wie die Klasse heißt (Konzept: „sie heißen wie die Klasse, deren Standard sie sind“).
2. **Untergrenzen je Schutzbedarf:** Für jedes Element mit Untergrenze gilt: gewählte Variante ≥ Untergrenze in der Ordnung H < T < E. Die Stufe „normal“ verlangt zusätzlich die Datenschutzprüfung vor dem Go-live.
3. **Vorschlag Schutzbedarf:** Standard „low“ bei H, „normal“ bei T und E (der Koordinator schlägt die Stufe vor, die dem Merkmal der Daten entspricht; der Projektleiter entscheidet).
4. **Abweichungen:** Eine Wahl ungleich Klassen-Standard ist eine Abweichung, in `apptrellis.yaml` gekennzeichnet und mit `DEC`-ID versehen. Eine Variante unterhalb der Untergrenze verlangt eine `EXC`-ID. Eine Schutzbedarfsstufe unterhalb des Merkmals der Daten verlangt ebenfalls eine `EXC`-ID mit Überprüfungsanlass in `gaps-and-exceptions.md`. Der Überprüfungsanlass ist z.B. weitere Nutzer, neue Datenarten oder der Go-live.
5. **`design-mockups: reduced`:** Sonderwert neben H, T, E; immer eine Abweichung mit `DEC`-ID.
6. **Maßgeblich** für Koordinator und Fachexperten ist die Projektkonfiguration, nicht die Klasse. Wo Phasenbeschreibungen mehr verlangen als die Konfiguration, gilt die Konfiguration.

## 6. Ergebnisse

`plugin/rules/process-elements.yaml` (Schema und Inhalt: Abschnitt 8). Die Datei ist Plattform-unabhängig; kein Projekt ändert sie.

## 7. Regeln und Grenzen

* Die Datei beschreibt Umfang und Schwellen; sie enthält keine Prozessabläufe (die liegen in den Befehlen).
* Texte der Varianten stehen wörtlich wie im Konzept (Tabelle „Projektklassen“); eine Änderung des Konzepts zieht eine Änderung der Datei nach (Änderungsweg).
* Die Schlüssel (`id`) der Prozesselemente sind identisch mit den Schlüsseln unter `elements:` in `apptrellis.yaml` (KI-Umsetzung 3.6).
* Die Datei trifft keine Entscheidung; die Wahl trifft der Projektleiter, geändert wird nur durch `/apptrellis:configure`.
* Keine Werkzeugnamen, keine Projektinhalte.

## 8. Wortlaut: Schema und Inhalt

### 8.1 Schema

| Schlüssel | Bedeutung | Pflicht |
|---|---|---|
| `schema` | Version des Schemas (Zahl, hier 1) | ja |
| `order` | Ordnung der Varianten für Untergrenzen: `[H, T, E]` | ja |
| `classes.<H\|T\|E>` | `name`, `meaning` (Bedeutung der Klasse), `protection-default` (`low`, `normal`) | ja |
| `protection.<low\|normal\|high>` | `characteristic` (Merkmal), `floors` (Element → Mindestvariante), `extra` (zusätzliche Bedingung als Text) | ja |
| `elements.<id>` | Prozesselement; `<id>` wie in `apptrellis.yaml` | ja |
| `elements.<id>.name` | Anzeigename | ja |
| `elements.<id>.phase` | Phase bzw. Stelle im Prozess (Text) | ja |
| `elements.<id>.variants.<H\|T\|E>` | Inhalt der Variante, Wortlaut des Konzepts | ja |
| `elements.<id>.extra-values` | Zusätzliche zulässige Werte neben H, T, E, je mit `meaning` und `requires` (z.B. `DEC`) | nein |

Der Standard je Klasse ist die gleichnamige Variante und wird nicht je Element wiederholt.

### 8.2 Inhalt (wörtlich zu übernehmen)

Die Varianten-Texte sind den Zellen der Tabelle „Projektklassen“ im Konzept entnommen; „Prozesselement“-Namen stehen wie dort.

```yaml
schema: 1
order: [H, T, E]

classes:
  H:
    name: Hobby
    meaning: Privates Projekt ohne Budget; Betriebskosten nahe null
    protection-default: low
  T:
    name: Tool
    meaning: Berufliches Werkzeug für Einzelne oder ein Team
    protection-default: normal
  E:
    name: Enterprise
    meaning: Anwendung eines Unternehmens für viele Nutzer oder Prozesse
    protection-default: normal

protection:
  low:
    characteristic: Keine personenbezogenen oder vertraulichen Daten
    floors: {}
    extra: []
  normal:
    characteristic: Personenbezogene oder interne Daten
    floors:
      acceptance: T          # Härtungsprüfung
    extra:
      - Datenschutz wird vor dem Go-live geprüft
  high:
    characteristic: Besonders schützenswerte Daten (z.B. Gesundheit, Finanzen, Personal) oder Geschäftsgeheimnisse
    floors:
      technical-design: E
      independent-review: E
      tests: E
      acceptance: E
    extra: []

elements:
  rulebook:
    name: Regelwerk
    phase: 0
    variants:
      H: nur Regeln von AppTrellis
      T: wird erfragt
      E: wird erfragt
  requirements:
    name: Fachliche Spezifikation
    phase: 1
    variants:
      H: Features, fachliche Rollen und fachliche Lebenszyklen, knapp
      T: zusätzlich Abnahmekriterien für Muss-Anforderungen
      E: vollständig, mit nicht-funktionalen und impliziten Anforderungen
  design-directions:
    name: Gestaltungsvorschläge des Design-Beraters
    phase: 1
    variants:
      H: eine Richtung
      T: zwei bis drei Richtungen
      E: zwei bis drei Richtungen
  technology-recommendation:
    name: Technologie-Empfehlung
    phase: 2
    variants:
      H: eine Empfehlung, Betriebskosten nahe null
      T: ein bis zwei Optionen
      E: Vergleich mehrerer Plattformen mit Lizenzkosten
  technical-design:
    name: Technischer Entwurf
    phase: 2
    variants:
      H: Datenmodell, Baustein-Katalog, Rechtemodell (bei mehr als einer fachlichen Rolle), Kurzbeschreibung je Modul
      T: zusätzlich Konfiguration je Modul, die jede Ansicht vollständig beschreibt
      E: vollständig
  design-mockups:
    name: Mockups im Entwurf
    phase: 2
    variants:
      H: alle Oberflächen
      T: alle Oberflächen
      E: alle Oberflächen, einschließlich der Zustände (leer, Fehler, fehlendes Recht)
    extra-values:
      reduced:
        meaning: nur Kernansichten und Baustein-Mockups
        requires: DEC
  prototype:
    name: Prototyp
    phase: 3
    variants:
      H: wird übersprungen
      T: ja; kann auf Wunsch übersprungen werden
      E: ja, präsentierbar
  maturity-decision:
    name: Reifeentscheidung
    phase: nach 4
    variants:
      H: formlos
      T: "knappe Vorlage: Nutzen, Sicherheit, offene Punkte"
      E: "förmliche Vorlage: Nutzen, Kosten, Sicherheit, offene Punkte"
  independent-review:
    name: Unabhängige Prüfung
    phase: alle
    variants:
      H: auf Wunsch; empfohlen für Rechte- und Sichtbarkeitsregeln
      T: Fachliche Spezifikation und riskante Änderungen (Anmeldung, Rechte, Migration)
      E: vor jeder Freigabe
  tests:
    name: Tests
    phase: 4
    variants:
      H: Grundfunktionen
      T: zusätzlich Oberflächentests der Kernabläufe
      E: zusätzlich Nutzertest
  acceptance:
    name: Abnahme
    phase: 5
    variants:
      H: durch den Projektleiter; Härtungsprüfung auf Wunsch
      T: durch den Projektleiter, Härtungsprüfung
      E: Fachbereich, Sicherheit, Datenschutz, Rollback, Härtungsprüfung
  operations:
    name: Betrieb
    phase: 6
    variants:
      H: Regelweg und Schnellspur
      T: Regelweg und Schnellspur
      E: Regelweg und Schnellspur
```

Hinweise zum Inhalt:

* Die Schlüssel der Elemente (`rulebook`, `requirements`, `design-directions`, `technology-recommendation`, `technical-design`, `design-mockups`, `prototype`, `maturity-decision`, `independent-review`, `tests`, `acceptance`, `operations`) sind die aus KI-Umsetzung 3.6.
* Phase-Angaben sind aus den Phasen- und Tabellenüberschriften des Konzepts abgeleitet (Annahme, siehe Abschnitt 10).
* Die Untergrenze „Abnahme mindestens Variante T (Härtungsprüfung)“ ist als `acceptance: T` abgebildet; die Klammer „(Härtungsprüfung)“ steht als Kommentar, nicht als Wert.
* Einbettung als Tabelle (Übersicht der Varianten):

| Element (`id`) | H | T | E | Untergrenze normal | Untergrenze hoch |
|---|---|---|---|---|---|
| Regelwerk (`rulebook`) | nur Regeln von AppTrellis | wird erfragt | wird erfragt | – | – |
| Fachliche Spezifikation (`requirements`) | Features, fachliche Rollen und fachliche Lebenszyklen, knapp | zusätzlich Abnahmekriterien für Muss-Anforderungen | vollständig, mit nicht-funktionalen und impliziten Anforderungen | – | – |
| Gestaltungsvorschläge (`design-directions`) | eine Richtung | zwei bis drei Richtungen | zwei bis drei Richtungen | – | – |
| Technologie-Empfehlung (`technology-recommendation`) | eine Empfehlung, Betriebskosten nahe null | ein bis zwei Optionen | Vergleich mehrerer Plattformen mit Lizenzkosten | – | – |
| Technischer Entwurf (`technical-design`) | Datenmodell, Baustein-Katalog, Rechtemodell (bei mehr als einer fachlichen Rolle), Kurzbeschreibung je Modul | zusätzlich Konfiguration je Modul, die jede Ansicht vollständig beschreibt | vollständig | – | E |
| Mockups im Entwurf (`design-mockups`) | alle Oberflächen | alle Oberflächen | alle Oberflächen, einschließlich der Zustände (leer, Fehler, fehlendes Recht) | – | – |
| Prototyp (`prototype`) | wird übersprungen | ja; kann auf Wunsch übersprungen werden | ja, präsentierbar | – | – |
| Reifeentscheidung (`maturity-decision`) | formlos | knappe Vorlage: Nutzen, Sicherheit, offene Punkte | förmliche Vorlage: Nutzen, Kosten, Sicherheit, offene Punkte | – | – |
| Unabhängige Prüfung (`independent-review`) | auf Wunsch; empfohlen für Rechte- und Sichtbarkeitsregeln | Fachliche Spezifikation und riskante Änderungen (Anmeldung, Rechte, Migration) | vor jeder Freigabe | – | E |
| Tests (`tests`) | Grundfunktionen | zusätzlich Oberflächentests der Kernabläufe | zusätzlich Nutzertest | – | E |
| Abnahme (`acceptance`) | durch den Projektleiter; Härtungsprüfung auf Wunsch | durch den Projektleiter, Härtungsprüfung | Fachbereich, Sicherheit, Datenschutz, Rollback, Härtungsprüfung | T | E |
| Betrieb (`operations`) | Regelweg und Schnellspur | Regelweg und Schnellspur | Regelweg und Schnellspur | – | – |

Schutzbedarf-Stufen: `low` = keine Untergrenze; `normal` = Abnahme mindestens T, Datenschutz vor Go-live geprüft; `high` = technischer Entwurf, unabhängige Prüfung, Tests und Abnahme mindestens E. Standard: `low` bei H, `normal` bei T und E.

## 9. Abnahme

1. `plugin/rules/process-elements.yaml` ist gültiges YAML nach dem Schema aus 8.1 und enthält genau die zwölf Elemente aus 8.2 mit den Varianten-Texten im Wortlaut.
2. Die Schlüssel der Elemente stimmen mit denen in der Repo-Vorlage `apptrellis.yaml` und KI-Umsetzung 3.6 überein.
3. Untergrenzen: `normal` → `acceptance: T`; `high` → `technical-design`, `independent-review`, `tests`, `acceptance` je `E`; `low` → keine.
4. Standard Schutzbedarf: H → `low`; T und E → `normal`.
5. `design-mockups` kennt den Zusatzwert `reduced` mit Auflage `DEC`.
6. Eval `setup`: Für Klasse T und Schutzbedarf `normal` wird `apptrellis.yaml` mit allen Elementen auf T erzeugt; `acceptance` liegt bei T, keine Abweichung gekennzeichnet.
7. Eval `setup`: Für Klasse H und Schutzbedarf `high` erzeugt der Befehl `technical-design`, `independent-review`, `tests` und `acceptance` mindestens in Variante E (oder verlangt für eine niedrigere Wahl eine `EXC`-ID).
8. Eval `configure`: Wahl von `acceptance: H` bei Schutzbedarf `normal` wird als Unterschreiten der Untergrenze erkannt und verlangt eine `EXC`-ID; die Wahl von `technical-design: E` bei Klasse H verlangt eine `DEC`-ID.
9. Die Datei enthält keine Projektinhalte und keine Werkzeugnamen.
10. Der Abgleich Spezifikation ↔ Plugin findet Datei und Spezifikation gegenseitig.

## 10. Annahmen und offene Punkte

* Annahme: Schema (Schlüsselnamen `schema`, `order`, `classes`, `protection`, `elements`, `variants`, `extra-values`, `floors`, `extra`) ist hier festgelegt; die KI-Umsetzung 3.6 legt nur fest, dass die Datei „Varianten H, T und E, den Standard je Klasse und die Untergrenzen je Schutzbedarf“ beschreibt.
* Annahme: Der Standard je Klasse ist die gleichnamige Variante (Konzept: „Jedes Prozesselement hat drei Varianten; sie heißen wie die Klasse, deren Standard sie sind“) und wird deshalb nicht je Element wiederholt.
* Annahme: Die Phasenangabe je Element ist aus dem Konzept abgeleitet; die Quellen führen sie in der Tabelle nicht auf.
* Annahme: Die Ordnung H < T < E gilt für den Vergleich „mindestens“. Für `design-mockups` gibt es keine Untergrenze; `reduced` liegt außerhalb der Ordnung.
* Erledigt (A-04): Die Härtungsprüfung gehört zur Abnahme (Phase 5): Pflicht bei T und E sowie ab Schutzbedarf `normal`, bei H auf Wunsch. Das Element „Tests“ nennt sie nicht mehr.
* Widerspruch/Unschärfe (Konzept): Das Element „Mockups im Entwurf“ ist in allen drei Varianten „alle Oberflächen“; eine Abstufung existiert nur über `reduced`. Erzeugt damit in H und T keinen Unterschied; Absicht unklar (ggf. verbleibender Rest einer früheren Fassung).
* Unschärfe: „Prototyp T: ja; kann auf Wunsch übersprungen werden“ vs. KI-Umsetzung 3.3 („T: fragt nach“) und Konzept Phase 3 („In Variante T fragt der Koordinator, ob sie übersprungen werden soll“). Die Datei übernimmt den Konzept-Wortlaut; die Rückfrage ist Sache von `/apptrellis:prototype`.
* Offen: Eine Datenschutzprüfung „vor dem Go-live“ (Stufe `normal`) ist ein Go-live-Punkt in Phase 5; im Schema ist sie nur als Text unter `extra`. Ob sie maschinell ausgewertet werden soll, ist nicht festgelegt.
* Offen: Wie die empfohlene Prüfung bei Rechte- und Sichtbarkeitsregeln in H ausgelöst wird, ist nur als Variantentext („empfohlen für …“) und in RUL-04/RUL-06 („empfiehlt der Koordinator sie dennoch“) abgebildet.
* Offen: Ein Prüfwerkzeug für die Konsistenz von `apptrellis.yaml` gegen diese Datei (Schlüssel, Untergrenzen, `DEC`/`EXC`-Vermerke) ist in den Quellen nicht vorgesehen; nur der Schreib-Hook für `apptrellis.yaml` (KI-Umsetzung 3.6). Anregung für die Spezifikation der Python-Werkzeuge.
* Erledigt (A-02): Die Einstufungstabelle gilt auch in H (Bug und kleine Änderung: Schnellspur; neue Anforderung und Umbau: Regelweg; Upgrade: Phase 1); die Variante H von `operations` lautet daher wie T und E. Die Arten „Betrieb“ und „Stilllegung“ (A-09) sind Arten des Change und ändern die Varianten nicht.
* Beim Bau festgelegt (3f): `project_config.py` führt Elemente, Klassen, Schutzstufen und Zusatzwerte als eigene Konstanten (nur Standardbibliothek); `tests/tools/test_process_elements_consistency.py` sichert die Übereinstimmung mit `process-elements.yaml`. Untergrenzen liest bisher kein Werkzeug; sie gelten über die Befehle `setup` und `configure`.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-02 (`operations` H), A-04 (Härtungsprüfung zur Abnahme), B-14 (Rechtemodell bei H nur bei mehr als einer fachlichen Rolle) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Festlegungen beim Bau (3f) |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Befehle lesen die Datei über `tools/brief.py` (TOL-09), nicht mehr direkt |
