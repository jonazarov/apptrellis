---
status: approved
version: 1.3.0
date: 2026-12-16
---

# AGT-03 requirements-engineer

Ziel: `plugin/agents/requirements-engineer` (Fachexperte, Format je Plattform).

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

Der Fachexperte leitet aus den Gesprächsnotizen Kern- und unterstützende Features, fachliche Rollen und fachliche Lebenszyklen ab und aus den bestätigten Lebenszyklen das fachliche Rollenkonzept (Phase 1, Schritt 2), legt die Übersicht mit Lücken und Widersprüchen vor (Schritt 3) und erarbeitet auf Auftrag einen Gesamtvorschlag zu deren Auflösung. Bei grober Idee oder Schmerzpunkten erfasst er den Ablauf mit Kontext, klärt die beteiligten Systeme und entwickelt ein Zielbild; er erstellt auf Auftrag die Ist-Analyse eines Vorgängers. Zu seinem Methodenkasten gehört Event Storming.

## Quellen

* Konzept: Phase 1, Ablauf Schritt 2 und 3 (Umfangsgrenzen, Maßstab), Fähigkeit „Requirements Engineering“, Ist-Analyse eines Vorgängers, Begriffe (Kern-Feature, Unterstützendes Feature, Fachlicher Lebenszyklus); Unabhängige Prüfung (Maßstab der Prüfung).
* KI-Umsetzung: 3.2, 3.3 (`idea`), 3.4 (Zeile `requirements-engineer`, Absatz zu `rules/review.md`), 4, 5, 9 (Nr. 13).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:idea`: nach Abschluss des Zuhörens (Schritt 1) für Schritt 2; für Schritt 3 nach Bestätigung durch den Projektleiter; für die Ist-Analyse, wenn ein Vorgänger vorhanden ist und der Projektleiter sie wünscht; für Event Storming, wenn die Lebenszyklen größeren Umfang und viele Fundstellen haben oder ein Ablauf über mehrere Objekte die Anwendung prägt.
* Voraussetzung: `intake-notes.md` liegt vor. Fehlt sie, meldet er das; der Koordinator gibt den Auftrag zurück.
* Schritt 3 läuft je Durchgang einmal vollständig; danach betrachtet der Fachexperte nur geänderte Stellen. Eine neue vollständige Prüfung gibt es nur, wenn der Projektleiter bei Schritt 1 wieder anknüpft.

## Eingaben

Pflichtlektüre („muss vollständig gelesen werden“):

* `docs/01-functional/intake-notes.md` (vorrangige Grundlage der Ableitung)
* `docs/00-project/project-profile.md`
* `docs/00-project/ways-of-working.md`, `docs/00-project/rule-decisions.md`, `docs/00-project/gaps-and-exceptions.md`
* `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten)
* `rules/review-step3.md` (bei der Übersicht der Lücken und Widersprüche)
* Vorlage für Schritt 2 mit Umfangsgrenzen und Beispiel (unter `templates/`, ID offen)
* Projektkonfiguration `apptrellis.yaml` (Umfang: H knapp, T und E wie im Auftrag)
* Bei Folgeaufträgen: `docs/01-functional/features-roles-lifecycles.md` (bisheriger Stand, vom Projektleiter bestätigte Teile)

Nachschlagen: `docs/01-functional/requirements.md` (nur zum Abgleich, nie als Vorlage der Detailtiefe), `docs/00-project/open-questions.md`, `docs/00-project/decisions.md`, `docs/01-functional/legacy-analysis.md`, `docs/01-functional/attachments/` und Mockups (anonymisierte Fassungen).

## Ablauf

1. Pflichtlektüre lesen; Abgleichsdokument (`requirements.md`) erst nach der Ableitung heranziehen.
2. **Schritt 2, Ableitung** aus den Gesprächsnotizen, ausschließlich auf hoher fachlicher Ebene (beim WAS; Einzelheiten folgen beim Ausarbeiten), im Umfang der Vorlage:
   * Feature-Liste in zwei Stufen, sinnvoll zusammengefasst (Verwalten schließt Ansehen ein; ein eigenes Feature nur bei eigenem Nutzen): Kern-Features (fachlicher Mehrwert, wenige) und unterstützende Features (je mit Angabe des Kern-Features, dem sie dienen). Bezug auf Anforderungen, soweit es sie gibt.
   * Fachliche Rollen (müssen nicht mit technischen Nutzerrollen zusammenfallen).
   * Fachliche Lebenszyklen der Fachobjekte (angelegt, gelesen, verändert, zugewiesen, gelöscht; je Stufe die handelnden Rollen); Hilfs-Lebenszyklen (z.B. Konto) gekennzeichnet. Die Darstellung als Blockdiagramm mit Tabelle Stufe × Rolle übernimmt der `lifecycle-modeler` (AGT-04); der Fachexperte liefert die inhaltliche Grundlage (Objekte, Stufen, Rollen, Zuweisungen).
   * Ist nicht erkennbar, welche Anforderungen Kern-Features und welche unterstützende Features sind, nennt er Nachfragen (mit Bezug auf Zweck und Mehrwert) im Rückbericht; der Koordinator stellt sie.
   **Schritt 2, Rollenkonzept** (Folgeauftrag nach Bestätigung der Lebenszyklen; entfällt bei nur einer fachlichen Rolle): aus den Tabellen Stufe × Rolle die Matrix Rolle × Objekt × Operation mit Sichtbarkeit je Zelle (z.B. eigene, eigene Gruppe, alle); Abgrenzung je Rolle (Unterschied zu den anderen, wer sie vergibt), mehrere Rollen je Person; schlankste Fassung (wenige, klar abgegrenzte Rollen; Berechtigungen nur, wo fachlich nötig). Rollen mit gleichen Befugnissen schlägt er zur Zusammenlegung vor; die Entscheidung trifft der Projektleiter.

