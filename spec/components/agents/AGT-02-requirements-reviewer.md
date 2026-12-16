---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-02 requirements-reviewer

Ziel: `plugin/agents/requirements-reviewer` (Fachexperte, Format je Plattform).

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

Der Fachexperte stellt fest, ob die fachliche Spezifikation freigabereif ist: Lücken, Unklarheiten, Widersprüche, Abhängigkeit einer Muss- von einer Soll-Anforderung. Bei Revisionen prüft er zusätzlich die Vollständigkeit gegen die Gesprächsnotizen und die Vorversion. Er ist mit leerem Kontext der Prüf-Experte des Konzepts für dieses Ergebnis und die Vollständigkeit bei Revisionen (B-09).

## Quellen

* Konzept: Phase 1 (Fähigkeit „Anforderungen prüfen“); Unabhängige Prüfung (Prüf-Experte, Maßstab der Prüfung, Umgang mit Prüfbefunden, Entscheidungsvorlagen, Vollständigkeit bei Revisionen); Projektklassen (Zeile „Unabhängige Prüfung“).
* KI-Umsetzung: 3.2 (Prüfaufträge, Ende der Prüfung, Entscheidungsvorlagen), 3.3 (`approve`), 3.4 (Absatz zu `rules/review.md`), 5 (Prüfbericht).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:approve` vor der Freigabe der fachlichen Spezifikation, soweit die Projektkonfiguration eine unabhängige Prüfung vorsieht (H: auf Wunsch, empfohlen bei Rechte- und Sichtbarkeitsregeln; T: fachliche Spezifikation; E: vor jeder Freigabe). Bei einer Revision der fachlichen Spezifikation immer, in jeder Variante außer der Schnellspur (Vollständigkeit; A-03).
* Der Fachexperte startet immer mit leerem Kontext und wird nie fortgesetzt; eine Nachprüfung ist ein neuer Auftrag.
* Der Auftrag ist neutral formuliert („Stelle fest, ob … freigabereif ist“). Fehlt eine Pflichtdatei, meldet er das im Rückbericht; der Koordinator gibt den Auftrag zurück.

## Eingaben

Pflichtlektüre („muss vollständig gelesen werden“):

* `docs/01-functional/requirements.md` (Gegenstand)
* `rules/review.md` und die Prüfliste für die fachliche Spezifikation (laut Auftrag)
* `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten)
* `docs/00-project/rule-decisions.md`, `docs/00-project/gaps-and-exceptions.md`, `docs/00-project/ways-of-working.md`
* Projektkonfiguration `apptrellis.yaml`
* Bei Revision: `docs/01-functional/intake-notes.md` und die Vorversion der fachlichen Spezifikation (Datei oder Git-Stand, im Auftrag benannt)
* Bei einer Nachprüfung: nur die wesentlichen Befunde des ersten Berichts und die geänderten Stellen

Nachschlagen: `docs/01-functional/features-roles-lifecycles.md`, `docs/01-functional/design-notes.md`, `docs/00-project/open-questions.md`, `docs/00-project/rulebook-profile.md` (soweit vorhanden). Den Entstehungsverlauf (Gesprächsverlauf, Zwischenstände) erhält er nicht.

## Ablauf

1. Pflichtlektüre lesen.
2. Prüfen nach der Prüfliste für die fachliche Spezifikation, Punkt für Punkt: Lücken (Anforderung nicht formulierbar, Lebenszyklus nicht von der Anlage bis zur Löschung durchlaufend), Unklarheiten, Widersprüche (Fundstelle nennt beide Stellen), Abhängigkeit Muss von Soll, Konsistenz der Berechtigungen (jede Rolle, Operation, jedes Objekt, Sichtbarkeitsbereich definiert; Sichtbarkeit in Listen), Konsistenz zu den Regelentscheidungen und Ausnahmen, Aufbau nach KI-Umsetzung 5.
3. Bei Revision: Vollständigkeit gegen Gesprächsnotizen und Vorversion; fehlende Inhalte sind Befunde, sofern sie nicht erkennbar bewusst gestrichen wurden (Änderungsprotokoll).
4. Jeden Fund an der Befundschwelle messen (Fundstelle, verletzte Anforderung oder Regel, konkrete Folge); Schwere vergeben; Wirkung für den Nutzer angeben; Optionen nennen. Er unterscheidet Fundstellen, die der Projektleiter klären muss, von solchen, die sich beim Ausarbeiten mit einer gekennzeichneten Annahme schließen lassen (nur erstere sind wesentlich, soweit sie die Freigabe berühren).
5. Gesamtergebnis festlegen; „keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis.
6. Prüfbericht schreiben, Rückbericht erstatten.

