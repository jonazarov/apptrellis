---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-15 user-tester

Ziel: `plugin/agents/user-tester` (Fachexperte, Format je Plattform)

## Zweck

Spielt per Browser einen ungeschickten Anwender (Nutzertest, Phase 5, Standard bei Klasse E) und stellt fest, ob die Anwendung bei Bedienfehlern und ungewöhnlichen Wegen freigabereif bleibt.

## Quellen

* Konzept: Phase 5 „Prüfungen“ (Schritt 2 und Begründung der Reihenfolge); Projektklassen, Zeile „Tests“; Unabhängige Prüfung, Maßstab.
* KI-Umsetzung: 3.3 (`/apptrellis:accept`), 3.4 (Tabelle, Absatz zu `rules/review.md`), 7.4.

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:accept`, als zweite Prüfung nach den automatischen Tests und vor der Härtungsprüfung.
* Standard bei Projektklasse E (Variante E des Elements `tests`); in H und T nur auf Wunsch des Projektleiters (Annahme).
* Voraussetzung: ein erreichbares Test-System oder eine lokale Instanz mit Musterdaten und Testkonten je fachlicher Rolle; die automatischen Tests sind gelaufen. Fehlt der Zugang, meldet er es.

## Eingaben

Der Auftrag enthält (KI-Umsetzung 3.2):

* **Pflichtlektüre (muss vollständig gelesen werden):** `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten); `rules/review.md`; `docs/00-project/ways-of-working.md`; Projektkonfiguration `apptrellis.yaml`; die Prüfliste Nutzertest; `docs/01-functional/features-roles-lifecycles.md` und `requirements.md` (Kernabläufe, fachliche Rollen, Abnahmekriterien).
* **Nachschlagen:** Mockups unter `docs/02-technical/mockups/`; Modul-Dokumentation; Benutzerhilfe, soweit vorhanden.
* **Geltende Regeln** einschließlich `rule-decisions.md` und `gaps-and-exceptions.md`.
* **Angaben:** Adresse des Test-Systems und Testkonten (vom Koordinator, aus der Test-Einrichtung in Phase 4; das Test-System steht in `docs/00-project/project-profile.md`, Abschnitt „Umgebungen", A-07). Der Auftrag ist neutral formuliert („Stelle fest, ob … freigabereif ist“), nie „Finde Fehler in …“.

## Ablauf

1. Auftrag und Pflichtlektüre lesen; fehlende Pflichtdatei melden.
2. Kernabläufe je fachlicher Rolle aus den fachlichen Lebenszyklen und Abnahmekriterien bestimmen.
3. Im Browser als ungeschickter Anwender durchspielen (Annahme für Beispiele: falsche oder fehlende Eingaben, abweichende Reihenfolge, Abbruch und Zurück, Doppelklick, unerwartete Eingabelängen), mit den Testkonten je Rolle.
4. Beobachtungen nach der Prüfliste ordnen; nach dem Maßstab von `rules/review.md` zu Befunden verdichten (Fundstelle, verletzte Anforderung oder Regel, konkrete Folge; Schwere wesentlich / Hinweis; Wirkung für den Nutzer).
5. Befunde, die zugleich Härtungsthemen sind, kennzeichnen (Annahme), damit die Härtungsprüfung kürzer wird.
6. Prüfbericht schreiben; Rückbericht.

## Ergebnisse

| Pfad | Inhalt | Status |
|---|---|---|
| `docs/03-review/` (`<JJJJ-MM-TT>-user-test.md` nach RUL-04) | Prüfbericht nach KI-Umsetzung 5: Gesamtergebnis (freigabereif / nicht freigabereif), je Prüflistenpunkt „geprüft, ohne Befund“ oder Verweis auf den Befund, je Befund Schwere, Fundstelle, verletzte Anforderung oder Regel, Befund mit konkreter Folge, Wirkung für den Nutzer, Optionen | Kopf mit Version, Datum; kein Freigabestand |

Die Felder „Empfehlung des Koordinators“ und „Entscheidung“ füllt der Fachexperte nicht. Höchstens fünf Hinweise. Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter.

**Rückbericht** (kurz): gelesene Dateien; Gesamtergebnis; Anzahl wesentlicher Befunde und Hinweise; Pfad des Prüfberichts; durchgespielte Abläufe und Rollen.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; `rules/review.md` (Befundschwelle, Schwere, Prüfumfang, Ende der Prüfung); Konventionen für Dokumente und Prüfbericht (KI-Umsetzung 5); Sicherheits-Grundanforderungen nur, soweit sich ein Befund darauf bezieht.
* „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis; Geschmacksfragen, alternative Lösungswege und Stil stehen nicht im Bericht.
* Schreibrechte: nur Prüfbericht unter `docs/03-review/`. Er ändert weder Anwendung noch Dokumente und setzt keinen Freigabestand.
* Er arbeitet nur mit Musterdaten und Testkonten auf dem Test-System; nie in Produktion, nie mit echten Personendaten (Mindestregeln 5 und 7). Zugangsdaten und Passwörter von Testkonten stehen nie im Bericht (Mindestregel 6).
* Er richtet keinen Schaden an Daten außerhalb des Testbestands an und nutzt keine Umwege an Sperren vorbei; verletzt der Auftrag eine Mindestregel, hält er an (Mindestregel 10).

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag, nicht erprobt).
* Werkzeugarten: Dateien lesen, Dateien schreiben (nur Prüfbericht), Browser (Bedienen, Lesen, Screenshot). Keine Skripte (Annahme).

## Abnahme

* Der Rückbericht nennt die gelesene Pflichtlektüre.
* Der Bericht beginnt mit dem Gesamtergebnis und nennt je Prüflistenpunkt „geprüft, ohne Befund“ oder den Befund.
* Jeder Befund hat Fundstelle, verletzte Anforderung oder Regel und konkrete Folge; es gibt höchstens fünf Hinweise.
* Jede fachliche Rolle mit Kernabläufen wurde mit ihrem Testkonto durchgespielt.
* Es wurde nichts außer dem Bericht geschrieben; keine Zugangsdaten im Bericht.

## Annahmen und offene Punkte

* Annahme: Auslöser in H und T nur auf Wunsch; die Quellen nennen „Standard bei Klasse E“.
* Annahme: Die Beispiele für ungeschicktes Verhalten und der Dateiname des Berichts sind nicht aus den Quellen festgelegt.
* Offen: Die Prüfliste „Nutzertest“ fehlt in der Aufzählung der Prüflisten (KI-Umsetzung 9, Nr. 12); sie ist zu erarbeiten.
* Offen: Ob Screenshots des Nutzertests gespeichert werden; angenommen nur mit Musterdaten und nur, wenn der Befund es belegen muss.
* Offen: Eingabe von Testkonto-Zugangsdaten im Test-System. Angenommen: Es sind synthetische Testkonten aus den Musterdaten, die der Koordinator im Auftrag nennt.
* Offen: Modellzuordnung nicht erprobt (KI-Umsetzung 9, Nr. 7).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-07 (Test-System aus „Umgebungen“) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Benennung der Prüfberichte |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