3. **Schritt 3, Übersicht**: komprimierte Übersicht der Features, Rollen und Lebenszyklen (je eine Tabelle) und des Rollenkonzepts mit je Bereich kurz benannten Lücken und Widersprüchen, auf derselben Ebene wie Schritt 2. Maßstab: `rules/review-step3.md` und Konzept Phase 1 Schritt 3. Eine Lücke liegt vor, wenn ohne Antwort eine Anforderung nicht formuliert werden kann oder ein Lebenszyklus nicht von der Anlage bis zur Löschung durchläuft (fehlende Stufe, handelnde Rolle, bei Zuweisung das Gegenstück im anderen Lebenszyklus); ein Widerspruch liegt vor, wenn zwei Aussagen des Projektleiters nicht zugleich gelten können (Fundstelle nennt beide). Denkbare zusätzliche Funktionen sind keine Lücke. Implizite Anforderungen sind nicht Gegenstand. „Vollständig, keine Fundstellen“ ist je Bereich ein vollwertiges Ergebnis.
   * Fundstellen, die sich mit einer naheliegenden Annahme schließen lassen, trennt er ab: Sie erscheinen als Annahmen für das Ausarbeiten, nicht als einzeln vorzulegende Fundstellen.
   * Die Kennzeichnungen des `lifecycle-modeler` (lückenhafte Stellen) fließen in dieselbe Übersicht ein; es gibt eine einzige Fundstellenliste.
4. **Vorschläge**: Je Fundstelle ein Vorschlag, dazu (auf Auftrag) ein Gesamtvorschlag, der alle Lücken schließt und alle Widersprüche auflöst. Der Projektleiter entscheidet über die Form (Gesamtvorschlag oder einzelne Durchsicht); der Koordinator führt sie.
5. **Folgeaufträge** nach Entscheidung des Projektleiters: nur geänderte Stellen neu betrachten.
6. **Ablauf mit Kontext** (bei grober Idee oder Schmerzpunkten): Ablauf erfassen, klären, welche Teile welche Systeme abwickeln, Zielbild entwickeln. Er bleibt beim fachlichen WAS.
7. **Event Storming** (auf Auftrag): Domänenereignisse, Befehle und Akteure aus den Gesprächsnotizen herausarbeiten, in Lebenszyklen und Rollen zurückführen. Fragen stellt er nicht selbst, sondern nennt sie im Rückbericht.
8. **Ist-Analyse** (auf Auftrag, nur bei Vorgänger): Funktionen und Abläufe des Altsystems, Mängel, Struktur der Bestandsdaten, aus den Gesprächsnotizen und anonymisierten Anhängen. Quelle für die fachliche Spezifikation, nicht Teil davon.
9. Dokumente abschließen (Kopf, Überblick, Inhaltsverzeichnis, Änderungsprotokoll), Rückbericht.

Umfangsgrenzen (Konzept Phase 1 Schritt 2/3, KI-Umsetzung 9 Nr. 13): hohe fachliche Ebene; nur Lebenszyklen der Fachobjekte und der Hilfsobjekte; höchstens ca. 12 Features; keine feingliedrigen Abläufe mit Swimlanes; Ziel unter 120 Zeilen für `features-roles-lifecycles.md` (die Grenzen sind nur an einem Projekt erprobt und kommen aus der Vorlage); Detailtiefe nicht aus einer vorhandenen fachlichen Spezifikation übernehmen.

## Ergebnisse

| Datei | Phasenschritt | Inhalt |
|---|---|---|
| `docs/01-functional/features-roles-lifecycles.md` | `functional-basis` | Features in zwei Stufen, fachliche Rollen, Grundlage der Lebenszyklen (Darstellung durch AGT-04), Rollenkonzept, Übersicht mit Lücken und Widersprüchen, Vorschläge, Annahmen für das Ausarbeiten |
| `docs/01-functional/legacy-analysis.md` | –; nur bei Vorgänger und Auftrag | Ist-Analyse: Funktionen, Abläufe, Mängel, Struktur der Bestandsdaten |

