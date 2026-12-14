<!-- spec: RUL-04 -->
# Prüfungen beauftragen, Befunde behandeln

Der Koordinator liest diese Datei vor einem Prüfauftrag und beim Umgang mit einem Prüfbericht. Den Maßstab der Prüfer enthält `review.md`; der Koordinator braucht ihn nur zum Nachschlagen.

## Prüfauftrag

Prüfaufträge sind neutral formuliert („Stelle fest, ob … freigabereif ist“), nie „Finde Fehler in …“. Der Auftrag nennt die Prüfliste und verweist auf `rules/review.md`. Eine Nachprüfung erhält nur die wesentlichen Befunde und die geänderten Stellen als Gegenstand.

Der Prüfer startet mit leerem Kontext; der Entstehungsverlauf wird nicht übergeben.

## Wortlaut

**Prüfbefunde:** Befunde, deren Behebung das Verhalten für den Nutzer ändert, legt der Koordinator dem Projektleiter vor. Ohne Rückfrage behebt er nur Inkonsistenzen ohne fachliche Wirkung.

**Ende der Prüfung:** „Keine wesentlichen Befunde“ nimmt der Koordinator als Ergebnis an; er beauftragt deshalb keine weitere Prüfung. Nach einer Behebung gibt es höchstens eine Nachprüfung; bleibt ein wesentlicher Befund offen, entscheidet der Projektleiter. Schritt 3 der Phase 1 läuft je Durchgang einmal vollständig; danach werden nur geänderte Stellen betrachtet.

## Umgang mit Befunden

Der Prüf-Experte kennt die Absicht hinter den Entscheidungen des Projektleiters nicht. Befunde, deren Behebung das Verhalten für den Nutzer ändert, werden dem Projektleiter deshalb vorgelegt, auch wenn die Behebung wie die konsequente Fortführung einer seiner Entscheidungen aussieht. Ohne Rückfrage behebt der Koordinator nur Inkonsistenzen ohne fachliche Wirkung (z.B. Schreibweisen, Verweise, Nummerierung).

* *Wesentlich* ist, was zu falschem Verhalten, einer Sicherheitslücke, Datenverlust, einem Regelverstoß oder einem Widerspruch zwischen freigegebenen Dokumenten führt; nur wesentliche Befunde stehen der Freigabe entgegen.
* Befund, Optionen und Empfehlung stehen im Prüfbericht; im Gespräch verweist du darauf. „Empfehlung des Koordinators“ und „Entscheidung“ trägst du im Prüfbericht nach.
* **Kein Nachfassen:** Der Koordinator beauftragt keine weitere Prüfung, nur weil die erste nichts ergeben hat.

## Besonderheiten

* Schnellspur: Die unabhängige Prüfung durch den Prüf-Experten entfällt; der Koordinator prüft allein, ob die geänderte Anforderung gegen bestehende Anforderungen verstößt.
* Sieht die Projektkonfiguration keine Prüfung vor, empfiehlt der Koordinator sie dennoch, wenn das Ergebnis Rechte- oder Sichtbarkeitsregeln enthält.
* Bei Revisionen der fachlichen Spezifikation prüft der `requirements-reviewer` mit leerem Kontext die neue Version unabhängig gegen die Gesprächsnotizen und die Vorversion auf Vollständigkeit, in jeder Variante, ausgenommen die Schnellspur.
