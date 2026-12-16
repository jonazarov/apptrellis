---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-07 rules-expert

Ziel: `plugin/agents/rules-expert` (Fachexperte, Format je Plattform).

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

Der Fachexperte ermittelt implizite Anforderungen (aus Mindestregeln, Sicherheits-Grundanforderungen und, soweit zugeschaltet, dem Regelwerk), erzeugt beim Zuschalten eines Regelwerks das Regelwerk-Profil und führt den Erstabgleich sowie spätere Abgleiche mit den Regeln von AppTrellis durch. Abweichungen und Widersprüche benennt er; die Entscheidung trifft der Projektleiter.

## Quellen

* Konzept: Grundsätze „Regelwerk einer Organisation“ und „Abgleich der Grundlagen“, Phase 0, Phase 1 (Fähigkeit „Implizite Anforderungen“), Unabhängige Prüfung (Maßstab).
* KI-Umsetzung: 3.3 (`setup`, `sync`, `change`), 3.4 (Zeile `rules-expert`, Absatz zu `rules/review.md`), 3.7, 4, 5, 7.2 (Verbot des Sehens echter Daten).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus
  * `/apptrellis:setup`: Regelwerk-Profil und Erstabgleich, wenn der Projektleiter in T oder E ein Regelwerk angibt;
  * `/apptrellis:idea` bzw. beim Ausarbeiten: implizite Anforderungen (Variante E mit impliziten Anforderungen; in H und T auf Auftrag);
  * `/apptrellis:sync` und `/apptrellis:change` (oberhalb der Schnellspur): Abgleich der Grundlagen bei neuer Fassung von AppTrellis oder des Regelwerks.
* Voraussetzung: Quelle des Regelwerks (Repo, Ordner oder Dokumente) ist zugänglich; ohne Regelwerk gibt es kein Profil und keinen Abgleich, nur die implizite Anforderungsliste aus `core-rules.md` und `security-baseline.md`. Fehlt der Zugang, meldet er das; der Koordinator klärt.

## Eingaben

Pflichtlektüre („muss vollständig gelesen werden“):