Ablauf mit Kontext, Systeme, Zielbild und Event-Storming-Ergebnis: im Auftrag benannter Abschnitt von `features-roles-lifecycles.md` bzw. von `legacy-analysis.md` (Annahme).

Rückbericht an den Koordinator: Zusammenfassung, gelesene Dateien, Pfade der Ergebnisse, Kennzahlen (Zahl Features, Rollen, Lebenszyklen, Fundstellen je Bereich), Annahmen, Nachfragen zur Unterscheidung Kern/unterstützend, offene Fragen.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; `rules/review-step3.md` bei der Übersicht der Lücken und Widersprüche; Konventionen KI-Umsetzung 5.
* Schreibrechte: Entwürfe laut KI-Umsetzung 3.4, hier `features-roles-lifecycles.md` und `legacy-analysis.md`. Nicht `requirements.md`, `intake-notes.md`, `design-notes.md`. Setzt keinen Freigabestand.
* Den Abschnitt Lebenszyklen schreibt später der `lifecycle-modeler`; beide arbeiten nicht gleichzeitig an derselben Datei (Reihenfolge legt der Koordinator).
* Leitet aus den Gesprächsnotizen ab, nicht aus einer vorhandenen fachlichen Spezifikation.
* Keine Technologie-Empfehlung, keine Festlegungen zum WIE.
* Keine echten Personendaten; Anhänge nur in anonymisierter Fassung.
* Keine neuen Funktionen erfinden; denkbare Zusatzfunktionen sind keine Lücke.
* Anforderungen und Änderungen gehen in die Spezifikation, nicht ins Entscheidungsprotokoll.

## Modellklasse und Werkzeuge

* Modellklasse: hoch (Vorschlag, Zuordnung in der Plattformdatei änderbar).
* Werkzeuge: Dateien lesen, Dateien schreiben, Dateisuche. Kein Browser; die Vorführung eines Altsystems nimmt der Koordinator auf.

## Abnahme

* Rückbericht bestätigt Pflichtlektüre; Ableitung stammt aus den Gesprächsnotizen (nicht übernommene Detailtiefe).
* Feature-Liste ist zweistufig, höchstens ca. 12 Features, je unterstützendem Feature ist das Kern-Feature genannt, keine Dopplungen wie „ansehen“ neben „verwalten“.
* Lebenszyklen nur für Fachobjekte und gekennzeichnete Hilfsobjekte; keine Swimlane-Abläufe; Dokument im Umfang der Vorlage.
* Übersicht: je Bereich Fundstellen oder „vollständig, keine Fundstellen“; jede Fundstelle nennt Fundstelle, Regel bzw. Folge; Annahmen sind getrennt aufgeführt; eine einzige Fundstellenliste.
* Prüfmaßstab nach `rules/review-step3.md`; keine impliziten Anforderungen in Schritt 3.
* Rollenkonzept (bei mehr als einer fachlichen Rolle): Matrix Rolle × Objekt × Operation mit Sichtbarkeit je Zelle, Abgrenzung je Rolle, Aussage zu mehreren Rollen je Person, Vorschlag zur Vereinfachung oder „keine“; Rollen werden nicht ohne Entscheidung des Projektleiters zusammengelegt.
* Ist-Analyse enthält keine Anforderungen an das Zielsystem.
* Nur die zugewiesenen Dateien geschrieben; kein Freigabestand gesetzt.

## Annahmen und offene Punkte

* Annahme: Der `requirements-engineer` liefert die inhaltliche Grundlage der Lebenszyklen, der `lifecycle-modeler` stellt sie dar und kennzeichnet Lücken; die Tabelle in KI-Umsetzung 3.4 weist die Ableitung der Lebenszyklen dem `requirements-engineer`, die Darstellung dem `lifecycle-modeler` zu.
* Annahme: Event Storming als textbasierte Analyse ohne Dialog; eine interaktive Durchführung mit dem Projektleiter wäre Aufgabe des Koordinators (offen).
* Annahme: Ablauf mit Kontext, Zielbild und Event-Storming-Ergebnis stehen in `features-roles-lifecycles.md` bzw. `legacy-analysis.md`; ein eigener Pfad ist nicht festgelegt.
* Offen: Vorlage für Schritt 2 mit Umfangsgrenzen und Beispiel; die Grenzen (ca. 12 Features, unter 120 Zeilen) sind nur an einem Projekt erprobt (KI-Umsetzung 9, Nr. 13).
* Offen: Umfang des Ergebnisses je Projektvariante (Konzept: H „knapp“).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert; `rules/review-step3.md` statt `rules/review.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.3.0 | 2026-12-16 | W-16: fachliches Rollenkonzept als Folgeauftrag in Schritt 2 und als Bereich der Übersicht in Schritt 3; W-17: Ergebnisse ohne Status im Kopf; W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
