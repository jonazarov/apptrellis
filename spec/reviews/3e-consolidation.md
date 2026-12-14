---
status: submitted
version: 0.1.2
date: 2026-12-11
---

# Konsolidierung der Bestandteil-Spezifikationen (3e)

**Überblick:** 73 Spezifikationen liegen als Entwurf vor (Verzeichnis: `components/README.md`, Zuordnung: `traceability.md`). Die Fachexperten haben beim Schreiben Unschärfen zwischen Konzept und KI-Umsetzung gemeldet. Sie sind hier zusammengeführt: Gruppe A ändert das Verhalten für den Nutzer und wird vom Projektleiter entschieden; Gruppe B behebt der Koordinator ohne Rückfrage in Konzept, KI-Umsetzung und Spezifikationen. Annahmen, die in den Spezifikationen gekennzeichnet sind und hier nicht stehen, gelten bis zum Bau als getroffen.

## Inhalt

1. [Gruppe A: zu entscheiden](#gruppe-a-zu-entscheiden)
2. [Gruppe B: Behebung durch den Koordinator](#gruppe-b-behebung-durch-den-koordinator)

## Gruppe A: zu entscheiden

| Nr. | Befund (Fundstelle) | Optionen | Empfehlung | Entscheidung |
|---|---|---|---|---|
| A-01 | **Autonomiestufe** ist im Konzept definiert (Begriffe, Phase 5: Merge/Release in Stufe 3 nie), steht aber nicht in `apptrellis.yaml`; Hooks können sie nicht kennen und auch nicht erkennen, ob `accept` läuft (HOK-07). | a) Feld `autonomy` in `apptrellis.yaml` (setup/configure); Tags und Merge auf `main` lösen immer eine Rückfrage der Plattform aus, in Stufe 3 Sperre. b) Autonomiestufe streichen; Merge/Release immer nur mit Rückfrage. | a || b) Autonomiestufe gestrichen; Merge und Release immer nur mit Rückfrage |
| A-02 | **Schnellspur in Klasse H:** Konzept Phase 6 „In H ist die Schnellspur der Regelfall, nur Upgrades führen zu Phase 1“ gegen Einstufungstabelle (neue Anforderung → Regelweg). | a) In H gehen Bug, kleine Änderung und neue Anforderung in die Schnellspur; Umbau und Upgrade nicht. b) Tabelle gilt auch für H. | a || b) Tabelle gilt auch für H: Bug und kleine Änderung Schnellspur, neue Anforderung Regelweg |
| A-03 | **Vollständigkeit bei Revisionen** „in jeder Variante“ gegen „in der Schnellspur entfällt die Prüfung“ (Konzept Unabhängige Prüfung / Phase 6). | a) In der Schnellspur prüft der Koordinator nur, ob die geänderte Anforderung gegen bestehende Anforderungen verstößt; keine unabhängige Prüfung. b) Auch in der Schnellspur Vollständigkeitsprüfung durch den `requirements-reviewer`. | a || a) (Empfehlung; Schnellspur betrifft nach A-02 nur Bug und kleine Änderung) |
| A-04 | **Härtungsprüfung** steht in der Klassentabelle teils bei Tests (E), teils bei Abnahme (T) und beim Schutzbedarf. | Härtungsprüfung gehört zu `accept` (Phase 5): Pflicht bei T und E sowie ab Schutzbedarf `normal`; bei H auf Wunsch. | so || übernommen |
| A-05 | **Rücksprung in Phase 3:** Konzept Phase 4 erlaubt Rückkehr zu Phase 3, Reifeentscheidung (`decide`) nennt nur Phase 1, 2, 4. | a) `decide` bietet Phase 3 an, wenn die Projektkonfiguration einen Prototyp vorsieht. b) Kein Rücksprung in Phase 3. | a || a) übernommen |
| A-06 | **Zurückgestellte Fragen:** Konzept „kein Ergebnis geht zur Freigabe, solange eine Frage zurückgestellt ist“; KI-Umsetzung: `approve` meldet sie nur. | a) `approve` hält an und greift die Fragen auf; Freigabe trotz offener Frage nur, wenn der Projektleiter sie ausdrücklich in eine spätere Phase verschiebt (`DEC`). b) Nur melden. | a || a) übernommen |
| A-07 | **Orte für Phase-5-Ergebnisse fehlen** in der Repo-Vorlage: Abnahme-Ergebnis, Release-Log, Anwenderhilfe, Go-live-Liste mit Rollback-Plan (E); Test-System und Zielumgebung des Prototyps. | Neuer Ordner `docs/04-release/` (acceptance, go-live, release-log, user-help); Test-System und Zielumgebung als Abschnitt „Umgebungen“ in `project-profile.md`; Rollback-Plan Teil der Go-live-Liste bei E. | so || übernommen |
| A-08 | **Server-Sperre und Test-System:** HOK-07 sperrt `ssh`, `scp` usw. pauschal, auch zum Test-System. | a) Sperre gilt nicht für Hosts, die in `project-profile.md` als Test-System eingetragen sind. b) Pauschal sperren; Test-System nur per Plattform-Werkzeug (z.B. Docker lokal). | a || a) übernommen |
| A-09 | **Kein Befehl für Phase 7 und Betrieb** (Stilllegung, Monitoring, Abhängigkeits-Updates, Benutzerdokumentation). | a) In v0.1 über `change` mit eigener Art „Betrieb“ bzw. „Stilllegung“. b) Eigene Befehle `operate` und `retire`. | a | a) über `change` mit Arten „Betrieb“ und „Stilllegung“ |
| A-10 | **Marketplace-Name** (KI-Umsetzung 9 Nr. 9). | `apptrellis`; `apptrellis-marketplace`; `jonazarov-apptrellis` | `apptrellis` | `apptrellis` |
| A-11 | **Initiale Technologie-Skills:** KI-Umsetzung 3.5 nennt Docker, 3.5.1 nicht; Liste hat 12 Einträge und einen leeren Punkt. | Docker aufnehmen (wird in Phase 3/4 für lokale Zielumgebung gebraucht); leeren Punkt streichen. | so || übernommen |

