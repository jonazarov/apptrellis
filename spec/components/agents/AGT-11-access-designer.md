---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-11 access-designer

Ziel: `plugin/agents/access-designer` (Fachexperte, Format je Plattform).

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

## Zweck

Der Fachexperte entwirft in Phase 2 das Rechtemodell aus den Berechtigungen der fachlichen Spezifikation: Berechtigungsmatrix je technischer Rolle, Sichtbarkeitsbereiche, die maschinenlesbare zentrale Rechte-Konfiguration und die Testfälle je Rolle, Objekt und Operation. Jede Regel wird einmal festgelegt und an einer Stelle durchgesetzt.

## Quellen

* Konzept: Begriffe (Rechtemodell, Sichtbarkeitsbereich), Phase 1 (Inhalt der fachlichen Spezifikation, Punkt 7), Phase 2 („Rechtemodell: Sicherheit durch Bauweise“, Sicherheits-Grundanforderungen), Projektklassen und Schutzbedarf, Phase 4 (Tests aus dem Rechtemodell).
* KI-Umsetzung: 3.3 (`design`), 3.4 (Zeile `access-designer`), 4 (`access-model.md`, `config/permissions.yaml`), 5 (Rechtemodell), 6 (Absicherung), 9 (Nr. 11).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:design` im Schritt „Grundlagen“ (Phase 2), und bei Änderungen am Rechtemodell (Change, Rücksprung in Phase 2).
* Das Rechtemodell gilt für jede Anwendung mit mehr als einer fachlichen Rolle, unabhängig von der Klasse; bei nur einer Rolle entfällt der Auftrag und mit ihm `access-model.md` (B-14; der Koordinator entscheidet).
* Voraussetzung: freigegebene fachliche Spezifikation mit Abschnitt „Berechtigungen“, `data-model.md` (zuerst dokumentiert, bevor andere Dokumente darauf verweisen), Technologie-Entscheidung. Fehlt eine Pflichtdatei, meldet er das; der Koordinator gibt den Auftrag zurück.
* Wie die Zugriffsschicht technisch umgesetzt wird, hängt von der Technologie ab; der Koordinator übergibt den Technologie-Skill (Rechtemodell).

## Eingaben

Pflichtlektüre („muss vollständig gelesen werden“):

* `docs/01-functional/requirements.md` (insbesondere Berechtigungen, Abschnitt 7, und fachliche Rollen) und `docs/01-functional/features-roles-lifecycles.md`
* `docs/02-technical/data-model.md`
* `docs/02-technical/technology-recommendation.md` (gewählte Technologie) und Technologie-Skill (nur Punkt 6, Rechtemodell)
* `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten), `rules/security-baseline.md`
* `docs/00-project/rulebook-profile.md` (nur mit Regelwerk; Vorgaben zu Rechten), `docs/00-project/rule-decisions.md`, `docs/00-project/gaps-and-exceptions.md`, `docs/00-project/ways-of-working.md`
* Projektkonfiguration `apptrellis.yaml` (Schutzbedarf, technischer Entwurf)
* Bei Änderungen: bisheriger `docs/02-technical/access-model.md` und `config/permissions.yaml`

Nachschlagen: `docs/02-technical/component-catalog.md`, `docs/02-technical/modules/`, `config/modules/`, `docs/02-technical/security.md`, `docs/01-functional/design-notes.md`, Prüfbefunde zu Rechten in `docs/03-review/`.

## Ablauf

1. Pflichtlektüre lesen.
2. **Technische Rollen** aus den fachlichen Rollen ableiten; ergibt sich keine Eins-zu-eins-Zuordnung, die Zuordnung dokumentieren (fachliche Rollen müssen nicht mit technischen Benutzerrollen zusammenfallen).
3. **Berechtigungsmatrix** vollständig erstellen: welche technische Rolle welche Operation (ansehen, anlegen, ändern, löschen, exportieren …) auf welchem Objekt ausführen darf (B-13); Grundlage sind Abschnitt „Berechtigungen“ der fachlichen Spezifikation und das fachliche Rollenkonzept (`features-roles-lifecycles.md`, Abschnitt 4), vervollständigt gegen das Datenmodell. Was nicht ausdrücklich erlaubt ist, ist verboten.
4. **Sichtbarkeitsbereiche** benennen und je einmal definieren (z.B. „eigene“, „eigene Gruppe“, „alle“); in der Matrix nur noch nennen. Kein Bereich bleibt undefiniert.
5. **Zentrale Zugriffsschicht** beschreiben: Matrix und Bereiche werden auf dem Server und je Objekt durchgesetzt; Liste, Detailansicht, Suche, Export, Statistik und Schnittstelle beziehen ihre Regel aus derselben Stelle; Bausteine der Oberfläche lesen daraus, ob sie Schaltfläche oder Feld zeigen (Ausblenden ersetzt nie die Prüfung auf dem Server).
6. **Konfiguration** `config/permissions.yaml` als maschinenlesbare Form schreiben: die einzige Quelle für Zugriffsschicht, Bausteine und Tests; jede Regel hat eine Kennung, auf die Module verweisen. Sonderregeln eines Moduls verweisen auf eine `EXC`- oder `DEC`-ID und werden als Ausnahme zur Entscheidung gemeldet.
7. **Testfälle** je Rolle, Objekt und Operation (erlaubt oder verboten) sowie je Sichtbarkeitsbereich ein Fall diesseits und jenseits der Grenze ableiten; die Fälle stehen so, dass der `tester` (Phase 4) sie ohne Rückfrage in Tests umsetzen kann.
8. Selbstprüfung: jede in der Matrix genannte Rolle, Operation und jeder Sichtbarkeitsbereich ist definiert; jede Operation des Datenmodells ist geregelt; Sicherheits-Grundanforderungen zu Rechten sind berücksichtigt (Sitzungsende, Protokollierung von Rechteänderungen, Exporte).
9. Lücken und Widersprüche zu den Berechtigungen der fachlichen Spezifikation meldet er im Rückbericht; er ergänzt die fachliche Spezifikation nicht selbst.
10. Rückbericht.

