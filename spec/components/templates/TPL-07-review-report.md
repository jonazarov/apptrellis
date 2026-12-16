---
status: approved
version: 1.0.2
date: 2026-12-16
---

# TPL-07 Prüfbericht (`docs/03-review/`)

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Auslöser und Voraussetzungen](#3-auslöser-und-voraussetzungen)
4. [Gliederung](#4-gliederung)
5. [Regeln und Grenzen](#5-regeln-und-grenzen)
6. [Wortlaut](#6-wortlaut)
7. [Abnahme](#7-abnahme)
8. [Annahmen und offene Punkte](#8-annahmen-und-offene-punkte)
9. [Änderungsprotokoll](#9-änderungsprotokoll)

## 1. Zweck

Vorlage des Prüfberichts, den jede Prüfung liefert (unabhängige Prüfung, Vollständigkeitsprüfung bei Revisionen, Härtungsprüfung, Abgleich Dokumentation ↔ Code, Nutzertest). Er belegt das Ergebnis und dient zugleich als Entscheidungsvorlage. Ziel in `plugin/`: `templates/review/review-report.md`.

## 2. Quellen

Konzept: Unabhängige Prüfung (Prüf-Experte, Maßstab, Umgang mit Prüfbefunden, Entscheidungsvorlagen, Vollständigkeit bei Revisionen, Abgleich Dokumentation ↔ Code). KI-Umsetzung 3.2 (Prüfaufträge, Regeln für den Koordinator), 3.4 (Prüf-Fachexperten), 5 (Prüfbericht), 9 Nr. 12.

## 3. Auslöser und Voraussetzungen

* Füllt: `independent-reviewer` (unabhängige Prüfung und Härtungsprüfung), `requirements-reviewer` (Lücken, Vollständigkeit bei Revisionen), `drift-checker` (Abgleich), `user-tester` (Nutzertest), `rules-expert` (Abgleich mit dem Regelwerk). Beauftragt wird der Fachexperte vom Koordinator, aus `/apptrellis:approve` oder `/apptrellis:accept`; Ort: `docs/03-review/<JJJJ-MM-TT> <gegenstand>.md` (Annahme).
* Der Prüfer startet immer mit leerem Kontext; er kennt nur das Artefakt, die geltenden Regeln und die zugehörige Prüfliste (TPL-08). Der Auftrag ist neutral formuliert („Stelle fest, ob … freigabereif ist“), nie „Finde Fehler in …“ und nennt die Prüfliste und `rules/review.md`.
* Eine Nachprüfung erhält als Gegenstand nur die wesentlichen Befunde und die geänderten Stellen.

## 4. Gliederung

Kopf, Überblick, Inhaltsverzeichnis, Änderungsprotokoll nach TPL-02. Zwischen Überblick und Inhaltsverzeichnis oder als Abschnitt 1 steht das Gesamtergebnis. Pflichtabschnitte:

| Nr. | Abschnitt | Inhalt |
|---|---|---|
| 1 | Gesamtergebnis | zuerst: **freigabereif** oder **nicht freigabereif**; ein Satz Begründung; Anzahl wesentlich/Hinweis. „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis |
| 2 | Gegenstand und Grundlage | geprüftes Artefakt mit Pfad und Version; Prüfliste (Art, Version); Regeln (einschließlich Regelentscheidungen und Ausnahmen); Projektkonfiguration; vollständig gelesene Dateien; Hinweis, dass der Prüfer das Artefakt nicht erstellt hat |
| 3 | Prüfumfang | je Punkt der Prüfliste: „geprüft, ohne Befund“ oder Verweis auf den Befund. Auch wo nichts gefunden wurde, wird genannt, was geprüft wurde (so ist das Ergebnis belegt, nicht behauptet) |
| 4 | Befunde | Tabelle (siehe 4.1); höchstens fünf Hinweise, außer bei der Härtungsprüfung |
| 5 | Entscheidungsvorlagen | je Befund mit Wirkung für den Nutzer: Optionen und Empfehlung des Koordinators (kann in die Befundtabelle integriert sein) |
| 6 | Nachprüfung | nur falls erfolgt: Stand je wesentlichem Befund (behoben / offen), geänderte Stellen geprüft; Ergebnis |

### 4.1 Befundtabelle

Spalten (KI-Umsetzung 5): Befund-ID (`W-n` wesentlich, `H-n` Hinweis; gilt nur im Bericht), Schwere (wesentlich / Hinweis), Fundstelle, verletzte Anforderung oder Regel, Befund mit konkreter Folge, Wirkung für den Nutzer (ja/nein), Optionen, Empfehlung des Koordinators, Entscheidung (Projektleiter; leer bis zur Entscheidung).

Ein Befund ohne Fundstelle, verletzte Anforderung oder Regel oder konkrete Folge ist kein Befund und steht nicht im Bericht.

## 5. Regeln und Grenzen

Maßstab der Prüfung (Konzept; als Regeldatei `rules/review.md`, siehe 6):

* Ziel ist festzustellen, ob das Ergebnis freigabereif ist, nicht Fehler zu finden.
* Schwere: *wesentlich* = falsches Verhalten, Sicherheitslücke, Datenverlust, Regelverstoß oder Widerspruch zwischen freigegebenen Dokumenten; alles andere *Hinweis*. Nur wesentliche Befunde stehen der Freigabe entgegen. Hinweise höchstens fünf (ausgenommen Härtungsprüfung).
* Geschmacksfragen, alternative Lösungswege und Stil sind keine Befunde.
* Nachprüfung höchstens einmal; bleibt ein wesentlicher Befund offen, entscheidet der Projektleiter. Der Koordinator beauftragt kein Nachfassen, weil die erste Prüfung nichts ergab.
* Befunde, deren Behebung das Verhalten für den Nutzer ändert, legt der Koordinator dem Projektleiter vor, auch wenn die Behebung als Fortführung einer Entscheidung aussieht; ohne Rückfrage behebt er nur Inkonsistenzen ohne fachliche Wirkung (Schreibweisen, Verweise, Nummerierung).
* Der Bericht ist eine Datei; im Gespräch wird auf ihn verwiesen.
* Der Prüfer schreibt nur den Bericht, ändert nichts am Artefakt und setzt keinen Freigabestand.
* Der Bericht enthält keine Personendaten und keine Secrets (auch nicht in Zitaten von Fundstellen).
* Bei Phase 1 Schritt 3 gilt der Maßstab in der dort beschriebenen Form (Lücke/Widerspruch, Annahme statt Einzelvorlage); als Bericht dient die Übersicht in TPL-05, Abschnitt 4 (Annahme: kein eigener Bericht in `docs/03-review/`).

## 6. Wortlaut

Zwingend wörtlich in `rules/review.md` und im Berichtskopf (Konzept, Maßstab der Prüfung):

> Der Prüf-Experte hat nicht den Auftrag, Fehler zu finden, sondern festzustellen, ob das Ergebnis freigabereif ist. „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis.

Die Definitionen von Befundschwelle, Schwere, Prüfumfang und Ende der Prüfung stehen in der Spezifikation der Regeldatei; hier genügt der Verweis.

## 7. Abnahme

* Gesamtergebnis steht zuerst und ist eindeutig.
* Jeder Punkt der zugehörigen Prüfliste erscheint im Prüfumfang mit „geprüft, ohne Befund“ oder Befund-Verweis.
* Jeder Befund hat alle Spalten bis auf „Entscheidung“; Schwere nur wesentlich/Hinweis; höchstens fünf Hinweise (Härtungsprüfung ausgenommen).
* Gegenstand nennt Version und vollständig gelesene Dateien.
* Ist das Ergebnis „freigabereif“, enthält der Bericht keinen offenen wesentlichen Befund.
* Befunde mit Wirkung für den Nutzer tragen „ja“ und eine Entscheidungsvorlage mit Optionen und Empfehlung.
* Der Bericht hat höchstens eine Nachprüfung.

## 8. Annahmen und offene Punkte

* Erledigt (3g): Dateiname nach RUL-04 (`<JJJJ-MM-TT>-<art>[-<gegenstand>].md`). Annahme: Befund-IDs `W-n`/`H-n` lokal.
* Annahme: Im Durchlauf gab es zusätzlich die Schwere „kritisch“; Konzept und KI-Umsetzung kennen nur wesentlich und Hinweis. Hier nicht übernommen.
* Erledigt (W-17): Prüfberichte haben keinen Freigabestand; sie gehören zu keinem Phasenschritt. In Phase 3 gibt es keinen Prüfbericht (B-06).
* Offen: Die Grenzen „fünf Hinweise“ und „eine Nachprüfung“ sind nicht erprobt (KI-Umsetzung 9 Nr. 12).

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-06 (Phase 3 ohne Prüfbericht), B-16 (`approve` setzt `submitted`) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Benennung der Prüfberichte |
| 1.0.2 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
