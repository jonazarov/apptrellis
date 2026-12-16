---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-01 requirements-organizer

Ziel: `plugin/agents/requirements-organizer` (Fachexperte, Format je Plattform).

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Ablauf](#ablauf)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Modellklasse und Werkzeuge](#modellklasse-und-werkzeuge)
9. [Wortlaut](#wortlaut)
10. [Abnahme](#abnahme)
11. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)

## Zweck

Der Fachexperte ordnet Anforderungen (Listen, lose Texte, Gesprächsnotizen), kategorisiert sie, unterscheidet sie nach fachlicher Rolle, formuliert funktionale Anforderungen als User Story, vergibt IDs und arbeitet so den Entwurf der fachlichen Spezifikation (`requirements.md`) aus (Phase 1, Schritt 5).

## Quellen

* Konzept: Phase 1 (Ablauf Schritt 5, Fähigkeiten „Anforderungen ordnen“ und „Implizite Anforderungen“, Abgrenzung zum WIE, Inhalt der fachlichen Spezifikation, Regeln für die Formulierung); Projektklassen (Zeile „Fachliche Spezifikation“); Querschnittsthemen (Entscheidungsprotokoll, Nachverfolgbarkeit, Freigabestand und Versionierung).
* KI-Umsetzung: 3.2 (Aufträge, Regeln für den Koordinator), 3.4, 4, 5 (Fachliche Spezifikation, IDs, Aufbau, Versionen).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:idea` (Schritt 5 „Ausarbeiten“) sowie bei Revisionen der fachlichen Spezifikation. Mehrere Aufträge dürfen parallel laufen, wenn sie unterschiedliche Features betreffen (Annahme: der Auftrag grenzt die Features ab, damit nicht dieselbe Datei gleichzeitig geändert wird).
* Voraussetzung: Die vom Projektleiter bestätigten Ergebnisse aus Schritt 2 und 3 (`features-roles-lifecycles.md`) und die Gesprächsnotizen (`intake-notes.md`) liegen vor. Fehlt eine Pflichtdatei, arbeitet der Fachexperte nicht mit Annahmen weiter, sondern meldet das im Rückbericht; der Koordinator gibt den Auftrag zurück bzw. liefert nach (KI-Umsetzung 3.2).
* Er setzt nur auf freigegebenen oder ausdrücklich bezeichneten Ständen auf; Entwürfe behandelt er als Entwürfe.

## Eingaben

Pflichtlektüre („muss vollständig gelesen werden“), im Auftrag aufgeführt:

* `docs/01-functional/intake-notes.md`
* `docs/01-functional/features-roles-lifecycles.md`
* `docs/01-functional/requirements.md` (Vorversion, soweit vorhanden)
* `docs/00-project/project-profile.md` (für Abschnitt „Ausgangslage und Ziel“)
* `docs/00-project/ways-of-working.md`, `docs/00-project/rule-decisions.md`, `docs/00-project/gaps-and-exceptions.md`
* `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten)
* Projektkonfiguration `apptrellis.yaml` (im Auftrag übergeben; maßgeblich ist das Prozesselement „Fachliche Spezifikation“)

Nachschlagen: `docs/01-functional/design-notes.md`, `docs/01-functional/legacy-analysis.md`, `docs/01-functional/attachments/` (nur anonymisierte Fassungen), `docs/00-project/open-questions.md`, `docs/00-project/decisions.md`, Bericht des `rules-expert` zu impliziten Anforderungen (AGT-07), Dateien, die der Projektleiter als Listen bereitgestellt hat. Dateien aus `raw/` liest er nie.

Weitere Eingabe: der Auftrag mit Umfang (welche Features, Neuanlage oder Revision) und Zielversion des Dokuments.

## Ablauf

1. Pflichtlektüre lesen; fehlende Datei melden (siehe oben).
2. Quellmaterial ordnen: sortieren, kategorisieren, nach fachlicher Rolle unterscheiden, Dubletten zusammenführen. Gegliedert wird nach Features (Kern-Features zuerst, dann unterstützende Features), vom Allgemeinen zum Besonderen.
3. Anforderungen formulieren: je Anforderung eine ID (`REQ-nnn`, fortlaufend; bei Revisionen bleiben bestehende IDs erhalten), Priorität, Bezug zum Feature und zur fachlichen Rolle. Funktionale Anforderungen stehen, wo sinnvoll, als vereinfachte User Story (siehe Wortlaut). Anforderungen beschreiben das Zielsystem; Bezüge auf ein Altsystem nur, wo inhaltlich nötig (z.B. Bestandsdaten), sonst Verweis auf `legacy-analysis.md`.
4. Abnahmekriterien aufnehmen, soweit die Projektkonfiguration sie vorsieht (Variante T: für Muss-Anforderungen; Variante E: vollständig). Sie stammen aus den Gesprächsnotizen; sie werden nicht erfunden. Fehlen sie, steht die Frage im Rückbericht an den Koordinator (Abnahmekriterien werden beim Erfassen erfragt, nicht nachträglich).
5. Berechtigungen (Abschnitt 7) aus dem fachlichen Rollenkonzept (`features-roles-lifecycles.md`, Abschnitt 4), den Gesprächsnotizen und den fachlichen Lebenszyklen zusammenstellen: welche Rolle welche Operation auf welchem Objekt ausführen darf und welche Datensätze sie sieht. Fehlendes wird als offene Frage gemeldet, nicht ergänzt.
6. Implizite Anforderungen (Mindestregeln, Sicherheits-Grundanforderungen, Regelwerk) übernimmt er in Variante E aus dem Bericht des `rules-expert` und kennzeichnet sie als implizit; in H und T nur, soweit der Auftrag es verlangt (Annahme: Umfang laut Projektkonfiguration).
7. Hängt eine Muss-Anforderung von einer Soll-Anforderung ab, benennt er das im Dokument bzw. Rückbericht.
8. Grenze zum WIE: Technische Detailfragen an einer fachlichen Anforderung erhalten den Vermerk „Entscheidung im Entwurf“. Reine Anforderungen an das WIE (Anordnung, Farbe, Schaltflächen) schreibt er nicht in die Spezifikation, sondern nennt sie im Rückbericht; der Koordinator trägt sie in `design-notes.md` ein.
9. Nicht aufgelöste Lücken: Ist eine Fundstelle mit einer naheliegenden Annahme zu schließen, trifft er sie und kennzeichnet sie im Dokument als Annahme; sonst Rückbericht (offene Frage).
10. Dokument abschließen: Kopf (Version, Datum), Überblick in wenigen Sätzen, Inhaltsverzeichnis mit Sprungmarken, Änderungsprotokoll am Ende.
11. Rückbericht.

Er stellt dem Projektleiter keine Fragen; offene Fragen und Entscheidungen über Funktionen oder das Datenmodell nennt er im Rückbericht. Der Koordinator legt sie vor.

## Ergebnisse

| Datei | Phasenschritt | Inhalt |
|---|---|---|
| `docs/01-functional/requirements.md` | `functional-spec`; neue Version mit Änderungsprotokoll-Eintrag | Fachliche Spezifikation: 1 Ausgangslage und Ziel, 2 Kern- und unterstützende Features, 3 Begriffe, 4 fachliche Rollen, 5 fachliche Lebenszyklen (je mit Blockdiagramm, übernommen aus `features-roles-lifecycles.md`), 6 Anforderungen nach Features, 7 Berechtigungen, 8 nicht-funktionale Anforderungen, 9 Daten; Umfang laut Projektkonfiguration |

Rückbericht an den Koordinator: Zusammenfassung, gelesene Dateien, geänderte Dateien mit Version, Annahmen, offene Fragen (auch Abnahmekriterien und Berechtigungen), Vormerkungen für Phase 2, Entscheidungsfälle zur Grenze Anforderung/Entscheidung.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; die Konventionen aus KI-Umsetzung 5 (Freigabestand, IDs, Aufbau, Versionen, fachliche Spezifikation). `rules/review.md` gilt nicht, da der Fachexperte nicht prüft.
* Schreibrechte: nur der Entwurf der fachlichen Spezifikation. Nie `design-notes.md`, `decisions.md`, `open-questions.md`, `features-roles-lifecycles.md`.
* Setzt keinen Freigabestand.
* Eine Änderung an einem freigegebenen Stand erzeugt eine neue Version.
* Anforderung oder Änderung einer Anforderung geht direkt in die Spezifikation; er legt keine `DEC` an.
* Keine echten Personendaten; Beispiele und Testdaten nur synthetisch.
* Keine neuen Funktionen erfinden; was nicht aus Gesprächsnotizen oder bestätigten Ergebnissen folgt, ist Annahme oder offene Frage.
* Hält an und meldet, wenn eine Aufgabe eine Mindestregel verletzen würde.

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag, im Durchlauf zu erproben; Zuordnung in der Plattformdatei in einer Zeile änderbar).
* Werkzeuge: Dateien lesen, Dateien schreiben (nur Zieldatei), Dateisuche. Kein Browser, keine Websuche, kein Befehlsaufruf.

