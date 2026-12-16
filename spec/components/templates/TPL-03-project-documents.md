---
status: approved
version: 1.1.0
date: 2026-12-16
---

# TPL-03 Projektdokumente (`docs/00-project/`)

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Gemeinsames](#3-gemeinsames)
4. [Vorlagen](#4-vorlagen)
5. [Abnahme](#5-abnahme)
6. [Annahmen und offene Punkte](#6-annahmen-und-offene-punkte)
7. [Änderungsprotokoll](#7-änderungsprotokoll)

## 1. Zweck

Vorlagen der acht Projektdokumente: Einordnung, Entscheidungsprotokoll, offene Fragen, Changes, Erkenntnisse zur Arbeitsweise, Regelwerk-Profil, Regelentscheidungen, Lücken und Ausnahmen. Sie gehören zur Pflichtlektüre jedes Auftrags (KI-Umsetzung 3.3, 3.2). Ziel in `plugin/`: `templates/project/<name>.md`.

## 2. Quellen

Konzept: Phase 0 (Einordnung, Zugänge), Mindestregeln 2, 3, 9, Regelwerk einer Organisation, Schutzbedarf, Entscheidungsprotokoll und offene Fragen, Lernen aus der Zusammenarbeit. KI-Umsetzung 3.2, 3.6, 3.7, 4, 5.

## 3. Gemeinsames

Kopf, Überblick, Inhaltsverzeichnis und Änderungsprotokoll nach TPL-02. Die Dokumente sind Listen mit Einträgen; jeder Eintrag hat eine ID. Einträge werden nie gelöscht, sondern auf einen Endstatus gesetzt. Kein Eintrag enthält Personendaten oder Secrets.

## 4. Vorlagen

### 4.1 `project-profile.md` (Einordnung)

* **Füllt:** `/apptrellis:setup`, im Gespräch mit dem Projektleiter; Freigabe durch den Projektleiter.
* **Pflichtabschnitte:**
  1. Zweck (zwei Sätze).
  2. Zielgruppe (privat/Unternehmen; wer, wie viele, wie häufig).
  3. Kostenrahmen (Betrag oder Einschätzung samt Herleitung, z.B. Einsparung gegen Lizenzkosten; bei H: ohne Budget, Betriebskosten nahe null).
  4. Projektklasse (H/T/E) mit Begründung und Hinweis, dass der Projektleiter entschieden hat.
  5. Schutzbedarf (niedrig/normal/hoch) mit Merkmal der Daten; Abweichung unterhalb des Merkmals verweist auf `EXC`.
  6. Regelwerk (keines oder Quelle und Fassung; nur T und E; bei H entfällt der Abschnitt).
  7. Vorgänger (ja/nein; Art; Bestandsdaten zu übernehmen?).
  8. „Gibt es das schon?“ (nur T und E): Ergebnis der Prüfung.
  9. Zugänge und Werkzeuge: je Zugang Eigentümer (privat/Organisation) und Zulässigkeit für dieses Projekt (ausdrücklich bestätigt: ja/nein, wann); lokale Programme.
  10. Umgebungen: Test-System (Art und Host; Hosts, die hier als Test-System eingetragen sind, nimmt HOK-07 von der Server-Sperre aus), Zielumgebung des Prototyps (z.B. lokales Docker oder eine Umgebung der Plattform), Ort der Datenübernahme mit echten Daten (Art „Datenübernahme“: die dafür freigegebene Umgebung der Organisation; Agenten erhalten dort keinen Zugang) und weitere Hosts. Angelegt von `setup`; ergänzt von `prototype` (Zielumgebung), `build` (Test-System) und `migrate` (Ort der Datenübernahme). Der Produktionsserver steht hier nicht als Test-System; Agenten erhalten dazu keinen Zugang.
* **Kann:** Verweis auf Projektkonfiguration (`apptrellis.yaml`) als Spiegel; Fassungen (AppTrellis, Regelwerk).
* **Umfang:** eine bis zwei Seiten in allen Klassen; Abschnitte 6 und 8 nur in T und E.
* **Abnahme:** siehe 5.

### 4.2 `decisions.md` (Entscheidungsprotokoll)

* **Füllt:** Koordinator; Fachexperten tragen nur auf Auftrag ein. Freigabe nicht erforderlich (Annahme: Das Protokoll ist fortlaufend und wird nicht freigegeben; Status bleibt `draft` – siehe 6).
* **Eintrag `DEC-nnn`:** Datum, Entscheidung, Begründung, verworfene Alternativen, Entscheider (Projektleiter), betroffene Dokumente/`REQ`. Status: gültig | ersetzt durch `DEC-nnn`.
* **Was hineingehört:** nur Entscheidungen mit Alternativen, die nicht selbst Anforderung sind: Klasse und Projektkonfiguration (jede Abweichung vom Standard der Klasse), Technologie, Regel- und Widerspruchsentscheidungen, Ausnahmen, Risikoannahmen, Verschieben einer Frage in eine spätere Phase, Entscheidungen über Abgleich der Grundlagen.
* **Was nicht hineingehört:** Anforderungen und deren Änderungen (sie gehen in die Spezifikation; neue Version, Änderungsprotokoll). Entscheidungen über Funktionen oder das Datenmodell legt der Koordinator einzeln vor: überführen oder als `DEC` belassen.
* **Umfang:** keine Begrenzung; nach ID geordnet, neueste unten.

### 4.3 `open-questions.md`

* **Füllt:** Koordinator (und Fachexperten im Rückbericht an ihn).
* **Eintrag `OQ-nnn`:** Frage, Adressat, Dokument/Feature, Status `open | deferred | resolved`, Antwort/Verweis auf Lösung (`REQ`/`DEC`), Datum.
* **Regeln:** `deferred` heißt zurückgestellt und wird innerhalb der Phase wieder aufgegriffen; ein Ergebnis geht nicht zur Freigabe, solange eine zugehörige Frage `deferred` ist, es sei denn, der Projektleiter verschiebt sie ausdrücklich in eine spätere Phase (dann `DEC`). `/apptrellis:approve` hält an und greift zurückgestellte Fragen zum Dokument auf.
* **Gliederung:** drei Tabellen nach Status (offen, zurückgestellt, geklärt) oder eine Tabelle mit Statusspalte (Annahme: Statusspalte).

### 4.4 `changes.md` (Changes)

* **Füllt:** `/apptrellis:change` (Koordinator); der `change-classifier` liefert die Einstufung im Bericht. Pflichtlektüre jedes Auftrags bei Changes.
* **Eintrag `CHG-nnn`:** Datum, Beschreibung (Feedback, Fehler, neue Anforderung, Betriebsaufgabe), Art (Bug | kleine Änderung | neue Anforderung / Umbau | Upgrade | Betrieb | Stilllegung), Einstieg (Schnellspur | Regelweg | Phase 1), betroffene Module und Dokumente, Verweis auf `REQ`/`DEC`, Stand (erfasst | in Arbeit | freigegeben | umgesetzt | verworfen). Jeder Change entsteht auf dem Zweig `change/<CHG-ID>`; die nächste ID ergibt sich aus der Liste und den vorhandenen Zweigen (W-19). „Freigegeben“ heißt: die geänderten Phasenschritte sind mit Bezug auf die ID freigegeben (W-17).
* **Regeln:** Einträge werden nie gelöscht. Die Art „Betrieb“ umfasst Abhängigkeits-Updates, Benutzerdokumentation und Monitoring-Befunde; „Stilllegung“ ist die Phase 7.
* **Umfang:** ein Eintrag je Change, knapp.

### 4.5 `ways-of-working.md` (Erkenntnisse zur Arbeitsweise)

* **Füllt:** Koordinator, nach Bestätigung durch den Projektleiter (ein Satz zur Bestätigung). Pflichtlektüre jedes Auftrags.
* **Eintrag `LRN-nnn`:** Anlass (Änderung, Korrektur, Verwerfen oder ausdrücklicher Hinweis), Regel, Geltung (`Projekt` oder `allgemein`), Datum, Status (bestätigt | übernommen ins Plugin, mit Verweis auf den Pull Request).
* **Regeln:** Bestätigte Erkenntnisse gelten sofort und gehen den Vorgaben des Plugins vor, nie den Mindestregeln. Der Eintrag enthält keine Projektinhalte, wenn die Geltung `allgemein` ist (Voraussetzung für `/apptrellis:learn-promote`).
* **Umfang:** ein Satz je Regel, kein Fließtext.

### 4.6 `rulebook-profile.md` (nur mit Regelwerk)

* **Füllt:** `rules-expert` auf Auftrag von `setup`; Freigabe durch den Projektleiter. Ohne Regelwerk entsteht die Datei nicht.
* **Pflichtabschnitte** (genau die sechs Punkte aus KI-Umsetzung 3.7):
  1. Quelle und Fassung (Version oder Commit).
  2. Wo die verbindlichen Regeln und wo die Angebote stehen.
  3. Welche Vorlagen das Regelwerk ins Repo bringt und wie.
  4. Welche Skills und Prüf-Agenten des Regelwerks welchen Schritt ergänzen oder ersetzen.
  5. Vorgaben zu Design, Technologie und Kennzeichnungen.
  6. Ob das Modell echte Personendaten sehen darf (steuert Anonymisierung von Screenshots und Zulässigkeit der Vorführung eines Altsystems).
* **Kann:** Angaben der Organisation (Umgebungen, Konventionen, Lizenzen), soweit sie nicht in Technologie-Skills gehören.

### 4.7 `rule-decisions.md` (Regelentscheidungen)

* **Füllt:** `rules-expert` beim Erstabgleich und bei `sync`; Entscheidungen zu Widersprüchen trägt der Koordinator nach Entscheidung des Projektleiters ein. Pflichtlektüre jedes Auftrags.
* **Eintrag `RD-nnn`:** Regel von AppTrellis, Regel des Regelwerks (Fundstelle), Fall (strenger | lockerer | Widerspruch), geltende Regel, Datum, Fassung des Regelwerks.
* **Je Fall:**

| Fall | Pflichtangaben |
|---|---|
| Regelwerk strenger | Vermerk, strengere Regel gilt |
| Regelwerk lockerer | Vermerk, Regel von AppTrellis gilt |
| Echter Widerspruch | beide Regeln im Wortlaut, Entscheidung, Begründung, Geltungsbereich, Datum, Entscheider; bis zur Entscheidung Status „ruht“ mit Angabe der betroffenen Arbeit |

* Die Entscheidung gilt für das Projekt und ändert AppTrellis nicht. Jede Widerspruchsentscheidung hat zusätzlich eine `DEC`.

### 4.8 `gaps-and-exceptions.md` (Lücken und befristete Ausnahmen)

* **Füllt:** Koordinator; Entscheidung durch den Projektleiter. Pflichtlektüre jedes Auftrags.
* **Eintrag `EXC-nnn`:** was (Lücke oder Ausnahme), warum, wer hat entschieden, bis wann (Frist oder Überprüfungsanlass), betroffene Regel/Untergrenze/Prozesselement, Status (offen | behoben | verlängert), Verweis `DEC`.
* **Pflichtfälle:** Variante unterhalb der Untergrenze des Schutzbedarfs; Schutzbedarfsstufe unterhalb des Merkmals der Daten (mit Überprüfungsanlass: weitere Nutzer, neue Datenarten, Go-live); „später“ bei Änderung der Projektkonfiguration (Nachziehen); Sonderregeln eines Moduls im Baustein-Katalog oder Rechtemodell; bekannte Lücken aus Prüfungen.
* Die Liste gehört zur Entscheidungsgrundlage der Reifeentscheidung („Sicherheit“).

## 5. Abnahme

* `project-profile.md` enthält alle Pflichtabschnitte (einschließlich „Umgebungen“); Klasse und Schutzbedarf stimmen mit `apptrellis.yaml` überein; je Zugang sind Eigentümer und Zulässigkeit vermerkt.
* Jeder Eintrag der Listen hat ID, Datum und Pflichtfelder der Vorlage; IDs sind fortlaufend und eindeutig.
* Jede Abweichung in `apptrellis.yaml` verweist auf eine vorhandene `DEC`; jede Unterschreitung auf eine vorhandene `EXC`.
* `rulebook-profile.md` hat genau die sechs Abschnitte und ist freigegeben, bevor `rule-decisions.md` auf ihm aufsetzt.
* `rule-decisions.md`: Jeder Widerspruch enthält beide Regeln im Wortlaut und eine Entscheidung des Projektleiters.
* `ways-of-working.md`: Jede Erkenntnis ist als bestätigt gekennzeichnet; keine Mindestregel wird überschrieben.

## 6. Annahmen und offene Punkte

* Annahme: Die fortlaufenden Listen (`decisions.md`, `open-questions.md`, `ways-of-working.md`, `rule-decisions.md`, `gaps-and-exceptions.md`) tragen einen Status und eine Version nach TPL-02, werden aber nicht förmlich freigegeben; sie bleiben `draft`. Die Quellen regeln das nicht (Mindestregel 2 verlangt einen Status für jedes Dokument). Alternative: Freigabe nur für `project-profile.md` und `rulebook-profile.md`.
* Annahme: Einträge als Tabellen, bei langen Einträgen als Abschnitte je ID.
* Annahme (A-07, A-09): Felder des Abschnitts „Umgebungen“ (Art, Host) und des Eintrags `CHG` (Stand-Werte) sind nicht festgelegt; hier angenommen, beim Bau zu verfeinern.
* Offen: Struktur des Eintrags für Änderungen der Projektkonfiguration (`configure` protokolliert in `decisions.md`, KI-Umsetzung 3.6); hier: normale `DEC`.

## 7. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-06 (`approve` hält an), A-07/A-08 (Abschnitt „Umgebungen“), A-09 (Arten „Betrieb“, „Stilllegung“), B-03 (`changes.md`) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-16 | W-07: Umgebung der Art „Datenübernahme“ im Projektprofil; W-19: Zweig `change/<CHG-ID>` je Change; W-17: Stand „freigegeben“ eines Change bezieht sich auf die Phasenschritte; freigegeben durch den Projektleiter |
