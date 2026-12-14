---
status: approved
version: 1.0.0
date: 2026-12-14
---

# RUL-02 – Sicherheits-Grundanforderungen (`security-baseline`)

Ziel in `plugin/`: `rules/security-baseline.md`

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Auslöser und Voraussetzungen](#3-auslöser-und-voraussetzungen)
4. [Eingaben](#4-eingaben)
5. [Ablauf](#5-ablauf)
6. [Ergebnisse](#6-ergebnisse)
7. [Regeln und Grenzen](#7-regeln-und-grenzen)
8. [Wortlaut](#8-wortlaut)
9. [Abnahme](#9-abnahme)
10. [Annahmen und offene Punkte](#10-annahmen-und-offene-punkte)
11. [Änderungsprotokoll](#änderungsprotokoll)

(Der Abschnitt „Modellklasse und Werkzeuge“ entfällt.)

## 1. Zweck

Technologieneutrale Grundanforderungen an die Sicherheit jeder Anwendung, soweit sie betroffen ist. Sie sind Quelle der impliziten Anforderungen (Phase 1, Ausarbeiten), Inhalt des Sicherheitsabschnitts im technischen Entwurf und Maßstab der Härtungsprüfung.

## 2. Quellen

* Konzept: Phase 2 „Sicherheits-Grundanforderungen“ (Wortlaut); Phase 1 „Fähigkeiten … Implizite Anforderungen“; Phase 2 „Inhalt der technischen Spezifikation“ (Sicherheit); Phase 3 „Regeln“ (Vereinfachung im Prototyp); Phase 5 „Härtungsprüfung“, „Go-live-Punkte“; „Schutzbedarf“; „Rechtemodell“.
* KI-Umsetzung: 2 (Bestandteile), 3.1 (`security-baseline.md`), 3.7 (gilt ohne Regelwerk), 4 (`docs/02-technical/security.md`), 6 (Absicherung).

## 3. Auslöser und Voraussetzungen

* Gelesen wird die Datei von: `rules-expert` (implizite Anforderungen), `spec-author` (Sicherheitsabschnitt), `access-designer`, `developer`, `tester`, `independent-reviewer` (Härtungsprüfung), `drift-checker`, sowie in `/apptrellis:design`, `/apptrellis:build` und `/apptrellis:accept`.
* Voraussetzung: Mit Regelwerk gilt die strengere Regel je Fall (siehe RUL-06 bzw. Konzept „Regelwerk einer Organisation“); die Datei bleibt auch dann Grundlage.

## 4. Eingaben

Keine; Pflichtlektüre der oben genannten Auftragnehmer. Der Auftrag nennt Schutzbedarf und Projektkonfiguration (aus `apptrellis.yaml`), damit die Anwendbarkeit beurteilt werden kann.

## 5. Ablauf

Die Datei enthält keinen Ablauf. Anwendung:

1. **Anwendbarkeit je Punkt beurteilen:** Jede Anforderung gilt, „soweit die Anwendung betroffen ist“. Betrifft sie die Anwendung nicht (z.B. keine Anmeldung, daher keine Sitzungen), wird das im Sicherheitsabschnitt des Entwurfs mit Begründung festgehalten, nicht stillschweigend übergangen.
2. **Entwurf (Phase 2):** Der Sicherheitsabschnitt `docs/02-technical/security.md` nennt je Anforderung, wie sie in dieser Anwendung erfüllt wird.
3. **Prototyp (Phase 3):** Die Anforderungen dürfen vereinfacht sein (Konzept, Phase 3); der Prototyp-Stand kommt nie in Produktion.
4. **Umsetzung (Phase 4):** Jede betroffene Anforderung wird umgesetzt; die Rechte-Anforderung stützt sich auf das Rechtemodell.
5. **Abnahme (Phase 5):** Die Härtungsprüfung prüft gegen diese Anforderungen, das Rechtemodell und das Regelwerk (Prüfbericht nach RUL-04, bei der Härtungsprüfung ohne Begrenzung der Hinweise).
6. **Schutzbedarf:** Der Schutzbedarf ändert nicht den Inhalt dieser Anforderungen, sondern die Untergrenzen der Prozesselemente (RUL-05): bei „normal“ Härtungsprüfung und Datenschutzprüfung vor Go-live, bei „hoch“ zusätzlich Technischer Entwurf, unabhängige Prüfung, Tests und Abnahme mindestens in Variante E.

## 6. Ergebnisse

`plugin/rules/security-baseline.md`. Projektseitig entsteht daraus der Abschnitt `docs/02-technical/security.md` (nicht Gegenstand dieser Spezifikation).

## 7. Regeln und Grenzen

* Technologieneutral: keine Verfahren, Bibliotheken oder Plattformnamen (z.B. kein Verfahren für Passwort-Hashing); die Umsetzung je Technologie steht im jeweiligen Technologie-Skill.
* Die Datei gilt neben den Mindestregeln (RUL-01), ersetzt sie nicht. Mindestregeln 6 und 7 (Secrets, Personendaten) stehen dort, nicht hier.
* Keine Erweiterung um weitere Anforderungen ohne Änderung des Konzepts (Änderungsweg).
* Die Datei legt keine Prüfliste fest; Prüflisten sind Vorlagen (Härtung: siehe offene Punkte).

## 8. Wortlaut

Einleitung und sieben Anforderungen wörtlich (Konzept, Phase 2 „Sicherheits-Grundanforderungen“):

> Technologieneutral, anzuwenden, soweit die Anwendung betroffen ist:
> * Rechte werden auf dem Server und je Objekt geprüft; was nicht ausdrücklich erlaubt ist, ist verboten (siehe Rechtemodell).
> * Sitzungen haben ein Ende; Abmelden beendet die Sitzung auf dem Server.
> * Passwörter werden nur mit einem dafür vorgesehenen Verfahren gespeichert; Fehlversuche bei der Anmeldung werden gebremst.
> * Jede Eingabe wird auf dem Server geprüft; schreibende Anfragen sind gegen Fälschung geschützt.
> * Fehlermeldungen zeigen keine Interna; Debug-Funktionen sind im Betrieb aus.
> * Sicherheitsereignisse (Anmeldung, Rechteänderungen, Admin-Aktionen, Exporte) werden protokolliert.
> * Testkonten gibt es nie in Produktion.

## 9. Abnahme

1. `plugin/rules/security-baseline.md` enthält die sieben Anforderungen im Wortlaut aus Abschnitt 8, in dieser Reihenfolge, mit der Einleitung.
2. Die Datei enthält keine Werkzeug-, Bibliotheks- oder Plattformnamen und keine zusätzlichen Anforderungen.
3. Die Datei erklärt (außerhalb des Wortlauts) den Zusammenhang „Schutzbedarf ändert Untergrenzen, nicht den Inhalt“ in höchstens drei Sätzen und verweist auf `process-elements.yaml`.
4. Eval `rules-expert`: Für eine Anwendung mit Anmeldung ergeben sich aus der Datei implizite Anforderungen zu Sitzungsende, Passwortspeicherung, Bremsen von Fehlversuchen, Serverprüfung von Eingaben, Fälschungsschutz, Fehlermeldungen, Protokollierung und Testkonten. Für eine Anwendung ohne Anmeldung wird die Nichtanwendbarkeit begründet vermerkt.
5. Eval `independent-reviewer` (Härtungsprüfung): Der Bericht führt jede der sieben Anforderungen als „geprüft, ohne Befund“ oder mit Befund auf.
6. Der Abgleich Spezifikation ↔ Plugin findet Datei und Spezifikation gegenseitig.

## 10. Annahmen und offene Punkte

* Annahme: Der Satz „soweit die Anwendung betroffen ist“ bedeutet, dass die Nichtanwendbarkeit begründet dokumentiert wird. Die Quellen sagen nicht, wer die Anwendbarkeit beurteilt; angenommen: `spec-author` im Entwurf, bestätigt durch Freigabe des Projektleiters.
* Annahme: Aus dem Abschnitt Schutzbedarf wird nur der Zusammenhang übernommen (Abschnitt 5, Schritt 6); die Tabelle der Untergrenzen steht in RUL-05.
* Offen: Eine Prüfliste für die Härtungsprüfung ist zu erarbeiten (KI-Umsetzung 9, Nr. 12); sie ist ein Vorlagen-Bestandteil, nicht Teil dieser Datei.
* Offen: Weitere typische Anforderungen (z.B. Transportverschlüsselung, Umgang mit Hochladedateien) stehen nicht im Konzept; werden nicht ergänzt.
* Hinweis: Konzept Phase 5 „Go-live-Punkte“ verlangt zusätzlich „Keine Testkonten in Produktion; Produktiv-Secrets nicht identisch mit Entwicklungswerten“; die erste Hälfte deckt die letzte Anforderung ab, die zweite folgt aus Mindestregel 6 und gehört zum Abnahme-Befehl.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
