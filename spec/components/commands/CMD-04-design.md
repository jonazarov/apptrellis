---
status: approved
version: 1.3.0
date: 2026-12-16
---

# CMD-04 design

Ziel in `plugin/`: `skills/design/SKILL.md`. Aufruf: `/apptrellis:design`.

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

Phase 2: Auf Basis der freigegebenen fachlichen Spezifikation entsteht der technische Entwurf (WIE) nach „Documentation First, Configuration Second, Code Third“: Technologie-Empfehlung, Datenmodell, Baustein-Katalog mit Design-Grundlage, Rechtemodell, Modul-Dokumentation und Konfiguration, Sicherheitsanforderungen sowie Mockups aller Oberflächen. Vor einer Zeile Code liegen Dokumentation und Konfiguration vor, und die Konfiguration ist maschinell gegen den Baustein-Katalog und das Rechtemodell geprüft.

## Quellen

* Konzept: Phase 2 (Ablauf, Architektur und Technologie, Inhalt der technischen Spezifikation, Baustein-Katalog, Rechtemodell, Sicherheits-Grundanforderungen, Freigabe); Projektklassen (Tabelle: Technologie-Empfehlung, Technischer Entwurf, Mockups im Entwurf, Unabhängige Prüfung); Phase 0 (Zugangsprüfung).
* KI-Umsetzung: 3.3 (`design`, letzter Absatz), 3.4, 3.5 (Technologie-Skills, Nutzung), 3.6, 4, 5 (Rechtemodell, Mockups im Entwurf, Baustein-Katalog), 6 (`check_config.py`), 9 Nr. 10 und 11.

## Auslöser und Voraussetzungen

* Auslöser: Aufruf `/apptrellis:design`, nach Freigabe der fachlichen Spezifikation; auch bei einem Rücksprung aus Phase 3 oder 4 sowie beim Regelweg eines Change (Entwurf anpassen).
* Voraussetzung: Die fachliche Spezifikation ist freigegeben (Tor `functional-spec`, Stand laut `brief.py`). Fachexperten setzen nur auf freigegebenen Ständen auf. Fehlt die Freigabe, meldet der Befehl das und verweist auf `/apptrellis:idea` bzw. `/apptrellis:approve`; er beginnt nicht mit einem Entwurf.
* Zurückgestellte Fragen zur Phase 2 werden vor der Freigabe wieder aufgegriffen.
* Fehlt ein Technologie-Skill für eine in Betracht kommende Technologie, schlägt der Koordinator `/apptrellis:tech-add` vor, statt ohne Fachwissen zu arbeiten.

## Eingaben

* Pflichtlektüre des Koordinators: die Leseliste aus `tools/brief.py start design` (TOL-09; Lesetabelle `rules/reading.yaml`): `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`; `requirements.md`, `features-roles-lifecycles.md`, `design-notes.md`, `rulebook-profile.md` (falls vorhanden). Vor dem ersten Auftrag an einen Fachexperten `rules/delegation.md`, vor einem Prüfauftrag `rules/findings.md`; `rules/security-baseline.md` zum Nachschlagen. Pflichtlektüre der Aufträge: die Dateien des Auftrags, `rules/core-rules.md`, `rules/agent-contract.md`, `rules/security-baseline.md`, `rules/review.md`, Projektkonfiguration, `ways-of-working.md`.
* Nachschlagen: `intake-notes.md`, `legacy-analysis.md`, `attachments/`, Mockups der Phase 1, Technologie-Skills (nur die nötigen Punkte über `tools/brief.py tech <name> <Nr>`), Vorlagen und Prüflisten.
* Angaben des Projektleiters: Entscheidung über die Technologie, Entscheidungen zu den Vormerkungen, Freigaben von Baustein-Mockups und Oberflächen-Mockups, Entscheidung über Ausnahmen.
* Projektkonfiguration: `technology-recommendation`, `technical-design`, `design-mockups`, `design-directions`, `independent-review`.

## Ablauf