## Gruppe B: Behebung durch den Koordinator

| Nr. | Befund | Behebung |
|---|---|---|
| B-01 | Wer schreibt `apptrellis.yaml`: setup erzeugt, sync vermerkt `synced`, configure ändert (KI-Umsetzung 3.3/3.6/3.7). | Nur über `tools/project_config.py` (init, set, mark-synced); KI-Umsetzung 3.6 entsprechend formulieren. |
| B-02 | Teilfreigaben (Baustein-, Oberflächen-Mockups) gegen „nur `approve` setzt `approved`“. | `approve` nimmt auch einzelne Dateien oder Gruppen an; Konzept und Befehle verweisen darauf. |
| B-03 | Kein Ort für Changes (`CHG`). | `docs/00-project/changes.md` in Repo-Vorlage und TPL-03. |
| B-04 | `CHANGELOG.md` liegt im Repo-Wurzelordner, installiert wird nur `plugin/`; `sync` braucht ihn. | `CHANGELOG.md` liegt in `plugin/`; die Wurzel-README verweist darauf. |
| B-05 | Technologie-Skills haben keinen Ort in `spec/components/`. | Ordner `spec/components/skills/`, ID `SKL-nn`, Skill-Ordner `skills/tech-<name>/`. |
| B-06 | Prototyp: Konzept „unabhängige Prüfung entfällt“ gegen `approve` in allen Phasen. | `approve` in Phase 3 ohne Prüfbericht. |
| B-07 | Gesprächsführung: Konzept „Fachexperte, der direkt mit mir spricht“, KI-Umsetzung „nur der Koordinator spricht“. | Nur der Koordinator spricht mit dem Projektleiter; Konzept angepasst. |
| B-08 | „Ein Projekt kann Anweisungen in `CLAUDE.md` überschreiben“ nur in KI-Umsetzung. | Satz ins Konzept (Gesprächsführung) übernehmen. |
| B-09 | Vollständigkeit bei Revisionen „durch Prüf-Experten“ (Konzept) gegen `requirements-reviewer` (KI-Umsetzung). | `requirements-reviewer` mit leerem Kontext ist der Prüf-Experte; Wortlaut angleichen. |
| B-10 | Schreibrechte: `rules-expert` → `rule-decisions.md`; `access-designer` → Testfälle in `access-model.md`; `technology-expert` → Technologie-Skill-Entwurf; `anonymizer` → Pseudonymtabelle in `raw/` nur über das Skript. | Tabelle KI-Umsetzung 3.4 ergänzen. |
| B-11 | `review.md` gilt laut 3.4 nicht für `lifecycle-modeler`, obwohl er Lücken kennzeichnet. | Aufnehmen. |
| B-12 | `change` nennt nur `change-classifier`; Regelweg braucht `spec-author`, `developer`, `tester`. | KI-Umsetzung 3.3 ergänzen. |
| B-13 | Berechtigungsmatrix „je fachlicher Rolle“ gegen Begriff „Rechtemodell: technische Rolle“. | „technische Rolle“. |
| B-14 | Rechtemodell bei H „immer“ gegen „bei mehr als einer fachlichen Rolle“. | Rechtemodell nur bei mehr als einer Rolle; `access-model.md` in der Vorlage bedingt. |
| B-15 | Python-Version und Zusatzpakete: Hooks nur Standardbibliothek; `check_config.py` braucht YAML. | Python ab 3.10; PyYAML für Werkzeuge außerhalb der Hooks, von `setup` geprüft. |
| B-16 | Wer setzt `submitted`. | `approve` beim Zeigen der Freigabevorlage (wie CMD-11). |
| B-17 | Tippfehler und Bezeichnungen (KI-Umsetzung 3.5.1 „Auststattung“, „Power App“; Statusnamen deutsch/englisch). | Korrigieren; Statuswerte englisch im Kopf, deutsch im Text. |

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt aus den Rückberichten der Fachexperten |
| 0.1.1 | 2026-12-11 | Entscheidungen A-01 bis A-08 und A-11 eingetragen |
| 0.1.2 | 2026-12-14 | Entscheidungen A-03, A-09, A-10 eingetragen; alle entschieden |
