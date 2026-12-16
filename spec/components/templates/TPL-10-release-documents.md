---
status: approved
version: 1.0.2
date: 2026-12-16
---

# TPL-10 Release-Dokumente (`docs/04-release/`)

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Gemeinsames](#3-gemeinsames)
4. [Vorlagen](#4-vorlagen)
5. [Abnahme](#5-abnahme)
6. [Annahmen und offene Punkte](#6-annahmen-und-offene-punkte)
7. [Änderungsprotokoll](#7-änderungsprotokoll)

## 1. Zweck

Vorlagen der Ergebnisse von Phase 5: Abnahme-Ergebnis, Go-live-Liste (bei E mit Rollback-Plan), Release-Log und Hilfe für Anwender. Sie geben den Ergebnissen von `/apptrellis:accept` einen festen Ort im Repo (A-07). Ziel in `plugin/`: `templates/release/` (Annahme: Unterordner nach dem Muster der übrigen Vorlagengruppen; `acceptance.md`, `go-live.md`, `release-log.md`, `user-help/`).

## 2. Quellen

* Konzept: Phase 5 (Abnahme, Go-live-Punkte, Release), Projektklassen (Zeile „Abnahme“), Schutzbedarf, Phase 6 (spätere Releases).
* KI-Umsetzung: 3.3 (`accept`), 4 (Repo-Vorlage, `docs/04-release/`), 5 (Konventionen für Dokumente), 7.4 (Release).
* Entscheidung A-07 (`spec/reviews/3e-consolidation.md`).

## 3. Gemeinsames

Kopf, Überblick, Inhaltsverzeichnis und Änderungsprotokoll nach TPL-02. Füllt der Koordinator im Rahmen von `/apptrellis:accept` (CMD-09); der Projektleiter bestätigt die Inhalte. Kein Dokument enthält Secrets oder Personendaten (Mindestregeln 6 und 7). Alle Dokumente tragen die Version des Release (`vX.Y.Z`), auf die sie sich beziehen.

## 4. Vorlagen

### 4.1 `acceptance.md` (Abnahme-Ergebnis)

* **Füllt:** Koordinator in `/apptrellis:accept`, Schritt „Abnahme“; Entscheidung durch den Projektleiter (in E: Fachbereich, Sicherheit, Datenschutz, Rollback).
* **Pflichtabschnitte:**
  1. Gegenstand: Release-Version, Stand des Repos, Projektkonfiguration (Variante von `tests` und `acceptance`).
  2. Prüfungen: je Prüfung (automatische Tests, Nutzertest, Härtungsprüfung) Gesamtergebnis und Verweis auf den Prüfbericht in `docs/03-review/`; nicht vorgesehene Prüfungen sind als solche vermerkt.
  3. Abnahmekriterien: je Kriterium der fachlichen Spezifikation (`REQ`-ID) Stand (erfüllt | nicht erfüllt | zurückgestellt mit `DEC`) und Nachweis.
  4. Entscheidung: abgenommen | abgelehnt, Entscheider (Projektleiter bzw. Fachbereich), Datum; bei Ablehnung der vorgeschlagene Rücksprung.
  5. Offene wesentliche Befunde: keine, oder Verweis auf `EXC`.
* **Umfang:** eine Seite; Abschnitt 3 als Tabelle.

### 4.2 `go-live.md` (Go-live-Liste)

* **Füllt:** Koordinator in `/apptrellis:accept`, Schritt „Go-live-Punkte“; bestätigt vom Projektleiter.
* **Pflichtpunkte** (je Punkt Stand und Nachweis; ein fehlender Punkt wird zur Lücke oder befristeten Ausnahme `EXC` mit Überprüfungsanlass):
  1. Backup läuft, und eine Wiederherstellung wurde getestet.
  2. Keine Testkonten in Produktion; Produktiv-Secrets sind nicht identisch mit Entwicklungswerten (die Liste enthält keine Secret-Werte).
  3. Release-Log und Hilfe für Anwender sind vorhanden (Verweis auf 4.3 und 4.4).
  4. Datenschutz ist geprüft: welche personenbezogenen Daten, welche Löschfristen.
  5. Abgleich Dokumentation ↔ Code ist durchgeführt (Verweis auf den Bericht des `drift-checker`).
* **Rollback-Plan (bei E Pflichtabschnitt der Go-live-Liste; in H und T empfohlen):** Wie wird bei Problemen der vorherige Stand wiederhergestellt? Auslöser für den Rollback, vorheriger Release-Tag, Schritte der Wiederherstellung (außerhalb der Agenten), Umgang mit Schemaänderungen (rückwärtsverträgliche Migration, siehe Phase 4), Verantwortlicher.
* **Umfang:** eine Seite; Punkte als Tabelle (Punkt, Stand, Nachweis, bestätigt am).

### 4.3 `release-log.md` (Release-Log)

* **Füllt:** Koordinator in `/apptrellis:accept`, Schritt „Merge und Release“, nach der Bestätigung; fortlaufend, neueste Einträge oben.
* **Eintrag je Release:** Version (`vX.Y.Z`), Datum, bestätigter Vorgang (Merge, Release-Tag) mit Bestätiger, was sich gegenüber dem vorherigen Release ändert (Verweise auf `REQ` und `CHG`), nachzuholende Schritte für Betrieb und Anwender, Verweis auf Abnahme-Ergebnis und Go-live-Liste.
* **Regeln:** Einträge werden nie gelöscht oder umgeschrieben. Der Release-Tag markiert den veröffentlichten Stand (Konzept, Phase 5).

### 4.4 `user-help/` (Hilfe für Anwender)

* **Füllt:** Koordinator, bei Bedarf mit einem Fachexperten; Bestätigung durch den Projektleiter (kein Freigabestand). Bei späteren Changes der Art „Betrieb“ (Benutzerdokumentation, A-09) wird sie fortgeschrieben.
* **Inhalt:** je fachlicher Rolle ein Dokument (oder ein Dokument mit Abschnitt je Rolle): Zweck, Anmeldung, die wichtigsten Abläufe (aus den Kernabläufen der fachlichen Spezifikation), Hinweise zu Fehlern und Ansprechpartner. Keine Personendaten, keine echten Zugangsdaten.
* **Umfang:** knapp; in H eine Seite genügt.

## 5. Abnahme

* Jede Vorlage hat Kopf, Überblick, Inhaltsverzeichnis und Änderungsprotokoll nach TPL-02.
* `acceptance.md` nennt zu jedem Abnahmekriterium der fachlichen Spezifikation einen Stand und eine Entscheidung mit Entscheider und Datum.
* `go-live.md` enthält alle fünf Pflichtpunkte; bei E zusätzlich den Rollback-Plan.
* `release-log.md` enthält je Release Version, Datum, bestätigten Vorgang und Verweise auf Abnahme-Ergebnis und Go-live-Liste.
* Keine Datei enthält Secrets oder Personendaten.

## 6. Annahmen und offene Punkte

* Annahme: Ablage in `plugin/templates/release/`; die Quellen legen das nicht fest.
* Annahme: Die Pflichtabschnitte von `acceptance.md` und die Felder des Release-Log-Eintrags sind aus Konzept Phase 5 abgeleitet; die Quellen legen sie nicht im Einzelnen fest.
* Entschieden (3g): Der Abgleich Dokumentation ↔ Code erscheint als fünfter Punkt der Go-live-Liste und bleibt zugleich eigener Schritt von `accept` (das Konzept führt ihn unter den Go-live-Punkten).
* Annahme: Die fortlaufenden Dokumente (`release-log.md`) werden wie die Listen in TPL-03 nicht förmlich freigegeben.
* Offen: Wer die Anwenderhilfe erstellt (Annahme: Koordinator, bei Bedarf mit einem Fachexperten) und in welcher Form sie veröffentlicht wird.

## 7. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (A-07) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: U-3: Abgleich auch als Go-live-Punkt |
| 1.0.2 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
