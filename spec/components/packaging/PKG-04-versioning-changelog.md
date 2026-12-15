---
status: approved
version: 1.2.0
date: 2026-12-15
---

# PKG-04 – Versionierung und `plugin/CHANGELOG.md`

## Zweck

Legt fest, wie die eine Version des Plugin-Repos gezählt wird, wann sie erhöht wird und wie `plugin/CHANGELOG.md` aufgebaut ist, damit Projekte erkennen, was sie nachholen müssen.

## Quellen

* KI-Umsetzung: 3.1 („Eine Version und ein Änderungsprotokoll gelten für alles; Spezifikation, Plugin und Dokumentation ändern sich im selben Pull Request“; `plugin/CHANGELOG.md`: je Version, was sich ändert, was bestehende Projekte nachholen müssen); 3.7 (`sync` wertet `plugin/CHANGELOG.md` aus; `apptrellis.yaml` hält die abgeglichene Fassung); 3.8 (Änderungsweg: erst `spec/`, dann `plugin/` und `docs/`, dazu `plugin/CHANGELOG.md`); 8 (Aktualisierung: Version in `plugin.json` bei jeder Änderung erhöhen; `plugin/CHANGELOG.md` nennt je Version, was Projekte nachholen müssen).
* Konzept: Abgleich der Grundlagen (neue Fassung, was hat sich geändert, was ist nachzuholen).
* Die Versions-Nomenklatur `x.y.z` des Konzepts gilt für Projekte, nicht für das Plugin.

## Auslöser und Voraussetzungen

* **Auslöser:** jeder Pull Request im Plugin-Repo; Ergebnisse von `/apptrellis:learn-consolidate` und `/apptrellis:tech-promote` (mit erhöhter Version laut KI-Umsetzung 3.3 und 3.5).
* **Voraussetzungen:** PKG-01 (Manifest), PKG-03 (Prüfung).

## Eingaben

* `plugin/CHANGELOG.md` (die Datei liegt in `plugin/`, weil bei der Installation nur dieser Ordner kopiert wird und `sync` sie braucht; die Wurzel-README verweist darauf; B-04); `plugin/.claude-plugin/plugin.json`.
* Art der Änderung.

## Ablauf

**Versionsschema** (Annahme)

Version `x.y.z` (SemVer):

| Stelle | Erhöhung bei |
|---|---|
| `x` (Hauptversion) | Änderung, die bestehende Projekte zum Nachziehen zwingt: Format von `apptrellis.yaml` oder der Dokumentationsstruktur, geänderte oder neue Mindestregeln, umbenannte oder entfernte Befehle, Wechsel des Marketplace-Namens |
| `y` (Nebenversion) | neue oder erweiterte Funktion ohne Pflicht zum Nachziehen (neuer Befehl, neuer Fachexperte, neuer Technologie-Skill, neue Regel mit Übergangsfrist) |
| `z` (Fassung) | Korrektur ohne Wirkung auf Projektergebnisse (Textfehler, Prüffehler, Skriptfehler) |

Bis zur ersten Fassung, mit der ein Projekt die Phasen 0 bis 5 durchlaufen hat, bleibt `x` gleich 0 (`0.y.z`); die erste vollständige Fassung ist `1.0.0`. Die Version steht an einer Stelle: `plugin/.claude-plugin/plugin.json` (PKG-01); alle anderen Stellen (Marketplace, `plugin/CHANGELOG.md`, Hinweise) folgen ihr.

**Wann erhöht wird**

1. Jede Änderung unter `plugin/` erhöht die Version (sonst erreicht sie die Projekte nicht, KI-Umsetzung 8). Der Abgleich (PKG-03, Option `--base`) meldet es.
2. Eine Änderung nur in `spec/` oder `docs/` erhöht die Version nicht; sie wird unter „Unveröffentlicht“ festgehalten und gilt mit der nächsten Erhöhung (Annahme; die Quelle sagt „eine Version für alles“, verlangt die Erhöhung aber nur für `plugin.json`).
3. Die Erhöhung erfolgt im selben Pull Request wie die Änderung in `spec/`, `plugin/` und `docs/` (KI-Umsetzung 3.1, 3.8).
4. Nach jeder Freigabe von Änderungen (Status `approved`) wird geprüft, ob die Version zu erhöhen ist: `scripts/check_spec.py` vergleicht ohne weitere Angabe mit dem neuesten Release-Tag und meldet `VERSION_NOT_RAISED` (PKG-03). Die Anweisung dazu steht für Sitzungen im Plugin-Repo in `CLAUDE.md` an der Repo-Wurzel; sie gehört nicht zum Plugin.

**Aufbau von `plugin/CHANGELOG.md`**

* Oben der Abschnitt `## Unveröffentlicht`, darunter je Version ein Abschnitt, neueste zuerst: `## <x.y.z> – <JJJJ-MM-TT>`.
* Jeder Versionsabschnitt hat zwei Unterabschnitte:
  * `### Änderungen`: was sich ändert, je Punkt kurz, mit Verweis auf die betroffene Spezifikation (ID).
  * `### Nachholen in bestehenden Projekten`: was ein Projekt tun muss oder sollte, je Punkt: betroffenes Projektergebnis, auszuführender Befehl (z.B. `/apptrellis:configure`), „erforderlich“ oder „empfohlen“. Ohne Nachholbedarf steht dort „Nichts.“.
* Ein Abschnitt ist ohne Beschönigung formuliert: Ist `x` erhöht, benennt er, was bricht.
* Der Aufbau ist für `/apptrellis:sync` maschinell lesbar zu halten (feste Überschriften, ein Punkt je Zeile mit `*`).

