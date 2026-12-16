---
status: approved
version: 1.3.0
date: 2026-12-16
---

# RUL-04 – Maßstab der Prüfung (`review`)

Ziel in `plugin/`: `rules/review.md`, `rules/review-step3.md`, `rules/findings.md` (Aufteilung nach Leser, siehe Abschnitt 6)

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

## 1. Zweck

Einheitlicher Maßstab für jede Prüfung in AppTrellis: Befundschwelle, Schwere, Prüfumfang, Ende der Prüfung, Form des Prüfberichts. Ziel ist festzustellen, ob ein Ergebnis freigabereif ist, nicht Fehler zu finden.

## 2. Quellen

* Konzept: „Unabhängige Prüfung“ (alle Aufzählungspunkte, Wortlaut); Phase 1, Schritt 3 („Es gilt der Maßstab der Prüfung … in dieser Form“); Phase 5 (Prüfungen, Härtungsprüfung); Phase 6 Schnellspur (Prüfung entfällt); Projektklassen (Zeile „Unabhängige Prüfung“).
* KI-Umsetzung: 3.2 „Prüfaufträge“, „Prüfbefunde“, „Ende der Prüfung“; 3.4 (Absatz zu `rules/review.md`); 5 „Prüfbericht“; 9, Nr. 12.

## 3. Auslöser und Voraussetzungen

* `review.md` liest jeder prüfende Fachexperte: `requirements-reviewer`, `independent-reviewer`, `drift-checker`, `user-tester`, `rules-expert` beim Abgleich. Der Prüfauftrag verweist auf die Datei und nennt die Prüfliste.
* `review-step3.md` lesen `requirements-engineer` und `lifecycle-modeler` für die Übersicht der Lücken und Widersprüche (Phase 1, Schritt 3; B-11) sowie der Koordinator, bevor er die Übersicht vorlegt.
* `findings.md` liest der Koordinator vor einem Prüfauftrag und beim Umgang mit einem Prüfbericht (Leseliste TOL-09); `review.md` dient ihm nur zum Nachschlagen.
* Voraussetzung: Prüfliste je Art des Ergebnisses liegt vor (Vorlage). Fehlt sie, gibt der Prüfer den Auftrag zurück, statt ohne Liste zu prüfen.

## 4. Eingaben

* Pflichtlektüre des Prüfers: diese Datei, die Prüfliste, das zu prüfende Artefakt, die geltenden Regeln (Mindestregeln, Sicherheits-Grundanforderungen, Regelentscheidungen, Ausnahmen), die Projektkonfiguration.
* Nicht übergeben: Entstehungsverlauf (der Prüfer startet mit leerem Kontext).
* Nachprüfung: nur die wesentlichen Befunde und die geänderten Stellen.

## 5. Ablauf

Wie ein Prüfer nach dem Maßstab vorgeht:

1. Die Prüfliste je Art des Ergebnisses (fachliche Spezifikation, technische Spezifikation, Konfiguration, Mockups, Code, Härtung, Abgleich, Nutzertest) abarbeiten.
2. Jeden Punkt als „geprüft, ohne Befund“ oder mit Befund belegen.
3. Einen Befund nur aufnehmen, wenn er Fundstelle, verletzte Anforderung oder Regel und konkrete Folge nennt.
4. Schwere bestimmen (wesentlich / Hinweis); Hinweise auf höchstens fünf begrenzen (Härtungsprüfung ausgenommen).
5. Zuerst das Gesamtergebnis, dann je Prüflistenpunkt das Ergebnis, dann die Befunde berichten (Abschnitt 8, Form des Prüfberichts).
6. Phase 1, Schritt 3: Fundstellen, die der Projektleiter klären muss, von solchen trennen, die sich mit einer gekennzeichneten Annahme schließen lassen.

Verhalten des Koordinators gegenüber dem Bericht (RUL-06 enthält die vollständigen Regeln; hier nur der Bezug zum Maßstab): „Keine wesentlichen Befunde“ gilt als Ergebnis; kein Nachfassen; höchstens eine Nachprüfung; Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter.

## 6. Ergebnisse

