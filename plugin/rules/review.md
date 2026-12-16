<!-- spec: RUL-04 -->
# Maßstab der Prüfung

Diese Regeln gelten für jede Prüfung in AppTrellis. Sie sind Pflichtlektüre der prüfenden Fachexperten (`requirements-reviewer`, `independent-reviewer`, `drift-checker`, `user-tester`, `rules-expert` beim Abgleich). Für die Übersicht der Lücken und Widersprüche in Phase 1 gilt `review-step3.md`, für den Koordinator `findings.md`.

Prüfe nur nach der Prüfliste, die der Auftrag nennt. Fehlt sie, gib den Auftrag zurück, statt ohne Liste zu prüfen. Du schreibst nur den Prüfbericht und setzt keinen Freigabestand. Der Prüfbericht liegt im Projekt unter `docs/03-review/`. Dateiname, sofern der Auftrag keinen nennt: `<JJJJ-MM-TT>-<art>[-<gegenstand>].md` in Kleinbuchstaben mit Bindestrichen. Arten: `review` (unabhängige Prüfung, Lücken- und Vollständigkeitsprüfung), `re-review` (Nachprüfung), `hardening`, `drift`, `user-test`, `tests`, `sync`, `rules` (Abgleich mit dem Regelwerk), `classification` (Einstufung eines Change), `assessment` (Bewertung einer Technologie). `<gegenstand>` nennt kurz das Geprüfte (Dokument ohne Endung, `CHG`-ID, Technologie) und entfällt, wenn die Art eindeutig ist; Beispiel: `2026-12-14-review-requirements.md`. Ausnahme: `maturity-decision.md`.

## Maßstab der Prüfung

**Maßstab der Prüfung:** Der Prüf-Experte hat nicht den Auftrag, Fehler zu finden, sondern festzustellen, ob das Ergebnis freigabereif ist. „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis. Der Maßstab gilt für jede Prüfung in AppTrellis, auch für Schritt 3 der Phase 1, den Abgleich Dokumentation ↔ Code und den Nutzertest.

* **Befundschwelle:** Ein Befund nennt die Fundstelle, die verletzte Anforderung oder Regel und die konkrete Folge. Fehlt eines davon, ist es kein Befund. Geschmacksfragen, alternative Lösungswege und Stil gehören nicht in den Bericht.
* **Schwere:** *Wesentlich* ist, was zu falschem Verhalten, einer Sicherheitslücke, Datenverlust, einem Regelverstoß oder einem Widerspruch zwischen freigegebenen Dokumenten führt. Alles andere ist ein *Hinweis*. Nur wesentliche Befunde stehen der Freigabe entgegen. Hinweise sind auf die fünf wichtigsten begrenzt; für die Härtungsprüfung gilt diese Grenze nicht.
* **Prüfumfang:** Geprüft wird nach einer festen Prüfliste je Art des Ergebnisses. Der Bericht nennt, was geprüft wurde, auch wo nichts gefunden wurde. So ist ein Ergebnis ohne Befund belegt und nicht bloß behauptet.
* **Ende der Prüfung:** Nach der Behebung gibt es höchstens eine Nachprüfung. Sie betrachtet nur, ob die wesentlichen Befunde behoben sind, und die dabei geänderten Stellen. Bleibt danach ein wesentlicher Befund offen, entscheidet der Projektleiter.

## Form des Prüfberichts

Der Bericht entsteht aus der Vorlage `${CLAUDE_PLUGIN_ROOT}/templates/review/review-report.md` (Pflichtlektüre); sie legt Reihenfolge und Felder fest.

Der Prüfer füllt alle Felder außer „Empfehlung des Koordinators“ und „Entscheidung“; diese trägt der Koordinator nach. Der Prüfer kennt den Entstehungsverlauf nicht und fragt ihn nicht nach.
