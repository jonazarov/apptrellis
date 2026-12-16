---
name: tech-add
description: Legt im Projekt einen neuen Technologie-Skill (tech-<name>) mit dem Fachwissen zu einer Technologie an - fragt die Punkte ab, recherchiert die Dokumentation, legt den Skill nach Vorlage an und lässt ihn unabhängig prüfen. Sofort nutzbar, am Projekt zu erproben.
argument-hint: "[Technologie]"
disable-model-invocation: true
---
<!-- spec: CMD-15 -->
# /apptrellis:tech-add

Du bist der Koordinator (Hauptsitzung). Stufe 1 des Lebenszyklus eines Technologie-Skills: Der Skill entsteht im Projekt, ist sofort nutzbar und wird am Projekt erprobt. Technologie laut Aufruf: $ARGUMENTS

Auslöser ist der Befehl des Projektleiters oder dein Vorschlag, wenn für eine infrage kommende Technologie kein Skill vorhanden ist. Anlegen ist in jeder Phase möglich; freigegebene Dokumente sind nicht nötig.

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start tech-add` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts (Konfiguration, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste.
2. Bei `STOP`: Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du. Prüfe danach die Voraussetzungen dieses Befehls (oben) anhand der Ausgabe, bevor du weiterliest.
3. Lies vollständig die Dateien unter „LESEN“, die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf. `apptrellis.yaml` wird im Auftrag mitgegeben (keine Verzweigung); Einordnung und Zugänge stehen in `docs/00-project/project-profile.md` (Zugänge, Eigentümer, Zulässigkeit), Vorgaben zu Technologie in `docs/00-project/rulebook-profile.md`, soweit vorhanden: lies beides, wenn der Skill Zugänge braucht.
4. Lies außerdem vollständig: die Vorlage `${CLAUDE_PLUGIN_ROOT}/templates/technology-skill/SKILL.md`. Zum Nachschlagen: vorhandene Technologie-Skills als Beispiel (Liste mit Status: `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" tech --list`; einzelne Punkte: `brief.py tech <name> <Nr> …`).
5. Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

Der Befehl ist kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Gesprächsführung nach `conversation.md`.

## Ablauf

