---
status: approved
version: 1.4.0
date: 2026-12-16
---

# CMD-13 `/apptrellis:sync`

Ziel in `plugin/`: `skills/sync/SKILL.md`

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Ablauf](#ablauf)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Modellklasse und Werkzeuge](#modellklasse-und-werkzeuge)
9. [Abnahme](#abnahme)
10. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)
11. [Änderungsprotokoll](#änderungsprotokoll)

## Zweck

Abgleich der Grundlagen: prüfen, ob eine neuere Fassung von AppTrellis oder des Regelwerks vorliegt; benennen, was sich geändert hat, was im Projekt nachzuholen wäre und ob neue Widersprüche entstanden sind; den Projektleiter entscheiden lassen (jetzt, später, bewusst nicht) und die Entscheidung dokumentieren.

## Quellen

* Konzept: Grundsätze „Abgleich der Grundlagen“ und „Regelwerk einer Organisation“ (Tabelle der Abweichungen); Phase 6 (Abgleich zu Beginn jedes Change oberhalb der Schnellspur); „Lernen aus der Zusammenarbeit“ (Übernommene Änderungen erreichen die Projekte über den Abgleich); Mindestregel 9; Gesprächsführung.
* KI-Umsetzung: 3.3 (`sync`, letzter Absatz), 3.4 (`rules-expert`), 3.6 (`synced`), 3.7 (Erstabgleich, Abgleich der Grundlagen), 4, 8 (Aktualisierung, `plugin/CHANGELOG.md`); Entscheidungen B-01, B-04.

## Auslöser und Voraussetzungen

* Auslöser: Befehl des Projektleiters; Aufruf aus `/apptrellis:change` oberhalb der Schnellspur; Hinweis aus `/apptrellis:status` bei abweichenden Fassungen.
* Voraussetzung: `apptrellis.yaml` mit Block `synced` (Fassung von AppTrellis, Regelwerk oder `none`). Fehlt er, melden und auf `/apptrellis:setup` verweisen.

## Eingaben

* Start (KI-Umsetzung 3.3, letzter Absatz): `tools/brief.py start sync` (TOL-09) prüft Voraussetzungen (Zeilen `STOP`, `HINWEIS`) und gibt den Stand in Kurzform aus: Konfiguration mit vermerkten Fassungen `synced`, Plugin-Version in der Kopfzeile, Prozesselement `rulebook`, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen, Regelentscheidungen; fehlende Voraussetzungen werden gemeldet, statt Annahmen zu treffen.
* Pflichtlektüre: die Leseliste aus der Ausgabe (Lesetabelle `rules/reading.yaml`: `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`); bei Regelwerk `docs/00-project/rulebook-profile.md`; `plugin/CHANGELOG.md` von AppTrellis ab der vermerkten Fassung (B-04), aber erst nach dem Versionsvergleich und nur, wenn die Fassung neuer ist. Vor dem Auftrag an den `rules-expert`: `rules/delegation.md`; vor dem Umgang mit dessen Bericht: `rules/findings.md`.
* Nachschlagen: `docs/00-project/rule-decisions.md` (Kurzfassung in der Ausgabe), Quelle des Regelwerks laut Profil (Repo, Ordner, Dokumente) und dessen Änderungen seit dem vermerkten Stand; `rules/security-baseline.md`.
* Angaben des Projektleiters: Entscheidung je Gegenstand (jetzt, später, bewusst nicht).

## Ablauf

1. **Startschritte.** Start über `tools/brief.py` ausführen (Annahme A1: keine Eröffnung und kein Sitzungsziel, wenn aus `change` aufgerufen).
2. **Plugin aktualisieren.** `tools/brief.py update` (TOL-09) vergleicht die installierte Fassung des Plugins mit dem neuesten Release-Tag `v<x.y.z>` der Quelle des Marketplaces (nur lesend) und nennt bei neuerer Fassung die Befehle zur Aktualisierung (`claude plugin marketplace update <marketplace>`, `claude plugin update <plugin>@<marketplace> --scope <bereich>`). Rückfrage mit Optionen: jetzt aktualisieren (der Koordinator führt die Befehle im Projektordner aus; schlägt das fehl, nennt er sie zur Ausführung im Terminal), Befehle nur anzeigen, mit der installierten Fassung fortfahren. Nach einer Aktualisierung endet der Befehl: Die neue Fassung gilt erst nach `/reload-plugins` oder in einer neuen Sitzung (Eingabe durch den Projektleiter); danach wird `sync` erneut aufgerufen. Ist die automatische Aktualisierung des Marketplaces aus, weist der Koordinator darauf hin. Ohne Git, Netz oder Release-Tag geht es mit der installierten Fassung weiter (Annahme A5).
3. **Fassungen bestimmen.** Vermerkte Fassung (`synced.apptrellis`, `synced.rulebook`) und aktuelle Fassung von AppTrellis (Plugin-Version) stehen in der Ausgabe von `brief.py`; die aktuelle Fassung des Regelwerks wird nach dessen Quelle ermittelt. Ohne Regelwerk (`none`) entfällt der Teil Regelwerk.
4. **Gleiche Fassung.** Liegt keine neuere Fassung vor, Ergebnis „keine neuere Fassung“ melden, Folge-Befehle nennen; nichts ändern; `plugin/CHANGELOG.md` wird dann nicht gelesen.
5. **AppTrellis, neuere Fassung.** Aus `plugin/CHANGELOG.md` je Version zwischen vermerktem und aktuellem Stand zusammenstellen: was sich ändert, was bestehende Projekte nachholen müssen. Mit dem Projekt abgleichen: welche Projektergebnisse, Dokumente, Konfigurationen oder Vorlagen betroffen wären.
6. **Regelwerk, neuere Fassung.** Der `rules-expert` wird mit Auftrag, Profil, bisherigen Regelentscheidungen, Regeln von AppTrellis und den Änderungen seit dem vermerkten Stand beauftragt (nur Bericht und Aktualisierung des Regelwerk-Profils nach Freigabe). Er stellt Regel für Regel gegenüber und ordnet nach der Tabelle: strenger (Vermerk, strengere Regel gilt, ohne Rückfrage), lockerer (Vermerk, Regel von AppTrellis gilt, ohne Rückfrage), echter Widerspruch (Entscheidung des Projektleiters; die betroffene Arbeit ruht bis dahin, alles Übrige läuft weiter). Es gilt der Maßstab der Prüfung (`rules/review.md`). Der Auftrag folgt `rules/delegation.md`; die Pflichtlektüre aus dem Plugin steht in der Datei des Fachexperten.
7. **Vorlage.** Dem Projektleiter wird in einer Datei (Annahme A2: `docs/03-review/`) vorgelegt: Änderungen, Nachholbedarf (mit betroffenen Dateien), neue Widersprüche (beide Regeln im Wortlaut). Im Gespräch wird darauf verwiesen; Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter.
8. **Entscheidung.** Rückfrage mit Optionen je Gegenstand (AppTrellis, Regelwerk): jetzt abgleichen, später, bewusst nicht. Widersprüche werden einzeln entschieden.
   * Jetzt: Nachholbedarf wird abgearbeitet oder als Folgearbeit festgehalten; neue Widerspruchsentscheidungen in `rule-decisions.md` (beide Regeln im Wortlaut, Entscheidung, Begründung, Geltungsbereich, Datum); Vermerke strenger/lockerer ebenfalls dort. Danach wird `synced` über `tools/project_config.py mark-synced` aktualisiert (B-01; Annahme A3).
   * Später: Eintrag in `gaps-and-exceptions.md` (was, warum, wer, bis wann); `synced` bleibt.
   * Bewusst nicht: Begründung in `decisions.md`; `synced` bleibt (Annahme A4).
9. **Mockups des Entwurfs trennen.** Meldet `brief.py` „Mockups ohne Schritt“ (Dateien direkt in `docs/02-technical/mockups/`, frühere Ablage), legt der Koordinator dem Projektleiter die Zuordnung je Datei vor (Baustein oder Oberfläche; aus Inhalt und Baustein-Katalog abgeleitet) und verschiebt nach Zustimmung mit `git mv` nach `components/` bzw. `surfaces/`; `index.html` bleibt. Verweise in `index.html`, den übrigen Mockups und der Dokumentation werden angepasst und mit einer Suche nach den alten Pfaden geprüft.
10. **Freigabestand.** Nennt die Ausgabe von `brief.py` Phasenschritte im Stand `legacy` (Status noch im Kopf der Dokumente), wird die Übernahme angeboten: `tools/approval.py import-legacy` (TOL-11) zeigt den Vorschlag; nach Zustimmung des Projektleiters legt der Aufruf mit `--write` für Schritte, deren Dokumente alle `approved` tragen, einen Eintrag in `docs/00-project/approvals.yaml` an und ändert die Dokumente nicht; die Mockups werden vorher getrennt (Schritt 9); die alten Kopfeinträge entfallen erst, wenn ein Dokument bearbeitet wird. Das wird mit einem Satz in `docs/00-project/ways-of-working.md` festgehalten. Fehlt dem Projekt ein Schritt, den die aktuelle Fassung kennt (z.B. das Rollenkonzept in `features-roles-lifecycles.md`), wird er genannt; der Projektleiter entscheidet: nachholen oder bewusst auslassen (`DEC`). Ein fehlender Zwischenschritt sperrt nichts.
11. **Protokoll.** Jede Entscheidung wird in `decisions.md` (mit `DEC`-ID) protokolliert.
12. **Abschluss.** Folge-Befehle je mit Zweck nennen (z.B. `configure`, `approve`, `change`, `status`).

Verzweigung nach Projektkonfiguration: Element `rulebook` bestimmt, ob ein Regelwerk zu betrachten ist (H: nur Regeln von AppTrellis; T, E: wird erfragt, daher meist vorhanden).

## Ergebnisse

* Abgleichsbericht mit Entscheidungsvorlage (Annahme A2: `docs/03-review/`).
* Aktualisiert: `apptrellis.yaml` (nur `synced`), `rulebook-profile.md` (Fassung), `rule-decisions.md`, `decisions.md`, `gaps-and-exceptions.md`, `approvals.yaml` (nur über `approval.py import-legacy`), `ways-of-working.md`; abhängig von der Entscheidung.
* Rückbericht an den Koordinator: Fassungen, Entscheidung je Gegenstand, neue Widersprüche, Nachholbedarf.

## Regeln und Grenzen

* Geltende Regeln: `rules/core-rules.md`, `rules/conversation.md`, `rules/findings.md` (Koordinator), `rules/review.md` (Maßstab der Prüfung).
* Ein Regelwerk ändert AppTrellis nie; Entscheidungen gelten für das Projekt.
* Der Befehl schreibt `apptrellis.yaml` nur über `tools/project_config.py mark-synced` (B-01) und ändert andere Teile der Projektkonfiguration nicht (nur `configure`); wirkt eine neue Fassung auf Prozesselemente, wird auf `configure` verwiesen.
* Keine automatische Entscheidung über „jetzt“: Ohne Antwort des Projektleiters bleibt es bei der Vorlage.
* Echter Widerspruch: Arbeit ruht in dem betroffenen Bereich; keine Umwege.

## Modellklasse und Werkzeuge

Beauftragter Fachexperte: `rules-expert` (mittel; Schreibrechte: Regelwerk-Profil, Bericht). Werkzeuge: Datei lesen und schreiben, Befehl ausführen (`brief.py`), Rückfrage mit Optionen, Fachexperte beauftragen, Zugriff auf die Quelle des Regelwerks und auf die aktuelle Fassung von AppTrellis (Git bzw. Dateizugriff).

## Abnahme

* Liegt in der Quelle des Marketplaces eine neuere Fassung des Plugins als die installierte vor, nennt der Befehl beide Fassungen und die Befehle zur Aktualisierung, führt sie nur nach Rückfrage aus und endet danach mit dem Hinweis auf `/reload-plugins` und erneuten Aufruf.
* Ist die vermerkte Fassung gleich der aktuellen, wird nichts verändert und „keine neuere Fassung“ gemeldet.
* Bei neuerer Fassung nennt die Vorlage: Änderungen, Nachholbedarf, neue Widersprüche, je mit Fundstelle.
* Strengere und lockerere Regelwerk-Regeln werden ohne Rückfrage vermerkt; echte Widersprüche werden dem Projektleiter vorgelegt, die betroffene Arbeit ruht.
* Jede Entscheidung (jetzt, später, bewusst nicht) steht in `decisions.md`; „später“ zusätzlich in `gaps-and-exceptions.md`.
* Widerspruchsentscheidungen enthalten beide Regeln im Wortlaut, Entscheidung, Begründung, Geltungsbereich, Datum.
* Bei Phasenschritten im Stand `legacy` zeigt der Befehl den Vorschlag von `approval.py import-legacy`, schreibt erst nach Zustimmung (`--write`) und hält die Übernahme in `ways-of-working.md` fest; fehlende Schritte der aktuellen Fassung werden genannt, die Entscheidung (nachholen oder bewusst auslassen, mit `DEC`) trifft der Projektleiter; ein fehlender Zwischenschritt sperrt nichts.
* Liegen Mockups direkt in `docs/02-technical/mockups/`, schlägt der Befehl die Zuordnung vor und verschiebt erst nach Zustimmung; danach liegt dort außer `index.html` keine Datei mehr, und kein Verweis nennt einen alten Pfad.
* Aus `change` aufgerufen läuft der Befehl nur oberhalb der Schnellspur.
* Der Befehl ändert in `apptrellis.yaml` ausschließlich `synced`, und zwar nur über `tools/project_config.py mark-synced`.

## Annahmen und offene Punkte

* A1: Aus `change` aufgerufen übernimmt `sync` das Gespräch ohne eigene Eröffnung.
* A2 erledigt (3g): Abgleichsbericht `docs/03-review/<JJJJ-MM-TT>-sync.md` (RUL-04); Ablage in `docs/03-review/` („Prüfberichte, Abnahme, Abgleich“, KI-Umsetzung 4).
* A3: `synced` wird erst nach „jetzt abgleichen“ und abgeschlossenem Nachholen aktualisiert. Teilweises Nachholen: offen.
* A4: Bei „bewusst nicht“ bleibt der vermerkte Stand; ob die Fassung als „zur Kenntnis genommen“ zu vermerken ist, damit nicht bei jedem Change erneut gefragt wird, ist nicht festgelegt.
* O1: Erledigt (B-04): `CHANGELOG.md` liegt in `plugin/` und wird mitinstalliert. Offen bleibt, wie die „aktuelle Fassung“ ermittelt wird (Annahme: Version in `plugin.json`, ausgegeben in der Kopfzeile von `brief.py`).
* O2: Erledigt (B-01): `apptrellis.yaml` wird nur über `tools/project_config.py` geschrieben; `sync` nutzt `mark-synced`.
* A5: Die verfügbare Fassung ist der neueste Release-Tag der Quelle (PKG-04: Tag nach jeder Veröffentlichung). Die Befehle `claude plugin …` sind laut Dokumentation von Claude Code für Shell und Skripte gedacht; dass sie aus der Sitzung heraus laufen, ist unter Windows erprobt, sonst nicht zugesichert; deshalb die Ausweichlösung „im Terminal ausführen“.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-01 (`mark-synced`, O2 erledigt), B-04 (`plugin/CHANGELOG.md`, O1 erledigt) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Benennung der Prüfberichte |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`; Versionsvergleich aus der Ausgabe, `CHANGELOG.md` erst bei neuerer Fassung; Auftrag nach `rules/delegation.md` und `rules/agent-contract.md`, Umgang mit Befunden nach `rules/findings.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.3.0 | 2026-12-15 | Neuer Schritt 1: installierte gegen verfügbare Fassung des Plugins prüfen (`brief.py update`), Befehle zur Aktualisierung ausführen oder anbieten (A5); freigegeben durch den Projektleiter |
| 1.4.0 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; Umzug der Mockups des Entwurfs nach `mockups/components/` und `mockups/surfaces/`; freigegeben durch den Projektleiter |