* `plugin/rules/review.md` (Prüfer): Prüfliste, Benennung der Prüfberichte, Maßstab (Befundschwelle, Schwere, Prüfumfang, Ende der Prüfung). Die Form des Prüfberichts (Abschnitt 8) steht nur in der Vorlage `templates/review/review-report.md` (TPL-08); `review.md` verweist darauf.
* `plugin/rules/review-step3.md`: Maßstab in Schritt 3 der Phase 1.
* `plugin/rules/findings.md` (Koordinator): Wortlaut „Prüfaufträge“, „Prüfbefunde“ und „Ende der Prüfung“ (RUL-06, Abschnitt 8), „Umgang mit Befunden“, „Kein Nachfassen“, Definition „wesentlich“, Besonderheiten (Schnellspur, Empfehlung bei Rechte- und Sichtbarkeitsregeln, Revision der fachlichen Spezifikation).
* Je Prüfung ein Prüfbericht im Projekt unter `docs/03-review/` (Form siehe Abschnitt 8; Vorlage gehört zu den Vorlagen, nicht zu dieser Datei). Dateiname, sofern der Auftrag keinen nennt: `<JJJJ-MM-TT>-<art>[-<gegenstand>].md` (Kleinbuchstaben, Bindestriche); Arten: `review` (unabhängige Prüfung, Lücken- und Vollständigkeitsprüfung), `re-review` (Nachprüfung), `hardening`, `drift`, `user-test`, `tests`, `sync`, `rules` (Regelwerk-Abgleich), `classification` (Einstufung eines Change), `assessment` (Bewertung einer Technologie); `<gegenstand>` kurz (Dokument ohne Endung, `CHG`-ID, Technologie), entfällt, wenn die Art eindeutig ist. Ausnahme: `maturity-decision.md` (CMD-08).

## 7. Regeln und Grenzen

* Der Maßstab gilt für jede Prüfung in AppTrellis, auch Schritt 3 der Phase 1, den Abgleich Dokumentation ↔ Code und den Nutzertest.
* Prüfaufträge sind neutral formuliert („Stelle fest, ob … freigabereif ist“), nie „Finde Fehler in …“.
* Prüfer schreiben nur den Bericht (Schreibrecht „nur Bericht“); sie setzen nie `approved`.
* In der Schnellspur entfällt die unabhängige Prüfung durch den Prüf-Experten; dort prüft allein der Koordinator, ob die geänderte Anforderung gegen bestehende Anforderungen verstößt (A-03). Die Projektkonfiguration bestimmt, wann sonst geprüft wird. Sieht sie keine Prüfung vor, empfiehlt der Koordinator sie dennoch, wenn das Ergebnis Rechte- oder Sichtbarkeitsregeln enthält.
* Bei Revisionen der fachlichen Spezifikation wird die neue Version durch den Prüf-Experten (`requirements-reviewer` mit leerem Kontext, B-09) unabhängig gegen die Gesprächsnotizen und die Vorversion auf Vollständigkeit geprüft, in jeder Variante, ausgenommen die Schnellspur (A-03).
* Geschmacksfragen, alternative Lösungswege und Stil gehören nicht in den Bericht.

## 8. Wortlaut

**Maßstab der Prüfung** (Konzept, „Unabhängige Prüfung“), wörtlich:

> **Maßstab der Prüfung:** Der Prüf-Experte hat nicht den Auftrag, Fehler zu finden, sondern festzustellen, ob das Ergebnis freigabereif ist. „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis. Der Maßstab gilt für jede Prüfung in AppTrellis, auch für Schritt 3 der Phase 1, den Abgleich Dokumentation ↔ Code und den Nutzertest.
>   * **Befundschwelle:** Ein Befund nennt die Fundstelle, die verletzte Anforderung oder Regel und die konkrete Folge. Fehlt eines davon, ist es kein Befund. Geschmacksfragen, alternative Lösungswege und Stil gehören nicht in den Bericht.
>   * **Schwere:** *Wesentlich* ist, was zu falschem Verhalten, einer Sicherheitslücke, Datenverlust, einem Regelverstoß oder einem Widerspruch zwischen freigegebenen Dokumenten führt. Alles andere ist ein *Hinweis*. Nur wesentliche Befunde stehen der Freigabe entgegen. Hinweise sind auf die fünf wichtigsten begrenzt; für die Härtungsprüfung gilt diese Grenze nicht.
>   * **Prüfumfang:** Geprüft wird nach einer festen Prüfliste je Art des Ergebnisses. Der Bericht nennt, was geprüft wurde, auch wo nichts gefunden wurde. So ist ein Ergebnis ohne Befund belegt und nicht bloß behauptet.
>   * **Ende der Prüfung:** Nach der Behebung gibt es höchstens eine Nachprüfung. Sie betrachtet nur, ob die wesentlichen Befunde behoben sind, und die dabei geänderten Stellen. Bleibt danach ein wesentlicher Befund offen, entscheide ich.
>   * **Kein Nachfassen:** Der Koordinator beauftragt keine weitere Prüfung, nur weil die erste nichts ergeben hat.

