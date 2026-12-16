---
status: approved
version: 1.3.1
date: 2026-12-16
---

# CMD-15 `/apptrellis:tech-add`

Ziel in `plugin/`: `skills/tech-add/SKILL.md`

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

Stufe 1 des Lebenszyklus eines Technologie-Skills: im Projekt einen neuen Skill mit dem Fachwissen zu einer Technologie anlegen, sofort nutzbar und am Projekt zu erproben. Statt ohne Fachwissen zu arbeiten, schlägt der Koordinator diesen Befehl vor, wenn ein Skill fehlt.

## Quellen

* Konzept: Phase 1/2 „Architektur und Technologie“ (Fachwissen je Technologie, Zugangsprüfung); Phase 0 (Zugänge); „Lernen aus der Zusammenarbeit“ (Zurückführen wie Technologie-Skills); Grundsatz Eigenständigkeit.
* KI-Umsetzung: 3.3 (`tech-add`, letzter Absatz), 3.4 (`technology-expert`, `independent-reviewer`), 3.5 (Inhalt eines Technologie-Skills, Nutzung, Lebenszyklus Stufe 1, 3.5.1), 3.7 (Angaben einer Organisation im Regelwerk-Profil), 3.8.

## Auslöser und Voraussetzungen

* Auslöser: Befehl des Projektleiters, oder Vorschlag des Koordinators, wenn für eine infrage kommende Technologie kein Skill vorhanden ist.
* Voraussetzung: Es liegt noch kein Skill zu dieser Technologie im Plugin (`skills/`) oder im Projekt vor; sonst melden und Erweiterung statt Neuanlage anbieten (Annahme A1).
* Das Projekt benötigt keine freigegebenen Dokumente; Anlegen ist in jeder Phase möglich.

## Eingaben

* Start (KI-Umsetzung 3.3, letzter Absatz): `tools/brief.py start tech-add` (TOL-09) prüft Voraussetzungen (Zeilen `STOP`, `HINWEIS`) und gibt den Stand in Kurzform aus (Konfiguration, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen, Regelentscheidungen); fehlende Voraussetzungen werden gemeldet, statt Annahmen zu treffen.
* Pflichtlektüre: die Leseliste aus der Ausgabe (Lesetabelle `rules/reading.yaml`: `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`), `project-profile.md` (Zugänge, Eigentümer, Zulässigkeit), `rulebook-profile.md` (soweit vorhanden; Vorgaben zu Technologie), Vorlage „Technologie-Skill“ aus `templates/`. Vor dem ersten Auftrag an den `technology-expert`: `rules/delegation.md`; vor dem Prüfauftrag und beim Umgang mit dem Prüfbericht: `rules/findings.md`. Nachschlagen: vorhandene Technologie-Skills als Beispiel (Liste mit Status über `tools/brief.py tech --list`, einzelne Punkte über `tools/brief.py tech <name> <Nr> …`), `rules/security-baseline.md`.
* Angaben des Projektleiters: Technologie, Einsatzzweck im Projekt, vorhandene Zugänge zu Dokumentation, Lizenz- und Kostenrahmen, Wünsche an Tiefe.
* Projektkonfiguration: keine Verzweigung; sie wird gelesen und im Auftrag mitgegeben.

## Ablauf

