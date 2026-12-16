---
status: approved
version: 1.0.1
date: 2026-12-16
---

# TPL-04 Fachliche Dokumente (`docs/01-functional/`)

Hinweis: `features-roles-lifecycles.md` hat eine eigene Vorlage (TPL-05).

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Gemeinsames](#3-gemeinsames)
4. [Vorlagen](#4-vorlagen)
5. [Abnahme](#5-abnahme)
6. [Annahmen und offene Punkte](#6-annahmen-und-offene-punkte)
7. [Änderungsprotokoll](#7-änderungsprotokoll)

## 1. Zweck

Vorlagen der fachlichen Dokumente der Phase 1: Gesprächsnotizen, fachliche Spezifikation (`requirements.md`), Vormerkungen für Phase 2 (`design-notes.md`), Ist-Analyse (`legacy-analysis.md`). Ziel in `plugin/`: `templates/functional/<name>.md`.

## 2. Quellen

Konzept: Phase 1 (Ablauf, Abgrenzung zum WIE, Screenshots und Daten, Ist-Analyse, Inhalt der fachlichen Spezifikation), Rechtemodell, Nachverfolgbarkeit, Unabhängige Prüfung (Vollständigkeit bei Revisionen). KI-Umsetzung 3.2, 3.3 (`idea`), 4, 5, 7.2.

## 3. Gemeinsames

Kopf, Überblick, Inhaltsverzeichnis, Änderungsprotokoll nach TPL-02. Die Dokumente beschreiben das WAS; Anforderungen an das WIE stehen nur in `design-notes.md`. Keine echten Personendaten; Material stammt aus `attachments/` (anonymisiert).

## 4. Vorlagen

### 4.1 `intake-notes.md` (Gesprächsnotizen)

* **Zweck:** Grundlage der Vollständigkeitsprüfung (Schritt 3) und der Revisionsprüfung; Primärquelle für das Herauskristallisieren (Schritt 2).
* **Füllt:** Koordinator in `/apptrellis:idea` (auch bei Gesprächen mit Fachbereichen, die der Projektleiter führt und die KI mitlaufen lässt); keine Freigabe nötig (Annahme).
* **Gliederung:**
  1. Überblick: Zweck der Notizen, Zeitraum, Quellen.
  2. Notizen je Gespräch/Sitzung in Reihenfolge: Datum, Gesprächspartner (nur Rolle, keine Namen), Inhalt in Aussagen des Projektleiters bzw. Fachbereichs.
  3. Vorführung eines Altsystems (nur falls erfolgt): Struktur, Abläufe, Mängel; keine Passwörter oder Hashes, keine Screenshots der Vorführung.
  4. Verweise: `attachments/`, `mockups/`.
* **Regeln:** Aussagen sind möglichst nah am Gesagten wiederzugeben; Interpretation steht nicht darin. Neue oder geänderte Anforderungen werden zusätzlich direkt in die Spezifikation übernommen. Echte Personendaten nur anonymisiert.
* **Umfang:** unbegrenzt, aber chronologisch und mit Zwischenüberschriften; je Sitzung eine Überschrift.

### 4.2 `requirements.md` (fachliche Spezifikation)

* **Zweck:** beschreibt, WAS die Anwendung leistet und unter welchen fachlichen Rahmenbedingungen; Grundlage der technischen Spezifikation und der Abnahme.
* **Füllt:** Koordinator mit `requirements-organizer` (Entwurf), `requirements-engineer`, `rules-expert` (implizite Anforderungen), `lifecycle-modeler` (Lebenszyklen); Prüfung durch `requirements-reviewer`/`independent-reviewer` nach Projektkonfiguration; Freigabe durch den Projektleiter über `/apptrellis:approve`.
* **Gliederung** (vom Allgemeinen zum Besonderen):

| Nr. | Abschnitt | Pflicht? |
|---|---|---|
| 1 | Ausgangslage und Ziel: Zweck, Zielgruppe, Idee; kurz, aus `project-profile.md` | Pflicht |
| 2 | Kern-Features und unterstützende Features als Überblick (aus TPL-05, nur Titel, Nutzen und Verweis) | Pflicht |
| 3 | Begriffe | Pflicht |
| 4 | Fachliche Rollen | Pflicht |
| 5 | Fachliche Lebenszyklen, je mit Blockdiagramm (aus TPL-05, übernommen oder verwiesen) | Pflicht |
| 6 | Anforderungen, gegliedert nach Features: `REQ`-ID, Priorität (Muss/Soll/Kann), wo sinnvoll User Story, Abnahmekriterien | Pflicht |
| 7 | Berechtigungen: welche technische Rolle welche Operation auf welchem Objekt ausführen darf und welche Datensätze sie sieht | Pflicht, wenn mehr als eine fachliche Rolle |
| 8 | Nicht-funktionale Anforderungen: Performance, Datenschutz, Barrierefreiheit | Pflicht in E, in H und T Kann |
| 9 | Daten: benötigte Testdaten; Bestandsdaten zur Übernahme | Pflicht, wenn Vorgänger/Bestandsdaten, sonst Testdaten knapp |

* **Eintrag Anforderung:** `REQ-nnn`; Titel; Feature (`K-n`/`U-n`); Priorität; Text, wo sinnvoll als User Story „Als [fachliche Rolle] muss / möchte / brauche ich [Funktion oder Operation], um [Zweck, Nutzen oder Mehrwert].“; Abnahmekriterien (woran erkenne ich, dass es erfüllt ist?); Vermerke („Entscheidung im Entwurf“, „Annahme“); Status (aktiv | entfallen).
* **Umfang je Projektkonfiguration** (Element `requirements`, Konzept, Projektklassen):

| Variante | Umfang |
|---|---|
| H | Features, fachliche Rollen und fachliche Lebenszyklen, knapp; Anforderungen kurz; Abnahmekriterien freiwillig; Abschnitt 8 entfällt |
| T | zusätzlich Abnahmekriterien für Muss-Anforderungen |
| E | vollständig, mit nicht-funktionalen und impliziten Anforderungen (aus Mindestregeln, Sicherheits-Grundanforderungen und Regelwerk) |

* **Regeln:** Die Spezifikation beschreibt das WAS; Festlegungen zum WIE stehen in `design-notes.md`. Anforderungen beschreiben das Zielsystem; Bezüge auf ein Altsystem nur, wo inhaltlich nötig (z.B. Bestandsdaten), sonst `legacy-analysis.md`. Technische Detailfragen an einer Anforderung tragen den Vermerk „Entscheidung im Entwurf“. Annahmen sind als „Annahme“ gekennzeichnet (Schritt 3, naheliegende Annahmen). Abnahmekriterien werden beim Erfassen erfragt, nicht nachträglich. Hängt eine Muss- von einer Soll-Anforderung ab, wird das vermerkt.
* **Revisionen:** Jede neue Version wird unabhängig gegen `intake-notes.md` und die Vorversion auf Vollständigkeit geprüft (in jeder Variante; Prüfliste TPL-08).

### 4.3 `design-notes.md` (Vormerkungen für Phase 2)

* **Zweck:** nimmt Anforderungen auf, die das WIE betreffen (Position einer Schaltfläche, Anordnung, Farbe), damit sie in Phase 2 im Einzelnen erfasst werden.
* **Füllt:** Koordinator in `idea`; beim ersten Vorkommen weist er den Projektleiter darauf hin. Keine Freigabe (Phase 2 hakt die Einträge ab).
* **Eintrag:** Nr. (Annahme: `DN-n`, lokal), Gegenstand, Wortlaut des Projektleiters, betroffenes Feature/`REQ`, Status (offen | in Phase 2 entschieden mit Verweis | verworfen).
* **Abgrenzung:** Technische Detailfragen, die an einer fachlichen Anforderung hängen (z.B. Performance-Grenze), stehen nicht hier, sondern in `requirements.md` mit „Entscheidung im Entwurf“.
* **Umfang:** eine Tabelle; keine Gliederung nötig.

### 4.4 `legacy-analysis.md` (optional: Ist-Analyse)

* **Zweck:** hält fest, was das Altsystem tut, wo es mangelhaft ist und wie die Bestandsdaten strukturiert sind. Quelle für die fachliche Spezifikation, nicht Teil davon.
* **Füllt:** `requirements-engineer` (auf Wunsch des Projektleiters, nur bei Vorgänger); Freigabe nicht erforderlich (Annahme).
* **Gliederung:** Überblick; Funktionen und Abläufe des Altsystems; Mängel; Struktur der Bestandsdaten (Tabellen, Felder, Beziehungen, Mengen; anonymisiert); Übernahmehinweise (Fragen an Phase 4, `migrate`); Quellen (Vorführung, Screenshots, Daten).
* **Regeln:** nur Struktur und Abläufe; keine Passwörter oder Passwort-Hashes, keine echten Personendaten; kein WIE des Zielsystems.
* **Umfang je Variante:** nicht nach Klasse unterschieden (Konzept sieht sie in jeder Klasse optional vor).

## 5. Abnahme

* `intake-notes.md`: chronologisch, Quelle je Eintrag, keine Personendaten, keine Passwörter/Hashes.
* `requirements.md`: Abschnitte 1 bis 6 vorhanden (7 bei mehr als einer Rolle); jede `REQ` hat ID, Feature, Priorität; je Variante die geforderten Abnahmekriterien; jedes Feature aus TPL-05 hat mindestens eine `REQ` (oder Vermerk „Bezug folgt“, nur im Entwurf); keine Festlegung zum WIE; keine Altsystem-Bezüge außerhalb Bestandsdaten; Annahmen gekennzeichnet; keine zurückgestellte Frage zum Dokument offen.
* `design-notes.md`: Jeder Eintrag ist ein WIE-Anspruch; beim Eintritt in Phase 2 ist jeder Eintrag entschieden oder bewusst verworfen.
* `legacy-analysis.md`: nur bei Vorgänger vorhanden; keine Personendaten.

## 6. Annahmen und offene Punkte

* Annahme: Priorität Muss/Soll/Kann (das Konzept nennt Muss- und Soll-Anforderungen, „Kann“ steht in den Beispielen der Quellen).
* Annahme: `intake-notes.md`, `design-notes.md` und `legacy-analysis.md` werden nicht förmlich freigegeben.
* Annahme: Abschnitt 8 (nicht-funktionale Anforderungen) in H und T Kann; das Konzept legt das nur für E ausdrücklich fest.
* Offen: Detailtiefe der Anforderungen je Variante über die Konzept-Tabelle hinaus; an Durchlauf erproben.

## 7. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
