---
status: approved
version: 1.2.1
date: 2026-12-16
---

# CMD-01 setup

Ziel in `plugin/`: `skills/setup/SKILL.md`, `skills/setup/rulebook.md` (Schritt „Regelwerk zuschalten“; wird nur gelesen, wenn ein Regelwerk zugeschaltet wird). Aufruf: `/apptrellis:setup`.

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

Phase 0: Der Befehl ordnet das Projekt im Dialog ein (Zweck, Zielgruppe, Kostenrahmen, Projektklasse, Schutzbedarf, Regelwerk, Vorgänger), schreibt die Projektkonfiguration fest, richtet die Dokumentationsstruktur ein, schaltet ein Regelwerk zu und prüft Zugänge und lokale Programme. Ergebnis ist ein eingerichtetes Repo, auf dem `idea` aufsetzen kann.

## Quellen

* Konzept: Phase 0; Grundsätze (Mindestregeln, Regelwerk einer Organisation, Projektklassen, Schutzbedarf, Projektkonfiguration); Querschnittsthemen (Entscheidungsprotokoll, Gesprächsführung).
* KI-Umsetzung: 3.3 (Befehl `setup`, letzter Absatz), 3.4 (`rules-expert`), 3.6, 3.7, 4, 7.2 (letzter Absatz), 8.

## Auslöser und Voraussetzungen

* Auslöser: Der Projektleiter ruft `/apptrellis:setup` einmalig nach dem Anlegen des Repos aus der Vorlage auf (KI-Umsetzung 7.1, Schritt 2).
* Voraussetzungen: Das Repo enthält die Repo-Vorlage (KI-Umsetzung 4); das Plugin ist installiert; Git ist verfügbar.
* Fehlt die Repo-Vorlage (kein `docs/00-project/`, kein `CLAUDE.md`), meldet der Befehl das und legt die fehlenden Teile nach Rückfrage an, statt davon auszugehen.
* Ist `apptrellis.yaml` bereits mit Werten gefüllt (Setup lief schon), überschreibt der Befehl nichts, meldet den Stand und verweist auf `/apptrellis:configure` (Änderung der Projektkonfiguration) und `/apptrellis:status`.

## Eingaben

* Pflichtlektüre: die Leseliste aus `tools/brief.py start setup` (TOL-09; Lesetabelle `rules/reading.yaml`): `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`; Repo-Vorlage. Die Klassen, Schutzbedarfsstufen (Merkmal der Daten, Untergrenzen) und den Inhalt der Varianten nennt `tools/brief.py elements`; `rules/process-elements.yaml` liest der Koordinator nicht selbst.
* Vor dem ersten Auftrag an den `rules-expert`: `rules/delegation.md`.
* Nachschlagen: `rules/security-baseline.md`.
* Angaben des Projektleiters im Dialog: die sieben Angaben der Einordnung (siehe Ablauf, Schritt 3), Regelwerk (Quelle), Zugänge, Abweichungen von der Projektkonfiguration.
* Projektkonfiguration: entsteht in diesem Befehl.

## Ablauf