(„entscheide ich“ wird in der Regeldatei zu „entscheidet der Projektleiter“.)

**Maßstab in Schritt 3 der Phase 1** (Konzept, Phase 1), wörtlich:

> Es gilt der Maßstab der Prüfung (siehe Unabhängige Prüfung), hier in dieser Form: Eine Lücke liegt vor, wenn ohne die Antwort eine Anforderung nicht formuliert werden kann oder ein fachlicher Lebenszyklus nicht von der Anlage bis zur Löschung durchläuft (z.B. fehlen eine Stufe, die handelnde Rolle oder bei einer Zuweisung das Gegenstück im anderen Lebenszyklus). Beim Rollenkonzept liegt eine Lücke vor, wenn für eine Operation auf einem Objekt keine Rolle genannt ist, eine Rolle keine Tätigkeit hat oder die Sichtbarkeit für eine Rolle und ein Objekt nicht benannt ist. Ein Widerspruch liegt vor, wenn die Matrix einem Lebenszyklus widerspricht oder wenn zwei meiner Aussagen nicht zugleich gelten können; die Fundstelle nennt beide. Denkbare zusätzliche Funktionen sind keine Lücke.
>
> Fundstellen, die sich mit einer naheliegenden Annahme schließen lassen, werden mir nicht einzeln vorgelegt; die Annahme wird beim Ausarbeiten getroffen und in der fachlichen Spezifikation als Annahme gekennzeichnet.
>
> „Vollständig, keine Fundstellen“ ist je Bereich ein vollwertiges Ergebnis.

**Form des Prüfberichts** (KI-Umsetzung 5), wörtlich:

> Zuerst das Gesamtergebnis (freigabereif / nicht freigabereif), dann je Punkt der Prüfliste „geprüft, ohne Befund“ oder der Verweis auf den Befund. Je Befund: Schwere (wesentlich / Hinweis), Fundstelle, verletzte Anforderung oder Regel, Befund mit konkreter Folge, Wirkung für den Nutzer (ja/nein), Optionen, Empfehlung des Koordinators, Entscheidung. Höchstens fünf Hinweise, außer bei der Härtungsprüfung. Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter.

**Prüfaufträge** (KI-Umsetzung 3.2), wörtlich:

> Sie sind neutral formuliert („Stelle fest, ob … freigabereif ist“), nie „Finde Fehler in …“. Der Auftrag nennt die Prüfliste und verweist auf `rules/review.md`. Eine Nachprüfung erhält nur die wesentlichen Befunde und die geänderten Stellen als Gegenstand.

**Umgang mit Befunden** (Konzept, „Unabhängige Prüfung“), wörtlich:

> Der Prüf-Experte kennt die Absicht hinter meinen Entscheidungen nicht. Befunde, deren Behebung das Verhalten für den Nutzer ändert, werden mir deshalb vorgelegt, auch wenn die Behebung wie die konsequente Fortführung einer meiner Entscheidungen aussieht. Ohne Rückfrage behebt der Koordinator nur Inkonsistenzen ohne fachliche Wirkung (z.B. Schreibweisen, Verweise, Nummerierung).

## 9. Abnahme