## Ergebnisse

| Datei | Phasenschritt | Inhalt |
|---|---|---|
| `docs/02-technical/access-model.md` | `design-foundation` | Rechtemodell: technische Rollen und Zuordnung, Berechtigungsmatrix, Sichtbarkeitsbereiche, Zugriffsschicht (Prinzip und Umsetzung laut Technologie-Skill), Testfälle, Ausnahmen |
| `config/permissions.yaml` | `design-foundation` | Maschinenlesbare Matrix, Sichtbarkeitsbereiche und Regelkennungen |

Rückbericht an den Koordinator: Zusammenfassung (Rollen, Objekte, Bereiche, Zahl der Regeln und Testfälle), gelesene Dateien, Lücken oder Widersprüche zur fachlichen Spezifikation, vorgeschlagene Ausnahmen, Annahmen.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`, `rules/security-baseline.md`; Konventionen KI-Umsetzung 5 (Rechtemodell). `rules/review.md` gilt nicht; die unabhängige Prüfung der Rechte- und Sichtbarkeitsregeln erfolgt durch den `independent-reviewer` auf Anweisung des Koordinators (Konzept: empfohlen auch in H).
* Schreibrechte: Rechtemodell (`access-model.md`, einschließlich der Testfälle) und `config/permissions.yaml` (KI-Umsetzung 3.4, B-10). Nicht: Modul-Konfiguration, Baustein-Katalog, Code, Tests, fachliche Spezifikation. Setzt keinen Freigabestand.
* Eine Regel wird einmal festgelegt; keine Duplikate oder modulspezifische Prüfungen. Sonderregeln nur als dokumentierte Ausnahme, vom Projektleiter entschieden.
* Fehlt etwas, erweitert er Matrix oder Sichtbarkeitsbereich oder legt die Ausnahme zur Entscheidung vor.
* Rechte werden nie großzügiger als in der fachlichen Spezifikation; jede Erweiterung wird gemeldet, nicht still ergänzt.
* Keine echten Personendaten, keine Konten oder Secrets in Beispielen.

## Modellklasse und Werkzeuge

* Modellklasse: hoch (Vorschlag; Zuordnung in der Plattformdatei änderbar).
* Werkzeuge: Dateien lesen und schreiben, Dateisuche, Lesen der Technologie-Skills; Befehlsaufruf nur, um `tools/check_config.py` gegen `config/permissions.yaml` zu starten, falls der Auftrag es vorsieht (Annahme). Kein Browser.

## Abnahme

* Rückbericht bestätigt die Pflichtlektüre.
* Matrix ist vollständig: jede Rolle × Objekt × Operation geregelt oder ausdrücklich verboten; jeder genannte Sichtbarkeitsbereich ist definiert; `access-model.md` und `config/permissions.yaml` stimmen überein.
* Aus der Matrix sind Testfälle abgeleitet: je Rolle, Objekt und Operation ein erlaubter oder verbotener Zugriff, je Sichtbarkeitsbereich ein Fall diesseits und jenseits der Grenze.
* Die Prüfung nach `tools/check_config.py` (jede Ansicht und Aktion verweist auf eine Regel; Rollen, Operationen, Bereiche definiert) wird nicht durch das Rechtemodell blockiert.
* Sonderregeln verweisen auf `EXC` oder `DEC`.
* Nur die zugewiesenen Dateien geschrieben.

## Annahmen und offene Punkte

* Erledigt (B-10): Die Testfälle stehen als Abschnitt in `access-model.md` und gehören zu seinen Schreibrechten; die Tests selbst schreibt der `tester` in Phase 4.
* Annahme: Die Zuordnung fachliche Rolle → technische Rolle ist Teil des Rechtemodells. Erledigt (B-13): Die Matrix gilt je technischer Rolle (Konzept angeglichen).
* Annahme: Der Fachexperte arbeitet auch bei Rücksprung bzw. Change auf dem bisherigen Stand weiter und erzeugt eine neue Version.
* Offen: Format von `config/permissions.yaml` und Umsetzung der Zugriffsschicht je Technologie (KI-Umsetzung 9, Nr. 11).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-10 (Testfälle in `access-model.md`), B-13 (Matrix je technischer Rolle), B-14 (nur bei mehr als einer fachlichen Rolle) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert; Technologie-Skill nur in den genannten Punkten |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-16: Rechtemodell baut zusätzlich auf dem fachlichen Rollenkonzept auf; W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