1. **Start.** Der Koordinator sucht einen Interpreter ab Python 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet; findet er keinen, nennt er den Installationsweg für das Betriebssystem, installiert nur nach Rückfrage und beendet `setup`) und führt `tools/brief.py start setup` aus (TOL-09). Die Ausgabe nennt Voraussetzungen (Zeilen `STOP`, `HINWEIS`), den Stand des Projekts in Kurzform (soweit vorhanden: Konfiguration, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste; er liest die Dateien unter „LESEN“ vollständig, die weiteren Listen erst zu ihrem Anlass. Die Prüfung von PyYAML entfällt; `brief.py` meldet fehlende Zusatzpakete als `HINWEIS`. Die einzelnen Register und Regeldateien liest er darüber hinaus nur bei Bedarf. Fehlende Voraussetzungen meldet er, statt Annahmen zu treffen. Bei einem Erstlauf ist der Stand leer; das ist kein Fehler.
2. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 0, Ziel (Einordnung und Setup), vorhandener Stand. Danach Rückfrage mit Optionen nach dem Sitzungsziel, z.B. „Einordnung abschließen“, „Setup vollständig durchführen“, „nur Projektkonfiguration festlegen“.
3. **Einordnung im Dialog.** Klassen, Schutzbedarfsstufen und Inhalt der Varianten nennt `tools/brief.py elements`. Der Koordinator erfragt die Angaben einzeln und mit Antwortoptionen (Konzept, Phase 0, Tabelle) und hält sie in `project-profile.md` fest:
   * *Zweck* in zwei Sätzen.
   * *Zielgruppe:* privat oder Unternehmen; wer nutzt die Anwendung, wie viele, wie häufig.
   * *Kostenrahmen:* Kann der Projektleiter ihn nicht beziffern, wird im Dialog eine Einschätzung gefunden, z.B. anhand der Einsparungen (Nutzerzahl, Häufigkeit, eingesparte Zeit) und im Vergleich zu Lizenzkosten; unterschieden wird zwischen kostenfreiem Hobbyprojekt, beruflichem Werkzeug für eine Person und Anwendung für viele Prozesse.
   * *Projektklasse* H, T oder E: Vorschlag des Koordinators, Entscheidung des Projektleiters.
   * *Schutzbedarf* niedrig, normal oder hoch: Standard „niedrig“ bei H, „normal“ bei T und E; der Koordinator fragt nach den Daten und schlägt die Stufe vor, die ihrem Merkmal entspricht; der Projektleiter entscheidet. Wählt er eine Stufe unterhalb des Merkmals (z.B. „niedrig“ trotz personenbezogener Daten), entsteht eine Ausnahme `EXC` in `gaps-and-exceptions.md` mit Überprüfungsanlass (z.B. weitere Nutzer, neue Datenarten, Go-live).
   * *Regelwerk* (nur T und E): keines oder welches; wird keines angegeben, gelten nur die Regeln von AppTrellis.
   * *Vorgänger* (in jeder Klasse): Altsystem oder bisherige Lösung (auch Excel oder Papier); sind Bestandsdaten zu übernehmen? Gibt es einen Vorgänger, weist der Koordinator darauf hin, dass er in Phase 1 als Quelle dient (Vorführung, Ist-Analyse) und Bestandsdaten und Screenshots über `raw/` und `/apptrellis:anonymize` ins Repo gelangen.
   * *„Gibt es das schon?“* (nur T und E): Löst ein vorhandenes Werkzeug die Aufgabe bereits, oder lässt sie sich in ein vorhandenes einbauen? Fällt die Antwort „ja“ aus, legt der Koordinator dem Projektleiter vor, ob das Projekt fortgesetzt wird.
   * Klasse und Schutzbedarf werden als Entscheidung `DEC` protokolliert (Entscheidung mit Alternativen).
4. **Projektkonfiguration festschreiben.**
   1. `apptrellis.yaml` aus Klasse und Schutzbedarf über `tools/project_config.py init` anlegen (B-01): Variante je Prozesselement ist die der Klasse; wo der Schutzbedarf eine Untergrenze setzt, gilt mindestens diese Variante.
   2. Als Tabelle anzeigen (Prozesselement, Variante, Inhalt; Ausgabe von `tools/brief.py elements`); Abweichungen vom Standard der Klasse sind gekennzeichnet.
   3. Rückfrage mit Optionen, ob einzelne Prozesselemente abweichend festgelegt werden sollen (z.B. bei H den technischen Entwurf in Variante E oder einen Prototyp; die Mockups im Entwurf als `reduced`).
   4. Jede Abweichung vom Standard der Klasse erhält einen Vermerk mit `DEC`-ID; `design-mockups: reduced` ist immer eine Abweichung mit `DEC`. Eine Variante unterhalb der Untergrenze des Schutzbedarfs erhält eine `EXC`-ID und einen Eintrag in `gaps-and-exceptions.md`.
   5. Fassungen unter `synced` eintragen: Version von AppTrellis; Regelwerk „none“ oder dessen Fassung.
   6. Schreibzugriff auf `apptrellis.yaml`: Die Datei wird nur über `tools/project_config.py` geschrieben (`init` durch diesen Befehl, `set` durch `configure`, `mark-synced` durch `sync`); der Hook auf Schreibzugriff lässt diese Aufrufe zu (B-01).
5. **Dokumentationsstruktur einrichten.** Alle Ordner und Dateien der Repo-Vorlage (KI-Umsetzung 4) vorhanden und mit Kopf (Version, Datum) versehen; `.gitignore` schließt `raw/` aus; `.claude/settings.json` enthält den Plugin-Eintrag (Marketplace `apptrellis`, A-10); `project-profile.md` erhält den Abschnitt „Umgebungen“ (Test-System, Zielumgebung des Prototyps, Hosts; A-07), den `prototype` und `build` ergänzen; `docs/00-project/changes.md` und `docs/04-release/` sind angelegt; fehlende Teile werden angelegt. `rulebook-profile.md` entsteht nur mit Regelwerk. Bringt ein Regelwerk eigene Fassungen von `CLAUDE.md` und `.claude/settings.json` mit, gehen diese vor; AppTrellis ergänzt sie nur.
6. **Regelwerk zuschalten** (nur T und E, nur wenn eines angegeben wurde).
   1. Quelle erfragen (Repo, Ordner oder Dokumente).
   2. `rules-expert` beauftragen: Regelwerk-Profil `docs/00-project/rulebook-profile.md` mit den sechs Punkten (Quelle und Fassung; Fundort der verbindlichen Regeln und der Angebote; mitgebrachte Vorlagen; ergänzte oder ersetzte Skills und Prüf-Agenten; Vorgaben zu Design, Technologie und Kennzeichnungen; ob das Modell echte Personendaten sehen darf).
   3. Das Profil wird dem Projektleiter zur Freigabe vorgelegt.
   4. Erstabgleich durch den `rules-expert`: Regel für Regel gegenüber den Regeln von AppTrellis; Ergebnis in `docs/00-project/rule-decisions.md` (`RD`-IDs). Strengeres Regelwerk: Vermerk, strengere Regel gilt, ohne Rückfrage. Lockereres Regelwerk: Vermerk, Regel von AppTrellis gilt, ohne Rückfrage. Echter Widerspruch: beide Regeln im Wortlaut, Rückfrage mit Optionen; der Projektleiter entscheidet; Entscheidung mit Begründung, Geltungsbereich und Datum als `DEC` protokolliert; die betroffene Arbeit ruht bis dahin, alles Übrige läuft weiter.
   5. Fassung des Regelwerks in `apptrellis.yaml` (`synced.rulebook`) vermerken.
   6. Bringt das Regelwerk ein eigenes Plugin mit, weist der Koordinator darauf hin, es neben `apptrellis` zu installieren.
   7. Verbietet das Profil, dass das Modell echte Personendaten sieht, weist der Befehl darauf hin, Bilder nur über `raw/` einzugeben und kein Altsystem vorzuführen (KI-Umsetzung 7.2).
   8. Gibt das Regelwerk ein Design vor, wird das im Profil vermerkt; sonst wird in Phase 1 der `design-advisor` tätig.
7. **Zugänge und Werkzeuge prüfen.**
   * Festgestellt wird, welche Zugänge und Werkzeuge vorhanden sind (z.B. Power Platform, HubSpot, Produktionsserver, zusätzliche Dokumentation hinter Zugangsdaten, lokale Programme).
   * Je Zugang wird in `project-profile.md` (Abschnitt Zugänge) festgehalten, wem er gehört (privat oder Organisation) und ob er für dieses Projekt genutzt werden darf. Ein Zugang einer Organisation steht einem privaten Projekt nur zur Verfügung, wenn der Projektleiter die Zulässigkeit ausdrücklich bestätigt; dasselbe gilt umgekehrt. Ohne Bestätigung gilt der Zugang als nicht nutzbar.
   * Zugangsdaten werden nicht abgefragt, nicht notiert und nicht in Repo oder Chat übernommen (Mindestregel 6).
   * Lokale Programme: Die Prüfung führt `tools/brief.py doctor` aus (TOL-09); die Ausgabe nennt je Programm und Paket den Zustand, den Zweck und den Installationsweg für das Betriebssystem. Geprüft werden: Git (unter Windows Git for Windows mit Git Bash, weil die Hooks in Bash starten, DEC-007); Python ab 3.10 (Interpreter wie der Startaufruf der Hooks: `python3`, `python`, `py -3`, nur ein tatsächlich startender ab 3.10; fehlt er, Installationsweg für das Betriebssystem nennen und nur nach Rückfrage installieren; ohne Python endet `setup` hier, weil die Hooks sonst blockieren, KI-Umsetzung 3.1); PyYAML für Werkzeuge außerhalb der Hooks (z.B. `check_config.py`; B-15); je nach Technologie Docker u.a., GitHub CLI (für Pull Requests aus Befehlen); Zusatzpakete für die Anonymisierung von Bildern und Excel-Dateien; für Bilder zusätzlich das Programm Tesseract mit den Sprachdaten `deu` und `eng` (Prüfung mit `tesseract --list-langs`; Installationsweg je Betriebssystem, nur nach Rückfrage). Fehlendes wird gemeldet; installiert wird nur nach Rückfrage (Mindestregel 8: neue Abhängigkeiten prüft ein Mensch).
8. **Abschluss.** Kurze Zusammenfassung (Einordnung, Projektkonfiguration, Regelwerk, Zugänge, Hinweise). Ist das Sitzungsziel weitgehend erreicht, kurze Gratulation und Nennung der Stelle, an der sich die Arbeit unterbrechen lässt. Der Stand steht in den Dateien. Rückfrage, ob die Einordnung so bestätigt wird. Folge-Befehle mit Zweck: `/apptrellis:idea` (Phase 1: fachliche Idee), `/apptrellis:anonymize` (falls Daten oder Screenshots eines Vorgängers vorliegen), `/apptrellis:configure` (Projektkonfiguration ändern), `/apptrellis:status` (Stand abrufen).

## Ergebnisse

| Datei | Status |
|---|---|
| `apptrellis.yaml` | angelegt (Klasse, Schutzbedarf, Varianten, `synced`) |
| `docs/00-project/project-profile.md` | Einordnung, Zugänge, Umgebungen |
| `docs/00-project/decisions.md` | `DEC` zu Klasse, Schutzbedarf, Abweichungen, Widersprüchen |
| `docs/00-project/gaps-and-exceptions.md` | `EXC` zu Unterschreitungen |
| `docs/00-project/rulebook-profile.md`, `rule-decisions.md` | nur mit Regelwerk; das Profil bestätigt der Projektleiter im Gespräch |
| `docs/00-project/open-questions.md` | Fragen, die im Dialog zurückgestellt wurden (`deferred`) |
| übrige Dateien der Repo-Vorlage | angelegt, mit Kopf |

Rückbericht an den Projektleiter im Gespräch: Zusammenfassung wie in Schritt 8. Der Befehl setzt keinen Freigabestand.

## Regeln und Grenzen

* Es gelten `rules/core-rules.md` und `rules/security-baseline.md`, `rules/conversation.md` und, soweit zugeschaltet, das Regelwerk.
* Klasse, Schutzbedarf und jede Abweichung entscheidet der Projektleiter; der Koordinator schlägt vor.
* Der Befehl schreibt weder in `src/` noch in `prototype/` und führt keine Befehle mit Zugangsdaten aus.
* Die Zuordnung von Zugängen zu privat oder Organisation wird nie angenommen.
* Verletzt eine Aufgabe eine Mindestregel, hält der Koordinator an und nennt Regel und Grund.

## Modellklasse und Werkzeuge

* Koordinator (Hauptsitzung); Fachexperte: `rules-expert` (Modellklasse mittel), nur bei zugeschaltetem Regelwerk. Auftrag nach `rules/delegation.md` mit Pflichtlektüre (Regelwerk-Quelle, `core-rules.md`, `agent-contract.md`, `security-baseline.md`, Projektkonfiguration) und Hinweis „Rückbericht nennt die gelesenen Dateien“.
* Werkzeuge (Plattformbegriffe): Datei lesen und schreiben, Rückfrage mit Optionen, Befehl ausführen (`tools/brief.py`, Versionsabfrage lokaler Programme), Fachexperte beauftragen.

## Abnahme

1. Nach einem Lauf in einem Repo aus der Vorlage existiert `apptrellis.yaml` mit Klasse, Schutzbedarf und einer Variante für jedes Prozesselement aus `rules/process-elements.yaml` (Ausgabe von `tools/brief.py elements`); die Varianten entsprechen dem Standard der Klasse, angehoben auf die Untergrenzen des Schutzbedarfs.
2. Jede Abweichung vom Standard der Klasse trägt eine `DEC`-ID; jede Variante unterhalb der Untergrenze und jede Schutzbedarfsstufe unterhalb des Merkmals eine `EXC`-ID mit Überprüfungsanlass in `gaps-and-exceptions.md`.
3. `project-profile.md` enthält alle sieben Angaben der Einordnung; bei Klasse H fehlt die Regelwerkfrage nicht als Lücke, sondern ist als „nur Regeln von AppTrellis“ vermerkt; die Frage nach dem Vorgänger wurde in jeder Klasse gestellt, „Gibt es das schon?“ nur bei T und E.
4. Die Projektkonfiguration wurde als Tabelle angezeigt, bevor der Befehl abschloss.
5. Je Zugang sind Eigentümer und Zulässigkeit festgehalten; ein Zugang der anderen Sphäre ist ohne ausdrückliche Bestätigung als nicht nutzbar vermerkt.
6. Mit Regelwerk: `rulebook-profile.md` enthält die sechs Punkte; `rule-decisions.md` enthält je Abweichung einen Eintrag; bei einem echten Widerspruch liegen beide Regeln im Wortlaut vor und es gibt eine Entscheidung des Projektleiters, andernfalls ist die betroffene Arbeit als ruhend vermerkt.
7. Ohne Regelwerk entsteht weder Profil noch `rule-decisions.md`-Eintrag.
8. Keine Zugangsdaten stehen in Repo oder Chat.
9. Der Befehl setzt keinen Freigabestand: Kein Phasenschritt ist danach vorgelegt oder freigegeben.
10. Eröffnung (Phase, Ziel, Stand), Frage nach dem Sitzungsziel und Liste der Folge-Befehle sind vorhanden.
11. Ein zweiter Aufruf in einem bereits eingerichteten Projekt überschreibt `apptrellis.yaml` nicht.

## Annahmen und offene Punkte

* Erledigt (B-01): Schreibzugriffe auf `apptrellis.yaml` laufen nur über `tools/project_config.py` (`init` durch `setup`).
* Annahme: Nach der Rückfrage zur Bestätigung der Einordnung bleibt `project-profile.md` ohne Freigabestand (es gehört zu keinem Phasenschritt); ob es eine förmliche Freigabe über `approve` braucht, legen die Quellen nicht fest.
* Annahme: Der Befehl committet nicht selbst; er empfiehlt dem Projektleiter, den Stand zu committen.
* Annahme: Technologiespezifische Zugangsprüfungen (Punkt 3 der Technologie-Skills) erfolgen in `design`, weil die Technologie erst in Phase 2 entschieden wird; `setup` prüft Zugänge allgemein.
* Erledigt (A-01): Autonomiestufen entfallen.
* Erledigt (A-10): Marketplace-Name `apptrellis` für `.claude/settings.json` (KI-Umsetzung 9, Nr. 9).
* Offen: Ob „Gibt es das schon?“ mit „ja“ eine Dokumentationspflicht (z.B. `DEC`) auslöst, ist nicht festgelegt; hier angenommen: `DEC`, wenn das Projekt trotzdem fortgesetzt wird.
* Beim Bau festgelegt (3f): Python wird schon im Start gesucht, weil `brief.py` und `project_config.py init` es brauchen; fehlt es, endet `setup` mit dem Installationsweg.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-01 (Autonomiestufe erledigt), A-07 (Umgebungen, `changes.md`, `docs/04-release/`), A-10 (Marketplace-Name), B-01 (`project_config.py init`), B-15 (Python ab 3.10, PyYAML) |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 0.1.3 | 2026-12-14 | Python-Voraussetzung abgesichert: Interpreter-Suche, Installationsweg, Abbruch ohne Python |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Git Bash unter Windows prüfen (DEC-007) |
| 1.0.2 | 2026-12-14 | Festlegungen beim Bau (3f) |
| 1.0.3 | 2026-12-14 | 3g: Tesseract |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Prozesselemente über `brief.py elements`, Aufträge an den `rules-expert` nach `rules/delegation.md` und `rules/agent-contract.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Schritt „Regelwerk zuschalten“ in `skills/setup/rulebook.md` ausgelagert; lokale Programme über `brief.py doctor`; allgemeine Regeln nicht wiederholt |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
