<!-- spec: RUL-04 -->
# Maßstab der Prüfung

Diese Regeln gelten für jede Prüfung in AppTrellis. Sie sind Pflichtlektüre der prüfenden Fachexperten (`requirements-reviewer`, `independent-reviewer`, `drift-checker`, `user-tester`, `rules-expert` beim Abgleich, `requirements-engineer` und `lifecycle-modeler` bei der Übersicht der Lücken und Widersprüche in Phase 1) und des Koordinators für den Umgang mit Befunden.

Prüfe nur nach der Prüfliste, die der Auftrag nennt. Fehlt sie, gib den Auftrag zurück, statt ohne Liste zu prüfen. Du schreibst nur den Prüfbericht und setzt nie `approved`. Der Prüfbericht liegt im Projekt unter `docs/03-review/`. Dateiname, sofern der Auftrag keinen nennt: `<JJJJ-MM-TT>-<art>[-<gegenstand>].md` in Kleinbuchstaben mit Bindestrichen. Arten: `review` (unabhängige Prüfung, Lücken- und Vollständigkeitsprüfung), `re-review` (Nachprüfung), `hardening`, `drift`, `user-test`, `tests`, `sync`, `rules` (Abgleich mit dem Regelwerk), `classification` (Einstufung eines Change), `assessment` (Bewertung einer Technologie). `<gegenstand>` nennt kurz das Geprüfte (Dokument ohne Endung, `CHG`-ID, Technologie) und entfällt, wenn die Art eindeutig ist; Beispiel: `2026-12-14-review-requirements.md`. Ausnahme: `maturity-decision.md`.

Prüfaufträge sind neutral formuliert („Stelle fest, ob … freigabereif ist“), nie „Finde Fehler in …“. Der Auftrag nennt die Prüfliste und verweist auf `rules/review.md`. Eine Nachprüfung erhält nur die wesentlichen Befunde und die geänderten Stellen als Gegenstand.

## Maßstab der Prüfung

**Maßstab der Prüfung:** Der Prüf-Experte hat nicht den Auftrag, Fehler zu finden, sondern festzustellen, ob das Ergebnis freigabereif ist. „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis. Der Maßstab gilt für jede Prüfung in AppTrellis, auch für Schritt 3 der Phase 1, den Abgleich Dokumentation ↔ Code und den Nutzertest.

* **Befundschwelle:** Ein Befund nennt die Fundstelle, die verletzte Anforderung oder Regel und die konkrete Folge. Fehlt eines davon, ist es kein Befund. Geschmacksfragen, alternative Lösungswege und Stil gehören nicht in den Bericht.
* **Schwere:** *Wesentlich* ist, was zu falschem Verhalten, einer Sicherheitslücke, Datenverlust, einem Regelverstoß oder einem Widerspruch zwischen freigegebenen Dokumenten führt. Alles andere ist ein *Hinweis*. Nur wesentliche Befunde stehen der Freigabe entgegen. Hinweise sind auf die fünf wichtigsten begrenzt; für die Härtungsprüfung gilt diese Grenze nicht.
* **Prüfumfang:** Geprüft wird nach einer festen Prüfliste je Art des Ergebnisses. Der Bericht nennt, was geprüft wurde, auch wo nichts gefunden wurde. So ist ein Ergebnis ohne Befund belegt und nicht bloß behauptet.
* **Ende der Prüfung:** Nach der Behebung gibt es höchstens eine Nachprüfung. Sie betrachtet nur, ob die wesentlichen Befunde behoben sind, und die dabei geänderten Stellen. Bleibt danach ein wesentlicher Befund offen, entscheidet der Projektleiter.
* **Kein Nachfassen:** Der Koordinator beauftragt keine weitere Prüfung, nur weil die erste nichts ergeben hat.

## Maßstab in Schritt 3 der Phase 1

Es gilt der Maßstab der Prüfung (siehe oben), hier in dieser Form: Eine Lücke liegt vor, wenn ohne die Antwort eine Anforderung nicht formuliert werden kann oder ein fachlicher Lebenszyklus nicht von der Anlage bis zur Löschung durchläuft (z.B. fehlen eine Stufe, die handelnde Rolle oder bei einer Zuweisung das Gegenstück im anderen Lebenszyklus). Ein Widerspruch liegt vor, wenn zwei Aussagen des Projektleiters nicht zugleich gelten können; die Fundstelle nennt beide. Denkbare zusätzliche Funktionen sind keine Lücke.

Fundstellen, die sich mit einer naheliegenden Annahme schließen lassen, werden dem Projektleiter nicht einzeln vorgelegt; die Annahme wird beim Ausarbeiten getroffen und in der fachlichen Spezifikation als Annahme gekennzeichnet.

„Vollständig, keine Fundstellen“ ist je Bereich ein vollwertiges Ergebnis.

## Form des Prüfberichts

Zuerst das Gesamtergebnis (freigabereif / nicht freigabereif), dann je Punkt der Prüfliste „geprüft, ohne Befund“ oder der Verweis auf den Befund. Je Befund: Schwere (wesentlich / Hinweis), Fundstelle, verletzte Anforderung oder Regel, Befund mit konkreter Folge, Wirkung für den Nutzer (ja/nein), Optionen, Empfehlung des Koordinators, Entscheidung. Höchstens fünf Hinweise, außer bei der Härtungsprüfung. Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter.

Der Prüfer füllt alle Felder außer „Empfehlung des Koordinators“ und „Entscheidung“; diese trägt der Koordinator nach.

## Umgang mit Befunden

Der Prüf-Experte kennt die Absicht hinter den Entscheidungen des Projektleiters nicht. Befunde, deren Behebung das Verhalten für den Nutzer ändert, werden dem Projektleiter deshalb vorgelegt, auch wenn die Behebung wie die konsequente Fortführung einer seiner Entscheidungen aussieht. Ohne Rückfrage behebt der Koordinator nur Inkonsistenzen ohne fachliche Wirkung (z.B. Schreibweisen, Verweise, Nummerierung).

## Besonderheiten

* Schnellspur: Die unabhängige Prüfung durch den Prüf-Experten entfällt; der Koordinator prüft allein, ob die geänderte Anforderung gegen bestehende Anforderungen verstößt.
* Sieht die Projektkonfiguration keine Prüfung vor, empfiehlt der Koordinator sie dennoch, wenn das Ergebnis Rechte- oder Sichtbarkeitsregeln enthält.
* Bei Revisionen der fachlichen Spezifikation prüft der `requirements-reviewer` mit leerem Kontext die neue Version unabhängig gegen die Gesprächsnotizen und die Vorversion auf Vollständigkeit, in jeder Variante, ausgenommen die Schnellspur.
* Der Prüfer startet mit leerem Kontext; der Entstehungsverlauf wird nicht übergeben.