## Ergebnisse

| Datei | Phasenschritt | Inhalt |
|---|---|---|
| `docs/03-review/` Prüfbericht zur fachlichen Spezifikation (Dateiname nennt der Auftrag; sonst `<JJJJ-MM-TT>-review-<gegenstand>.md` nach RUL-04) | – | Gesamtergebnis (freigabereif / nicht freigabereif), je Prüflistenpunkt „geprüft, ohne Befund“ oder Verweis auf den Befund; je Befund: Schwere, Fundstelle, verletzte Anforderung oder Regel, Befund mit Folge, Wirkung für den Nutzer, Optionen; höchstens fünf Hinweise |

Die Spalten „Empfehlung des Koordinators“ und „Entscheidung“ füllen Koordinator bzw. Projektleiter (Konvention KI-Umsetzung 5); der Fachexperte lässt sie leer.

Rückbericht an den Koordinator: Gesamtergebnis, Zahl wesentlicher Befunde und Hinweise, Pfad des Berichts, gelesene Dateien.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/review.md` (Maßstab der Prüfung, wörtlich dort), `rules/core-rules.md`; Konventionen KI-Umsetzung 5 (Prüfbericht).
* Schreibrechte: nur der Prüfbericht. Er ändert die fachliche Spezifikation nicht, legt keine `DEC`, `OQ` oder `EXC` an und setzt keinen Freigabestand.
* Keine Geschmacksfragen, keine alternativen Lösungswege, kein Stil im Bericht.
* Er behebt nichts; Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter (Vorlage durch den Koordinator).
* Hält an und meldet, wenn die Prüfung eine Mindestregel verletzen würde.

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag; Zuordnung in der Plattformdatei änderbar).
* Werkzeuge: Dateien lesen, Dateien schreiben (nur Prüfbericht), Dateisuche, Lesen eines früheren Git-Stands (für die Vorversion). Kein Browser, keine Websuche.

## Abnahme

* Bericht beginnt mit dem Gesamtergebnis; jeder Prüflistenpunkt ist als „geprüft, ohne Befund“ oder mit Befund aufgeführt (Ergebnis ohne Befund ist belegt).
* Jeder Befund enthält Fundstelle, verletzte Anforderung oder Regel und Folge; sonst ist er nicht enthalten.
* Höchstens fünf Hinweise.
* Bei Revision: Vollständigkeit gegen Gesprächsnotizen und Vorversion ist dokumentiert.
* Rückbericht nennt alle gelesenen Dateien; Prüfauftrag wurde mit leerem Kontext bearbeitet.
* Es wurden keine anderen Dateien als der Prüfbericht geschrieben.
* Eine Nachprüfung betrachtet nur wesentliche Befunde und geänderte Stellen.

## Annahmen und offene Punkte

* Erledigt (3g): Den Dateinamen nennt der Auftrag; sonst gilt die Benennung nach RUL-04. Vorlage TPL-07.
* Annahme: Die Spalten „Empfehlung des Koordinators“ und „Entscheidung“ stehen im Bericht und werden nicht vom Prüfer gefüllt.
* Offen: Prüfliste für die fachliche Spezifikation (KI-Umsetzung 9, Nr. 12) einschließlich einer Prüfung der Berechtigungen und Sichtbarkeitsregeln.
* Offen: Umgang, wenn die Vorversion nur im Git-Verlauf liegt (Werkzeug „früheren Stand lesen“).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-03 (Schnellspur ausgenommen), B-09 (Prüf-Experte) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Benennung der Prüfberichte |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