1. **Startschritte.** Start über `tools/brief.py` ausführen (Annahme A2: keine Eröffnung und kein Sitzungsziel).
2. **Technologie klären.** Name und Einsatzgebiet erfragen (Rückfrage mit Optionen, auch Vorschläge aus der Liste der Erstausstattung in 3.5.1). Ob schon ein Skill existiert, prüft `tools/brief.py tech --list` (Plugin und Projekt).
3. **Punkte abfragen.** Die sieben Inhalte eines Technologie-Skills sind Gliederung der Abfrage, nur was der Projektleiter beitragen kann: Einsatzgebiet, grundsätzliche Stärken und Grenzen, Art des Lizenzmodells und Kostentreiber; Quellen der offiziellen Dokumentation und Entwicklerdokumentation (auch Dokumentation hinter Zugangsdaten); Zugangsprüfung (welche Werkzeuge und Zugangsdaten zu Beginn abzufragen sind); Vorgaben für Prototyp, Entwicklung und Test; Bausteine (Umsetzung des Baustein-Katalogs auf der Plattform, Erkennung von Einzelstücken durch den `drift-checker`); Rechtemodell (Zugriffsschicht auf der Plattform, Erkennung von Zugriffen an ihr vorbei); Schemaänderungen und Rollback.
4. **Recherchieren.** Der Koordinator beauftragt den `technology-expert` nach `rules/delegation.md` mit Auftrag, Pflichtlektüre (nur Projektdateien; die Plugin-Pflichtlektüre steht in der Datei des Fachexperten) und den Angaben des Projektleiters: je Inhaltspunkt einen belegten Entwurf liefern (nur Bericht; Fundstellen der Quellen). Schwerpunkt der Recherche sind die Punkte 3 bis 7 (Umsetzung der Methode auf der Plattform); für Punkt 2 werden die maßgeblichen Quellen ausgewählt, einschließlich derer für Preise, Versionen und Sicherheitshinweise. Die Dokumentation wird nicht zusammengefasst, tagesaktuelle Angaben werden nicht übernommen (KI-Umsetzung 3.5). Zugangsdaten werden nie ausgelesen oder notiert; Zugänge einer Organisation nur, wenn der Projektleiter die Zulässigkeit laut Zugangsprüfung bestätigt hat.
5. **Skill anlegen.** Der Koordinator legt den Skill nach Vorlage im Projektordner für Skills an (Claude Code: `.claude/skills/tech-<name>/SKILL.md`; Namensschema `tech-<name>` wie im Plugin, TPL-09). Inhalt: nur Allgemeines zur Technologie, ohne Zusammenfassung der Dokumentation und ohne tagesaktuelle Angaben (Preise, Versionsstände, Sicherheitshinweise). Angaben einer Organisation (Umgebungen, Konventionen, Lizenzen) gehören ins Regelwerk-Profil, projektbezogene Angaben in die Projektdokumentation, nicht in den Skill.
6. **Prüfen lassen.** Der `independent-reviewer` stellt mit leerem Kontext anhand der Prüfliste „Technologie-Skill“ und `rules/review.md` fest (der Koordinator liest vorher `rules/findings.md`), ob der Skill vollständig, belegt und frei von Projekt-, Organisations- und Personendaten ist (Annahme A3). Wesentliche Befunde werden behoben; höchstens eine Nachprüfung der geänderten Stellen. Befunde mit Wirkung für den Nutzer legt der Koordinator dem Projektleiter vor.
7. **Übergabe.** Der Skill ist sofort nutzbar; der Koordinator ordnet ihn künftig den Fachexperten zu, die die Technologie betreffen. Er weist darauf hin, dass der Skill am Projekt erprobt wird und mit `/apptrellis:tech-promote` ins Plugin übernommen werden kann.
8. **Abschluss.** Folge-Befehle je mit Zweck: `/apptrellis:tech-promote`, `/apptrellis:design` bzw. der Befehl der aktuellen Phase, `/apptrellis:status`.

Rückfragen und Freigaben: Technologie und Umfang (Schritt 2), Quellenzugriff (Schritt 3/4), Entscheidung bei Befunden mit Wirkung (Schritt 6), Bestätigung des angelegten Skills (Annahme A4).

## Ergebnisse

* Skill `<technologie>/SKILL.md` im Projektordner für Skills, nach Vorlage.
* Prüfbericht des `independent-reviewer` in `docs/03-review/`, falls Befunde bestehen; sonst Vermerk im Rückbericht.
* Rückbericht an den Koordinator: Technologie, Quellen, Prüfergebnis, offene Punkte.

## Regeln und Grenzen