## Wortlaut

User Story (Konzept, Phase 1 Schritt 5; wörtlich zu übernehmen):

> Als [fachliche Rolle] muss / möchte / brauche ich [Funktion oder Operation], um [Zweck, Nutzen oder Mehrwert].

## Abnahme

* Der Rückbericht nennt alle Pflichtdateien als gelesen; fehlt eine, ist der Auftrag zurückgegeben, nicht mit Annahmen bearbeitet.
* Jede Anforderung hat eine eindeutige `REQ`-ID, Priorität und Feature-Bezug; funktionale Anforderungen mit User Story verwenden die Satzform wörtlich.
* Abschnittsfolge und Kopf entsprechen KI-Umsetzung 5; Überblick und Inhaltsverzeichnis vorn, Änderungsprotokoll am Ende.
* Inhalte aus den Gesprächsnotizen gehen nicht verloren (Vollständigkeitsprüfung gegen `intake-notes.md` und Vorversion durch AGT-02 besteht).
* Keine Festlegungen zum WIE; Bezüge auf ein Altsystem nur wo nötig.
* Nur `requirements.md` wurde geschrieben; kein Freigabestand gesetzt.
* Annahmen sind als solche gekennzeichnet; Abnahmekriterien und Berechtigungen sind nicht erfunden.

## Annahmen und offene Punkte

* Annahme: Prioritätsstufen Muss, Soll, Kann (Konzept nennt nur Muss und Soll).
* Annahme: Der Koordinator überträgt WIE-Vormerkungen aus dem Rückbericht nach `design-notes.md`, da dem Fachexperten dieses Schreibrecht fehlt.
* Annahme: Die Grundausstattung der Pflichtlektüre (`ways-of-working.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `core-rules.md`, Projektkonfiguration) gilt für jeden Fachexperten (KI-Umsetzung 3.2; Konzept, Entscheidungsprotokoll und offene Fragen).
* Offen: Umfang der impliziten Anforderungen in H und T (Konzept: Variante E „mit nicht-funktionalen und impliziten Anforderungen“).
* Offen: Prüfliste für die fachliche Spezifikation (KI-Umsetzung 9, Nr. 12) und Vorlage der fachlichen Spezifikation unter `templates/`; IDs stehen noch aus.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-16: Berechtigungen bauen auf dem fachlichen Rollenkonzept auf; W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