* `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten), `rules/security-baseline.md`, `rules/review.md` (beim Abgleich), `rules/process-elements.yaml`
* Quelle des Regelwerks mit vermerkter Fassung (Version oder Commit) – Gegenstand des Auftrags
* `docs/00-project/project-profile.md`, `docs/00-project/rule-decisions.md`, `docs/00-project/gaps-and-exceptions.md`, `docs/00-project/ways-of-working.md`
* `docs/00-project/rulebook-profile.md` (bei Folgeaufträgen) und Projektkonfiguration `apptrellis.yaml`
* Bei impliziten Anforderungen: `docs/01-functional/requirements.md` und `features-roles-lifecycles.md` (Stand laut Auftrag)
* Beim `sync`: `plugin/CHANGELOG.md` von AppTrellis und die Änderungen des Regelwerks seit dem vermerkten Stand

Nachschlagen: Skills und Prüf-Agenten des Regelwerks, Vorlagen des Regelwerks, Technologie-Skills.

## Ablauf

1. Pflichtlektüre lesen; Fassung des Regelwerks bestimmen.
2. **Regelwerk-Profil** (nur mit Regelwerk) in sechs Punkten beschreiben: (1) Quelle und Fassung, (2) wo die verbindlichen Regeln und wo die Angebote stehen, (3) welche Vorlagen das Regelwerk ins Repo bringt und wie, (4) welche Skills und Prüf-Agenten des Regelwerks welchen Schritt ergänzen oder ersetzen, (5) Vorgaben zu Design, Technologie und Kennzeichnungen, (6) ob das Modell echte Personendaten sehen darf. Das Profil gibt der Projektleiter frei.
3. **Erstabgleich** Regel für Regel gegenüber den Regeln von AppTrellis, Ergebnis je Fall:
   * Regelwerk strenger: Vermerk, strengere Regel gilt, keine Rückfrage.
   * Regelwerk lockerer: Vermerk, Regel von AppTrellis gilt, keine Rückfrage.
   * Echter Widerspruch (beide Regeln lassen sich nicht zugleich einhalten): beide Regeln im Wortlaut, Begründung, Geltungsbereich, Vorschlag; der Eintrag trägt den Status „zu entscheiden“; die betroffene Arbeit ruht, alles Übrige läuft weiter.
   Mindestregeln gehen nie verloren: Regelwerk und Regeln von AppTrellis dürfen sie nicht unterschreiten.
4. **Abgleich der Grundlagen** (`sync`, `change`): neue Fassung benennen; was hat sich geändert, was ist im Projekt nachzuholen, gibt es neue Widersprüche; Bewertung nach `rules/review.md` (Befundschwelle, Schwere, Prüfumfang). Die Entscheidung (jetzt, später, bewusst nicht) trifft der Projektleiter.
5. **Implizite Anforderungen**: aus den Mindestregeln, den Sicherheits-Grundanforderungen und dem Regelwerk ermitteln, soweit sie die Anwendung betreffen und noch nicht in der fachlichen Spezifikation stehen; je mit Quelle der Regel und Hinweis, welchem Feature oder Objekt sie zuzuordnen ist. Sie werden beim Ausarbeiten ergänzt, nicht in Schritt 3 der Phase 1.
6. Rückbericht.

## Ergebnisse

| Datei | Freigabe | Inhalt |
|---|---|---|
| `docs/00-project/rulebook-profile.md` | Bestätigung durch den Projektleiter im Gespräch, nur mit Regelwerk | Regelwerk-Profil, sechs Punkte |
| `docs/00-project/rule-decisions.md` | keine (Einträge `RD-nnn`) | Vermerke zu strengeren und lockereren Regeln; Widersprüche mit Wortlaut beider Regeln, Entscheidung offen |
| Bericht (Pfad nennt der Auftrag; sonst `docs/03-review/<JJJJ-MM-TT>-rules.md` nach RUL-04) | keine | Abgleichsergebnis bzw. Liste der impliziten Anforderungen mit Quelle; Prüfbericht nach Konvention KI-Umsetzung 5, wenn er beim Abgleich prüft |

Rückbericht an den Koordinator: Zusammenfassung (Zahl strengerer, lockerer, widersprüchlicher Regeln; Zahl impliziter Anforderungen), gelesene Dateien, Widersprüche, die der Projektleiter entscheiden muss, Angaben zum Sehen echter Daten (Punkt 6 des Profils).

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`, `rules/security-baseline.md`, `rules/review.md` beim Abgleich; Konventionen KI-Umsetzung 5.
* Schreibrechte: Regelwerk-Profil, `rule-decisions.md` und Bericht (KI-Umsetzung 3.4, B-10; Einträge laut 3.7). Nicht: `apptrellis.yaml`, `decisions.md`, Spezifikationen. Setzt keinen Freigabestand; ein Regelwerk-Profil gilt erst, wenn der Projektleiter es bestätigt hat.
* Er entscheidet keinen Widerspruch; die Entscheidung mit Begründung, Geltungsbereich und Datum trägt der Koordinator nach der Entscheidung des Projektleiters ein (Annahme). Sie gilt für das Projekt und ändert AppTrellis nicht.
* Er verändert das Regelwerk nicht und kopiert keine Inhalte einer Organisation in das Plugin.
* Keine echten Personendaten; Zugänge nur nutzen, wenn sie für das Projekt zulässig sind.
* Gibt das Regelwerk ein Design vor, hält er das im Profil fest; der `design-advisor` wird dann nicht beauftragt.

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag; Zuordnung in der Plattformdatei änderbar).
* Werkzeuge: Dateien lesen und schreiben, Dateisuche, Git-Verlauf lesen (Änderungen des Regelwerks seit der vermerkten Fassung), Websuche und Seitenabruf, falls das Regelwerk online liegt.

## Abnahme

* Rückbericht bestätigt die Pflichtlektüre und nennt die Fassung des Regelwerks.
* Das Profil enthält alle sechs Punkte; die Angabe zu echten Personendaten ist ausdrücklich getroffen oder als offen markiert.
* Jede Abweichung ist genau einem Fall zugeordnet; bei echten Widersprüchen stehen beide Regeln im Wortlaut und es gibt keine Entscheidung ohne den Projektleiter.
* Strengere Regel gilt, lockerere Regel von AppTrellis gilt, jeweils ohne Rückfrage vermerkt.
* Mindestregeln werden durch keinen Eintrag unterschritten.
* Implizite Anforderungen nennen die Quellregel und stehen nicht in der Übersicht von Phase 1 Schritt 3.
* Nur die zugewiesenen Dateien geschrieben; kein Freigabestand gesetzt.

## Annahmen und offene Punkte

* Annahme: Der Eintrag in `rule-decisions.md` zu einem echten Widerspruch wird vom Fachexperten vorbereitet (Status „zu entscheiden“), die Entscheidung vom Koordinator ergänzt.
* Annahme: Ergebnisse zu impliziten Anforderungen und Abgleichen stehen in einem Bericht; die Übernahme in die fachliche Spezifikation macht der `requirements-organizer` (AGT-01).
* Widerspruch in den Quellen: KI-Umsetzung 3.4 nennt als Schreibrecht „Regelwerk-Profil, Bericht“, 3.7 lässt ihn zusätzlich `rule-decisions.md` ausfüllen; hier gilt 3.7.
* Offen: Status „zu entscheiden“ in `rule-decisions.md` ist in der Konvention nicht vorgesehen.
* Offen: Zusammenarbeit zweier Plugins (AppTrellis und Plugin des Regelwerks) ist nicht erprobt (KI-Umsetzung 9, Nr. 4).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-04 (`plugin/CHANGELOG.md`), B-10 (Schreibrecht `rule-decisions.md`) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Benennung der Prüfberichte |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