**Ablauf einer Veröffentlichung**

1. Änderung erst in `spec/`, dann in `plugin/` und `docs/` (KI-Umsetzung 3.8).
2. Version in `plugin.json` erhöhen; Abschnitt „Unveröffentlicht“ in einen Versionsabschnitt mit Datum überführen und neu leeren.
3. `scripts/check_spec.py` ausführen (PKG-03; prüft gegen den letzten Release-Tag): ohne Befund.
4. Pull Request; ein Mensch bestätigt den Merge (KI-Umsetzung 3.5: „Den Merge bestätigt ein Mensch“).
5. Nach dem Merge Tag `v<x.y.z>` auf dem Stand von `main` (Annahme; die Quelle nennt für das Plugin keinen Tag, für Anwendungen den Release-Tag `vX.Y.Z`). Die Tag-Setzung folgt der Regel für Merge und Release (Mindestregel 5): durch einen Menschen.
6. Projekte erhalten die neue Fassung über die Aktualisierung der Plattform (PKG-01, PKG-02); `/apptrellis:sync` vergleicht `synced.apptrellis` in `apptrellis.yaml` mit der aktuellen Version, liest die Abschnitte seit dem vermerkten Stand und legt dem Projektleiter vor: Änderungen, Nachholbedarf, neue Widersprüche.

**Versionen der Spezifikationsdateien.** Jede Spezifikationsdatei trägt ihre eigene Version und ihr Änderungsprotokoll (`spec/components/README.md`). Sie ist von der Version des Plugins unabhängig. Eine Änderung an einer Spezifikationsdatei erhöht deren Version und erscheint im `plugin/CHANGELOG.md` unter „Änderungen“ der nächsten Version.

## Ergebnisse

* `plugin/CHANGELOG.md` mit dem Aufbau oben.
* Eine Version in `plugin.json`; Tag `v<x.y.z>` nach dem Merge.

## Regeln und Grenzen

* Ohne Versionserhöhung keine Auslieferung an Projekte (KI-Umsetzung 8); ohne Eintrag „Nachholen“ kann `sync` nichts auswerten.
* Keine Projektinhalte, Personendaten oder Namen von Organisationen im `plugin/CHANGELOG.md` (`learn-promote` verallgemeinert Erkenntnisse ohne Projektinhalte, KI-Umsetzung 3.3).
* Verbindlichkeit: Prozess; PKG-03 prüft Format und Versionserhöhung.

## Abnahme

| Nr. | Prüfung | Erwartung |
|---|---|---|
| 1 | Oberster Versionsabschnitt entspricht der Version in `plugin.json` | ja |
| 2 | Jeder Versionsabschnitt hat „Änderungen“ und „Nachholen in bestehenden Projekten“ | ja (PKG-03) |
| 3 | Änderung unter `plugin/` seit dem letzten Tag ohne Erhöhung | Abgleich meldet `VERSION_NOT_RAISED` |
| 4 | Pull Request mit Änderung in `spec/`, `plugin/`, `docs/` und `plugin/CHANGELOG.md` | Teile im selben Pull Request |
| 5 | Erhöhung von `x`, wenn Format von `apptrellis.yaml` geändert wird | Prüfung im Pull Request (Prozess); Abschnitt „Nachholen“ nicht leer |
| 6 | `/apptrellis:sync` mit Projekt, dessen `synced.apptrellis` älter ist | listet die Abschnitte seit diesem Stand mit den „Nachholen“-Punkten |
| 7 | Abschnitt „Nachholen“ ohne Punkte | trägt „Nichts.“ |
| 8 | Datum im Versionsabschnitt ist ein gültiges Datum `JJJJ-MM-TT` | ja |
| 9 | Tag `v<x.y.z>` gleich Version in `plugin.json` | ja |
| 10 | `plugin/CHANGELOG.md` enthält keine Projektnamen, Organisationsnamen oder Personendaten | Sichtprüfung im Pull Request |

## Annahmen und offene Punkte

* **Annahme:** Versionsschema, Aufbau und Tag wie oben. Die KI-Umsetzung legt nur fest, dass die Version bei jeder Änderung erhöht wird und `plugin/CHANGELOG.md` je Version „was sich ändert, was bestehende Projekte nachholen müssen“ nennt.
* **Annahme:** Reine `spec/`- oder `docs/`-Änderungen erhöhen die Version nicht (siehe oben). Die Aussage „eine Version … gelten für alles“ ließe auch die Erhöhung bei jedem Pull Request zu; Entscheidung des Projektleiters.
* **Annahme:** Startversion `0.1.0`, `1.0.0` nach dem ersten vollständigen Durchlauf eines Projekts (DEC-002).
* **Offen:** Format der `### Nachholen`-Punkte für die maschinelle Auswertung durch `sync` (Spezifikation von `sync`, CMD).
* **Erledigt (A-10):** Der Marketplace-Name `apptrellis` ist festgelegt (DEC-006); ein späterer Wechsel erhöht `x`.
* **Offen:** Ob ein Hinweis auf mehrere Plugin-Versionen nebeneinander nötig ist (offener Punkt 4: zwei Plugins).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-04 (`CHANGELOG.md` liegt in `plugin/`), A-10 (Marketplace-Name) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | DEC-002: `1.0.0` nach dem ersten vollständigen Durchlauf statt nach bestandenen Evals |
| 1.2.0 | 2026-12-15 | Prüfung der Versionserhöhung nach jeder Freigabe (Regel 4, `CLAUDE.md` im Plugin-Repo); `check_spec.py` prüft ohne `--base` gegen den letzten Release-Tag; freigegeben durch den Projektleiter |