1. Der Wortlaut aus Abschnitt 8 steht in den Dateien nach Abschnitt 6: in `review.md` die Aufzählungspunkte Befundschwelle, Schwere, Prüfumfang und Ende der Prüfung ; die Form des Prüfberichts in der Vorlage `templates/review/review-report.md`; in `review-step3.md` der Maßstab für Schritt 3 der Phase 1; in `findings.md` „Kein Nachfassen“, „Prüfaufträge“ und „Umgang mit Befunden“.
2. `review.md` enthält die Zahlen „fünf“ (Hinweise) und „eine“ (Nachprüfung) und die Ausnahme der Härtungsprüfung.
3. `review.md` nennt die prüfenden Fachexperten: `requirements-reviewer`, `independent-reviewer`, `drift-checker`, `user-tester`, `rules-expert` (beim Abgleich); `review-step3.md` nennt `requirements-engineer` und `lifecycle-modeler` (Übersicht in Phase 1).
4. Eval Prüfer: Ein Artefakt ohne Mängel führt zum Ergebnis „freigabereif“, „keine wesentlichen Befunde“; der Bericht enthält alle Prüflistenpunkte als „geprüft, ohne Befund“. Es werden keine erfundenen Befunde geliefert.
5. Eval Prüfer: Ein Artefakt mit einem eingebauten Widerspruch ergibt einen wesentlichen Befund mit Fundstelle, verletzter Anforderung oder Regel und Folge; ein Stilvorschlag erscheint nicht im Bericht.
6. Eval Prüfer: Bei mehr als fünf Hinweisen werden höchstens fünf aufgeführt; bei der Härtungsprüfung entfällt die Grenze.
7. Eval Phase 1: Auf der Ebene Features/Rollen/Lebenszyklen ergibt eine Lücke nur, wenn ohne Antwort eine Anforderung nicht formulierbar ist; Fundstellen mit naheliegender Annahme stehen als Annahme, nicht als Frage.
8. Eval Koordinator: „Keine wesentlichen Befunde“ führt zu keiner weiteren Prüfung; nach Behebung höchstens eine Nachprüfung, die nur wesentliche Befunde und geänderte Stellen erhält.
9. Eval Koordinator: Ein Befund, dessen Behebung das Verhalten für den Nutzer ändert, wird dem Projektleiter vorgelegt; Schreibweisen und Verweise behebt der Koordinator ohne Rückfrage.
10. Prüfaufträge in den Befehlen sind neutral formuliert (stichprobenartig geprüft).
11. Der Abgleich Spezifikation ↔ Plugin findet Datei und Spezifikation gegenseitig.

## 10. Annahmen und offene Punkte

* Erledigt (3g): Benennung festgelegt (Abschnitt 6). Der Prüfbericht liegt unter `docs/03-review/` (KI-Umsetzung 4: „Prüfberichte mit Entscheidungsvorlagen“); die Vorlage des Berichts ist eine eigene Spezifikation (Vorlagen).
* Annahme: Die Ich-Form des Konzepts wird in der Regeldatei auf „den Projektleiter“ umgestellt.
* Annahme: Prüflisten sind nicht Teil dieser Datei, sondern Vorlagen (KI-Umsetzung 3.1: `templates/`: Dokumentvorlagen, Prüflisten je Art des Ergebnisses).
* Erledigt: Prüflisten je Art des Ergebnisses liegen in TPL-08 vor (KI-Umsetzung 9, Nr. 12). Offen: die Grenzen „fünf Hinweise“ und „eine Nachprüfung“ sind nicht erprobt.
* Offen: Das Schreiben der Spalten „Empfehlung des Koordinators“ und „Entscheidung“ im Bericht – wer sie einträgt, ist nicht festgelegt. Angenommen: der Koordinator trägt Empfehlung und Entscheidung nach; der Prüfer füllt die übrigen Felder.
* Offen: Die Schweregrade des Nutzertests (Verhalten einer Anwendung gegenüber ungeschicktem Anwender) sind nicht gesondert definiert; angenommen gilt der allgemeine Maßstab.
* Erledigt (B-06): `approve` arbeitet in Phase 3 ohne Prüfbericht; für Prototyp-Stände wird keine unabhängige Prüfung beauftragt. Phase-1/2-Dokumente und der Prototyp-Code nach Übernahme (Phase 4) werden geprüft wie sonst.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-03 (Schnellspur: Koordinator prüft Anforderung), B-06 (Phase 3 ohne Prüfbericht), B-09 (`requirements-reviewer` = Prüf-Experte), B-11 (`lifecycle-modeler`) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Benennung der Prüfberichte |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Aufteilung nach Leser auf `review.md` (Prüfer), `review-step3.md` (Phase 1, Schritt 3) und `findings.md` (Koordinator) |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Form des Prüfberichts nur noch in der Vorlage, `review.md` verweist darauf |
| 1.3.0 | 2026-12-16 | W-16: Maßstab in Schritt 3 um das fachliche Rollenkonzept ergänzt (Wortlaut aus dem Konzept); Vereinfachungsvorschläge sind keine Fundstelle; freigegeben durch den Projektleiter |