1. **Start.** Der Koordinator sucht einen Interpreter ab Python 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet; findet er keinen, bricht er ab und verweist auf `/apptrellis:setup`) und führt `tools/brief.py start design` aus (TOL-09). Die Ausgabe nennt Voraussetzungen (Zeilen `STOP`, `HINWEIS`), den Stand des Projekts in Kurzform (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste; er liest die Dateien unter „LESEN“ vollständig, die weiteren Listen erst zu ihrem Anlass. Die Prüfung von PyYAML und der Zusatzpakete entfällt; `brief.py` meldet sie als `HINWEIS`. Die einzelnen Register und Regeldateien liest er darüber hinaus nur bei Bedarf. Zusätzlich liest er die befehlsspezifischen Projektdateien (siehe Eingaben). Fehlende Voraussetzungen meldet er, statt Annahmen zu treffen (siehe Voraussetzungen).
2. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 2, Ziel, vorhandener Stand. Rückfrage mit Optionen nach dem Sitzungsziel, abgeleitet aus dem Stand (z.B. „Technologie entscheiden“, „Grundlagen fertigstellen“, „Mockups freigeben“, „Entwurf zur Freigabe bringen“).
3. **Technologie-Empfehlung** (Schritt 1 der Phase; Bausteine und Mockups hängen von der Plattform ab).
   1. Der Koordinator ermittelt die infrage kommenden Technologien. Berücksichtigt werden nur Plattformen und Zugänge, die laut Zugangsprüfung aus Phase 0 für dieses Projekt genutzt werden dürfen, sowie Technologie-Vorgaben des Regelwerk-Profils.
   2. Vorhandene Technologie-Skills werden den Fachexperten mit den Punkten übergeben, die sie brauchen (`rules/delegation.md`); fehlende lösen den Vorschlag `/apptrellis:tech-add` aus. Die technologiespezifische Zugangsprüfung des Skills (Werkzeuge, Zugangsdaten, zusätzliche Dokumentation hinter Zugangsdaten) erfolgt zu Beginn; Zugangsdaten werden nicht in Repo oder Chat übernommen.
   3. `technology-expert` beauftragen, bei einem Plattformvergleich mehrfach parallel, je einmal je Technologie (Bewertung, nur Bericht).
   4. `solution-architect` beauftragen: Bereitstellungsweg, Vergleich, Kosten gegen den Kostenrahmen aus der Einordnung; Ergebnis `docs/02-technical/technology-recommendation.md` im Umfang der Variante (H: eine Empfehlung, Betriebskosten nahe null; T: ein bis zwei Optionen; E: Vergleich mehrerer Plattformen mit Lizenzkosten).
   5. Der Projektleiter entscheidet; die Entscheidung wird als `DEC` protokolliert (Alternativen). Erst danach geht es weiter. Technologie-Skills werden für die folgenden Aufträge übergeben (Bausteine und Rechtemodell auf dieser Plattform).
4. **Vormerkungen aufgreifen.** Jede Vormerkung in `design-notes.md` und jede Anforderung mit dem Vermerk „Entscheidung im Entwurf“ wird jetzt im Einzelnen erfasst und entschieden (Rückfragen mit Optionen). Ergebnisse gehen als Anforderung oder Entscheidung in die technische Spezifikation (Datei, nicht `DEC`, soweit es Anforderung ist); Entscheidungen über Funktionen oder das Datenmodell werden einzeln vorgelegt: in die fachliche Spezifikation überführen oder als `DEC` belassen. Änderungen an der freigegebenen fachlichen Spezifikation erzeugen eine neue Version zur Freigabe (`idea`/`approve`).
5. **Grundlagen.** Der `spec-author` arbeitet die Entscheidungen zu den Vormerkungen ein und schreibt in dieser Reihenfolge:
   1. `docs/02-technical/data-model.md` (Datenmodell mit Abhängigkeiten und Eigenschaften); es ist zuerst dokumentiert, bevor andere Dokumente darauf verweisen.
   2. `docs/02-technical/component-catalog.md` (Bausteine; jede Regel mit Ebene: alle Bausteine, Bausteintyp, Variante, Modul; Regeln der Ebene „Modul“ verweisen auf `EXC` oder `DEC`) und die maschinenlesbaren Baustein-Definitionen unter `config/components/` (Schema für `check_config.py`).
   3. `docs/02-technical/design-basis.md`: Die Design-Grundlage stammt aus dem Regelwerk; gibt dieses kein Design vor, aus der in Phase 1 gewählten Gestaltungsrichtung des `design-advisor`, der sie bei Bedarf ausarbeitet.
   4. `docs/02-technical/security.md`: die Sicherheits-Grundanforderungen, soweit sie die Anwendung betreffen; `config/app.yaml` (allgemeine Konfiguration).
   5. Der `access-designer` schreibt das Rechtemodell: `docs/02-technical/access-model.md` (Berechtigungsmatrix je technischer Rolle, Sichtbarkeitsbereiche, je einmal definiert; B-13), `config/permissions.yaml` (einzige maschinenlesbare Quelle) und die Testfälle je Rolle, Objekt und Operation sowie je Sichtbarkeitsbereich diesseits und jenseits der Grenze. Das Rechtemodell gilt für jede Anwendung mit mehr als einer fachlichen Rolle, unabhängig von der Klasse; bei nur einer Rolle entfällt es, `access-model.md` wird dann nicht angelegt, und der Befehl vermerkt das (B-14).
   6. Umfang nach `technical-design`: H Datenmodell, Baustein-Katalog, Rechtemodell, Kurzbeschreibung je Modul; T zusätzlich Konfiguration je Modul, die jede Ansicht vollständig beschreibt; E vollständig.
   7. Voneinander unabhängige Aufträge laufen parallel (z.B. Baustein-Katalog und Rechtemodell nach dem Datenmodell); Iterationen setzen denselben Fachexperten fort.
6. **Mockups der grundlegenden Bausteine und Komponenten.** `ui-designer` beauftragen: allgemeine Mockups (z.B. Bearbeitungsformular), je Baustein bzw. Komponente eine Datei in `docs/02-technical/mockups/components/`, aus dem Baustein-Katalog und der Design-Grundlage; der Fachexperte rendert im Browser und prüft anhand eines Screenshots (Inhalte, Zuordnungen, Beschriftungen) und nennt im Rückbericht, was geprüft wurde. Der Koordinator legt die Mockups dem Projektleiter zur Freigabe vor (Dateipfade); die Freigabe erfolgt über `/apptrellis:approve` als Phasenschritt `component-mockups`, zusammen mit oder nach `design-foundation` (W-17); Einwände führen zu Rückaufträgen an denselben Fachexperten. Fehlt ein Baustein, wird der Katalog erweitert oder eine Ausnahme vorgelegt (kein Einzelstück nebenbei).
7. **Je Modul: Dokumentation und Konfiguration.**
   1. Der Koordinator schlägt die Modulaufteilung aus Features und Lebenszyklen vor; der Projektleiter bestätigt.
   2. `spec-author` beauftragen: je Modul `docs/02-technical/modules/<modul>.md` (mit welchen Datenobjekten in welcher Weise interagiert wird, welche Funktionen bereitgestellt werden) und `config/modules/` (Bausteine, Spalten, Such-, Filter- und Sortierkonfiguration; jede Ansicht und jeder Dialog vollständig; jede Ansicht und jede Aktion verweist auf eine Regel in `config/permissions.yaml`; Sonderregeln eines Moduls verweisen auf `EXC` oder `DEC`). Dokumente und Konfiguration verweisen auf `REQ`-IDs. Bei Variante H nur Kurzbeschreibung je Modul.
   3. Module konfigurieren nur; eigenen Oberflächen-Code enthält ein Modul nicht, eigene Rechteprüfungen ebenso nicht.
   4. Nach jedem Modul und vor der Freigabe prüft der Koordinator die Konfiguration mit `tools/check_config.py`: Baustein-Definitionen unter `config/components/` als Schema, `config/modules/` rekursiv über alle Ebenen; unbekannte Bausteine und Schlüssel sind Befunde; zusätzlich muss jede Ansicht und Aktion auf eine Regel in `config/permissions.yaml` verweisen und jede genannte Rolle, Operation und jeder Sichtbarkeitsbereich definiert sein. Befunde werden vom `spec-author` behoben (Baustein-Katalog erweitern, Konfiguration korrigieren oder Ausnahme vorlegen).
8. **Mockups aller Oberflächen.** `ui-designer` beauftragen: für sämtliche Oberflächen, die in den fachlichen Lebenszyklen auftreten, je eine Datei in `docs/02-technical/mockups/surfaces/`, geordnet nach fachlichem Lebenszyklus, ausschließlich aus freigegebenen Bausteinen und gemäß Konfiguration; jede Oberfläche nennt den Lebenszyklus und die `REQ`-IDs, denen sie dient; dazu die Übersichtsseite `index.html`, die auf alle Oberflächen verweist. Umfang nach `design-mockups`: H und T alle Oberflächen; E zusätzlich die Zustände (leer, Fehler, fehlendes Recht); `reduced` nur Kernansichten und Baustein-Mockups (Abweichung mit `DEC`). Rendern und Prüfen im Browser wie in Schritt 6. Die Mockups gehen nicht gleich an einen Prüfer (W-18): Der Koordinator nennt dem Projektleiter zuerst den Pfad der Übersicht, damit dieser sich stichprobenartig ein Bild macht. Danach Rückfrage mit Optionen: selbst prüfen; Prüfung durch einen Fachexperten (`independent-reviewer` mit der Prüfliste Mockups); Einwände (Rückauftrag an den `ui-designer`). Schreibt die Projektkonfiguration (`independent-review`, Untergrenze des Schutzbedarfs) die unabhängige Prüfung vor, bleibt sie bestehen; der Koordinator sagt das. Die Freigabe erfolgt danach über `/apptrellis:approve` als Phasenschritt `surface-mockups`; die Entscheidung des Projektleiters zur Prüfung wird dorthin übergeben.
9. **Widersprüche.** Widerspricht eine Anforderung der vorhandenen Dokumentation oder Konfiguration, legt der Koordinator sie dem Projektleiter vor: generell lösen oder als befristete Ausnahme regeln; Ausnahmen werden dokumentiert (`EXC` in `gaps-and-exceptions.md` bzw. `DEC`).
10. **Zurückgestellte Fragen.** Vor der Freigabe werden zurückgestellte Fragen der Phase wieder aufgegriffen; `approve` hält an, solange eine Frage zurückgestellt ist (A-06); in eine spätere Phase verschiebt der Koordinator nur auf ausdrückliche Entscheidung (`DEC`).
11. **Freigabe vorbereiten.** `check_config.py` läuft abschließend ohne Befunde (oder die Befunde sind als Ausnahme dokumentiert); der Koordinator übergibt an `/apptrellis:approve`: Zusammenfassung von Dokumentation und Konfiguration, nach Belieben weiter detaillierbar (Schritte `design-foundation`, `modules`, danach das Tor `design`; Mockups in ihren eigenen Schritten); unabhängige Prüfung nach `independent-review` (T: riskante Änderungen, E: vor jeder Freigabe; H: auf Wunsch, empfohlen bei Rechte- und Sichtbarkeitsregeln); neue Abhängigkeiten werden gesondert aufgeführt. `design` setzt keinen Freigabestand.
12. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, entsteht eine Erkenntnis (`LRN`), die er bestätigt und die in `ways-of-working.md` eingetragen wird.
13. **Abschluss.** Gratulation und Unterbrechungsstelle, wenn das Sitzungsziel weitgehend erreicht ist. Folge-Befehle mit Zweck: `/apptrellis:approve` (Prüfbericht, Freigabe des Entwurfs), danach `/apptrellis:prototype` (nur wenn die Projektkonfiguration einen Prototyp vorsieht) oder `/apptrellis:build` (Umsetzung), `/apptrellis:tech-add` (fehlender Technologie-Skill), `/apptrellis:status`.

## Ergebnisse

| Datei | Phasenschritt |
|---|---|
| `docs/02-technical/technology-recommendation.md` | `technology` |
| `docs/02-technical/data-model.md`, `component-catalog.md`, `design-basis.md`, `security.md` | `design-foundation` |
| `docs/02-technical/access-model.md`, `config/permissions.yaml` | `design-foundation` (bei mehr als einer fachlichen Rolle) |
| `docs/02-technical/modules/` und `config/modules/`, `config/components/`, `config/app.yaml` | `modules` (Module), `design-foundation` (`config/components/`, `config/app.yaml`) |
| `docs/02-technical/mockups/` | `components/` je Baustein (`component-mockups`); `surfaces/` je Oberfläche und die Übersicht `index.html` (`surface-mockups`) |
| `docs/00-project/decisions.md`, `gaps-and-exceptions.md`, `open-questions.md` | `DEC` (Technologie, Gestaltung u.a.), `EXC`, Fragen |
| neue Version der fachlichen Spezifikation | nur bei Änderungen aus Vormerkungen |

Rückbericht an den Projektleiter im Gespräch: Stand, Ergebnis von `check_config.py`, offene und zurückgestellte Fragen, Folge-Befehle.

## Regeln und Grenzen

* Es gelten `rules/core-rules.md`, `rules/security-baseline.md`, `rules/conversation.md`, `rules/review.md`, das Regelwerk und `ways-of-working.md`.
* Documentation First, Configuration Second, Code Third: Der Befehl schreibt keinen Code in `src/` oder `prototype/`.
* Jede Regel nur einmal festlegen: Bausteine einmal gebaut; Rechte einmal festgelegt und an einer Stelle durchgesetzt; Module verweisen und konfigurieren nur.
* Der Koordinator beauftragt keine weitere Prüfung, nur weil die erste nichts ergeben hat (Kein Nachfassen).
* Befunde, deren Behebung das Verhalten für den Nutzer ändert, legt er vor; Entscheidungsvorlagen stehen in einer Datei.
* Aufträge an Fachexperten nach `rules/delegation.md`: Pflichtlektüre getrennt von Nachschlagedateien, geltende Regeln einschließlich Regelentscheidungen und Ausnahmen, Projektkonfiguration; die Pflichtlektüre aus dem Plugin steht in der Datei des Fachexperten, der Auftrag führt nur Projektdateien auf; Rückbericht nennt die gelesenen Dateien.
* Die Empfehlung berücksichtigt nur für das Projekt zulässige Plattformen und Zugänge.
* Zugangsdaten und Secrets nie in Repo, Chat oder Log.

## Modellklasse und Werkzeuge

* Fachexperten: `solution-architect` (hoch), `technology-expert` (mittel, mehrfach parallel), `spec-author` (hoch), `access-designer` (hoch), `design-advisor` (mittel, nur bei Bedarf für die Design-Grundlage), `ui-designer` (mittel); über `approve`: `independent-reviewer` (hoch).
* Werkzeuge (Plattformbegriffe): Datei lesen und schreiben, Rückfrage mit Optionen, Fachexperten beauftragen (parallel und fortsetzend), Befehl ausführen (`tools/check_config.py`), Browser (Rendern von Mockups), Recherche der offiziellen Dokumentation durch die Technologie-Experten.

## Abnahme

1. Ohne freigegebene fachliche Spezifikation (Tor `functional-spec`) beginnt der Befehl keinen Entwurf, sondern meldet die fehlende Voraussetzung.
2. Die Technologie-Empfehlung entspricht der Variante von `technology-recommendation`, nennt nur zulässige Plattformen und Zugänge und vergleicht Kosten mit dem Kostenrahmen; die Entscheidung des Projektleiters ist als `DEC` protokolliert; vor ihr entsteht keine Datei der Grundlagen.
3. Bei einem Plattformvergleich werden `technology-expert`-Aufträge je Technologie parallel erteilt; fehlt ein Skill, wird `/apptrellis:tech-add` vorgeschlagen.
4. `data-model.md` entsteht vor allen Dokumenten, die darauf verweisen.
5. `component-catalog.md` nennt zu jeder Regel ihre Ebene; Regeln der Ebene „Modul“ verweisen auf `EXC` oder `DEC`; zu jedem Baustein gibt es eine Definition unter `config/components/`.
6. Bei mehr als einer fachlichen Rolle existieren `access-model.md` und `config/permissions.yaml` mit Matrix und Sichtbarkeitsbereichen und mit Testfällen je Rolle, Objekt, Operation und je Bereich diesseits und jenseits der Grenze.
7. `tools/check_config.py` läuft in `design`; die Konfiguration ist vor der Freigabe befundfrei: kein unbekannter Baustein oder Schlüssel auf irgendeiner Ebene, jede Ansicht und Aktion verweist auf eine definierte Regel, jede genannte Rolle, Operation und jeder Bereich ist definiert.
8. Module enthalten nur Konfiguration und Verweise; Sonderregeln verweisen auf `EXC` oder `DEC`.
9. Jede Vormerkung aus `design-notes.md` und jede Anforderung „Entscheidung im Entwurf“ ist entschieden und in der technischen Spezifikation eingearbeitet.
10. Mockups der grundlegenden Bausteine liegen dem Projektleiter vor der Modul- und Oberflächenarbeit zur Freigabe vor; Oberflächen-Mockups verwenden nur freigegebene Bausteine, sind nach Lebenszyklus geordnet und nennen Lebenszyklus und `REQ`-IDs.
11. Der Umfang der Mockups entspricht `design-mockups` (H und T alle; E mit Zuständen leer, Fehler, fehlendes Recht; `reduced` nur mit `DEC`).
12. Mockup-Fachexperten haben ihr Ergebnis im Browser gerendert und geprüft und berichten, was geprüft wurde.
13. Der Umfang des technischen Entwurfs entspricht `technical-design` (H, T, E laut Konzept).
14. Der Befehl schreibt keinen Code und setzt keinen Freigabestand.
15. Nach den Oberflächen-Mockups nennt der Befehl dem Projektleiter zuerst die Übersicht `docs/02-technical/mockups/index.html` und fragt danach, ob er selbst prüft oder ein Fachexperte; eine von der Projektkonfiguration vorgeschriebene Prüfung bleibt bestehen (W-18).
16. Eröffnung, Sitzungsziel und Folge-Befehle sind vorhanden.

## Annahmen und offene Punkte

* Annahme: Die Modulaufteilung schlägt der Koordinator vor und der Projektleiter bestätigt (die Quellen nennen „je Modul“, aber keine Festlegung des Moduls).
* Annahme: Der `access-designer` arbeitet nach dem Datenmodell, da das Rechtemodell auf Objekte Bezug nimmt.
* Erledigt (B-02, W-17): Baustein- und Oberflächen-Mockups sind eigene Phasenschritte (`component-mockups`, `surface-mockups`) und werden über `/apptrellis:approve` freigegeben; die Teilfreigabe einzelner Dateien entfällt.
* Annahme (W-18): Die Entscheidung des Projektleiters, wer die Oberflächen prüft, gilt für diesen Durchlauf; sie wird an `approve` übergeben und nicht protokolliert.
* Offen: Format der Baustein-Definitionen unter `config/components/` und von `config/permissions.yaml` (KI-Umsetzung 9, Nr. 10 und 11).
* Offen: Umsetzung der Zugriffsschicht und der Bausteine je Technologie (in den Technologie-Skills).
* Erledigt: Prüflisten je Art des Ergebnisses (KI-Umsetzung 9, Nr. 12) liegen in TPL-08 vor.
* Offen: Kein Fachexperte ist ausdrücklich für `design-notes.md` der Phase 2 oder `security.md` benannt; hier dem `spec-author` zugeordnet.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-06 (`approve` hält bei zurückgestellten Fragen an), B-02 (Teilfreigaben über `approve`), B-13 (technische Rolle), B-14 (`access-model.md` nur bei mehr als einer Rolle) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Aufträge nach `rules/delegation.md` und `rules/agent-contract.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.3.0 | 2026-12-16 | W-18: Übersicht der Oberflächen-Mockups zuerst an den Projektleiter, Prüfung durch Fachexperten erst nach seiner Entscheidung; W-17: Freigabe je Phasenschritt, kein Status im Dokumentkopf; Mockups des Entwurfs getrennt nach `mockups/components/` und `mockups/surfaces/`; freigegeben durch den Projektleiter |