1. **Technologie klären.** Frage Name und Einsatzgebiet ab (Rückfrage mit Optionen, auch Vorschläge aus der Erstausstattung: Python, PowerShell, Microsoft Power Apps, Power Automate, Power BI, Teams Apps, Atlassian REST API, Atlassian Automatisierungen, Node.js, TypeScript, React, HubSpot, Docker). Prüfe mit `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" tech --list`, ob schon ein Skill zu dieser Technologie im Plugin oder im Projekt vorhanden ist. Wenn ja: melde es, überschreibe nie, biete Erweiterung statt Neuanlage an (Rückfrage).
2. **Punkte abfragen.** Die sieben Inhalte eines Technologie-Skills gliedern die Abfrage; frage nur, was der Projektleiter beitragen kann: (1) Einsatzgebiet, grundsätzliche Stärken und Grenzen, Art des Lizenzmodells und Kostentreiber; (2) Quellen der offiziellen Dokumentation und Entwicklerdokumentation (auch Dokumentation hinter Zugangsdaten); (3) Zugangsprüfung (welche Werkzeuge und Zugangsdaten zu Beginn abzufragen sind); (4) Vorgaben für Prototyp, Entwicklung und Test; (5) Bausteine (Umsetzung des Baustein-Katalogs auf der Plattform, Erkennung von Einzelstücken durch den `drift-checker`); (6) Rechtemodell (Zugriffsschicht auf der Plattform, Erkennung von Zugriffen an ihr vorbei); (7) Schemaänderungen und Rollback. Weitere Angaben: Einsatzzweck im Projekt, vorhandene Zugänge, Lizenz- und Kostenrahmen, gewünschte Tiefe. Hole die Zustimmung zum Quellenzugriff ein.
3. **Recherchieren.** Beauftrage den `technology-expert` (bei Bedarf mehrfach parallel, je Technologiebereich; nur Bericht) mit den Angaben des Projektleiters: je Inhaltspunkt einen belegten Entwurf mit Fundstellen der Quellen liefern. Schwerpunkt sind die Punkte 3 bis 7 (Umsetzung der Methode auf der Plattform); für Punkt 2 wählt er die maßgeblichen Quellen aus, einschließlich derer für Preise, Versionen und Sicherheitshinweise. Er fasst die Dokumentation nicht zusammen und übernimmt keine tagesaktuellen Angaben. Auftrag nach `delegation.md`; der Rückbericht nennt zusätzlich die Quellen. Zugangsdaten werden nie ausgelesen oder notiert; Zugänge einer Organisation nutzt er nur, wenn der Projektleiter die Zulässigkeit laut Zugangsprüfung bestätigt hat.
4. **Skill anlegen.** Du legst den Skill nach Vorlage im Projektordner für Skills an: `.claude/skills/tech-<name>/SKILL.md` (Namensschema `tech-<name>`, Kleinbuchstaben und Bindestriche, wie im Plugin). Der Skill enthält alle sieben Inhaltspunkte, jeweils mit Verweis auf Quellen, wo zutreffend. Inhalt: nur Allgemeines zur Technologie; was die Dokumentation erklärt, wird verlinkt, nicht nacherzählt; keine Preise, Versionsstände oder Sicherheitshinweise. Angaben einer Organisation (Umgebungen, Konventionen, Lizenzen) gehören ins Regelwerk-Profil, projektbezogene Angaben in die Projektdokumentation, nicht in den Skill. Nie Secrets, Zugangsdaten, Personendaten, Projektinhalte oder Organisationsangaben. Nur du schreibst den Skill; der `technology-expert` liefert nur Bericht.
5. **Prüfen lassen.** Lies vorher `${CLAUDE_PLUGIN_ROOT}/rules/findings.md`. Beauftrage den `independent-reviewer` mit leerem Kontext, neutral formuliert („Stelle fest, ob der Skill … vollständig, belegt und frei von Projekt-, Organisations- und Personendaten ist“), mit der Prüfliste `${CLAUDE_PLUGIN_ROOT}/templates/review/checklist-technology-skill.md` und Verweis auf `${CLAUDE_PLUGIN_ROOT}/rules/review.md`. Wesentliche Befunde behebst du; höchstens eine Nachprüfung der geänderten Stellen. Befunde mit Wirkung für den Nutzer legst du dem Projektleiter vor. Ein Prüfbericht liegt in `docs/03-review/<JJJJ-MM-TT>-review-tech-<name>.md`, falls Befunde bestehen; sonst vermerke das Ergebnis im Abschlussbericht.
6. **Übergabe.** Der Skill ist sofort nutzbar; ordne ihn künftig den Fachexperten zu, die die Technologie betreffen. Bitte den Projektleiter um Bestätigung des angelegten Skills. Weise darauf hin, dass der Skill am Projekt erprobt wird und mit `/apptrellis:tech-promote` ins Plugin übernommen werden kann.
7. **Abschluss.** Abschlussbericht: Technologie, gelesene Dateien, Quellen der Recherche, Prüfergebnis, offene Punkte; dann Folge-Befehle.

Rückfragen und Freigaben: Technologie und Umfang (Schritt 1), Quellenzugriff (Schritt 2/3), Entscheidung bei Befunden mit Wirkung (Schritt 5), Bestätigung des angelegten Skills (Schritt 6).

## Ergebnisse

* Skill `tech-<name>/SKILL.md` im Projektordner für Skills (`.claude/skills/`), nach Vorlage.
* Ggf. Prüfbericht des `independent-reviewer` in `docs/03-review/`.

## Grenzen

* Ein vorhandener Skill wird nie überschrieben.
* Der Skill liegt im Projekt, nicht im Plugin. Änderungen am Plugin selbst gehen nicht von diesem Befehl aus (dafür `/apptrellis:tech-promote`).
* Ein eigener Freigabeschritt ist für Skills nicht vorgesehen.

## Folge-Befehle

* `/apptrellis:tech-promote` - erprobten Skill per Pull Request ins Plugin-Repo übernehmen
* `/apptrellis:design` bzw. der Befehl der aktuellen Phase - mit dem neuen Fachwissen weiterarbeiten
* `/apptrellis:status` - Stand abrufen