* Geltende Regeln: `rules/core-rules.md`, `rules/security-baseline.md`, `rules/findings.md` (Koordinator), `rules/review.md` (Prüfer), `rules/conversation.md`.
* Keine Secrets, Zugangsdaten, Personendaten, Projektinhalte oder Organisationsangaben im Skill.
* Änderungen am Plugin selbst gehen nicht von diesem Befehl aus (Projektkopie ist die einzige Ablage); dafür gilt `tech-promote`.
* Der Befehl setzt keinen Status `approved` und ändert nichts an der Projektkonfiguration.
* Beschränkte Schreibrechte: nur der Koordinator schreibt den Skill; der `technology-expert` liefert nur Bericht.

## Modellklasse und Werkzeuge

Beauftragte Fachexperten: `technology-expert` (mittel, nur Bericht; bei Bedarf mehrfach parallel, je Technologiebereich), `independent-reviewer` (hoch, nur Bericht). Werkzeuge: Datei lesen und schreiben, Webrecherche und Dokumentationszugriff, Rückfrage mit Optionen, Fachexperte beauftragen.

## Abnahme

* Der angelegte Skill enthält alle sieben Inhaltspunkte aus KI-Umsetzung 3.5, jeweils mit Verweis auf Quellen, wo zutreffend; Punkt 2 nennt die Quellen für Preise, Versionen und Sicherheitshinweise.
* Er enthält keine tagesaktuellen Angaben und fasst die verlinkte Dokumentation nicht zusammen.
* Er enthält keine Angaben einer Organisation, des Projekts oder von Personen und keine Zugangsdaten.
* Er liegt im Projekt, nicht im Plugin, und ist ohne weiteren Schritt nutzbar.
* Der Skill wurde vor Übergabe von einem Fachexperten mit leerem Kontext geprüft; höchstens eine Nachprüfung.
* Existiert für die Technologie schon ein Skill, wird nichts überschrieben.
* Der Rückbericht nennt gelesene Dateien und die Quellen der Recherche.

## Annahmen und offene Punkte

* A1: Ein vorhandener Skill wird nie überschrieben; stattdessen Rückfrage.
* A2: Kein Phasen-Befehl: keine Eröffnung und kein Sitzungsziel.
* A3: Die Prüfung erfolgt durch den `independent-reviewer`; KI-Umsetzung 3.5 sagt nur „lässt ihn prüfen“.
* A4: Ein eigener Freigabeschritt (`approve`) für Skills ist nicht vorgesehen; ob Skills einen Dokumentstatus tragen (Mindestregel 2), ist offen.
* O1 erledigt (2026-12-14): Präfix `tech-` trennt Technologie-Skills von Befehlen (TPL-09, B-05).
* O2 erledigt (3g): Vorlage TPL-09; Prüfliste `templates/review/checklist-technology-skill.md` (TPL-08, Kürzel TK); Prüfbericht `<JJJJ-MM-TT>-review-tech-<name>.md` (RUL-04).
* O3: Schreibrechte: KI-Umsetzung 3.4 nennt für den `technology-expert` „nur Bericht“, 3.5 „Fachwissen je Technologie als Skill“; hier schreibt der Koordinator den Skill.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | O1 erledigt: Projekt-Skills heißen `tech-<name>` wie im Plugin |
| 1.0.2 | 2026-12-14 | 3g: Prüfliste Technologie-Skill |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Vorhandensein eines Skills über `brief.py tech --list`, Auftrag nach `rules/delegation.md` und `rules/agent-contract.md`, Prüfauftrag nach `rules/findings.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.3.0 | 2026-12-15 | Recherche mit Schwerpunkt Punkte 3 bis 7; Punkt 2 als Quellenverzeichnis; keine Zusammenfassung der Dokumentation, keine tagesaktuellen Angaben (KI-Umsetzung 3.5); freigegeben durch den Projektleiter |
| 1.3.1 | 2026-12-16 | W-17: Ausgabe von `brief.py` nennt den Freigabestand je Phasenschritt; freigegeben durch den Projektleiter |
