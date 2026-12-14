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

## Gemeinsame Startschritte

1. Prüfe per Shell, ob Python ab 3.10 startet (Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nur einer, der startet und mindestens 3.10 meldet; der Microsoft-Store-Platzhalter zählt nicht). Fehlt Python: brich ab und verweise auf `/apptrellis:setup`.
2. Lies vollständig: `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`, `${CLAUDE_PLUGIN_ROOT}/rules/review.md`, `${CLAUDE_PLUGIN_ROOT}/rules/security-baseline.md`.
3. Lies die Projektdateien: `apptrellis.yaml` (wird im Auftrag mitgegeben, keine Verzweigung), Einordnung und Zugänge (`docs/00-project/project-profile.md`: Zugänge, Eigentümer, Zulässigkeit), Status der Dokumente, `docs/00-project/open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md`; `docs/00-project/rulebook-profile.md`, soweit vorhanden (Vorgaben zu Technologie).
4. Pflichtlektüre außerdem: die Vorlage `${CLAUDE_PLUGIN_ROOT}/templates/technology-skill/SKILL.md`. Zum Nachschlagen: vorhandene Technologie-Skills als Beispiel (`${CLAUDE_PLUGIN_ROOT}/skills/tech-*/SKILL.md`, `.claude/skills/tech-*/SKILL.md`).
5. Fehlende Voraussetzungen meldest du, statt Annahmen zu treffen.

Der Befehl ist kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Gesprächsführung nach `conversation.md`.

## Ablauf

1. **Technologie klären.** Frage Name und Einsatzgebiet ab (Rückfrage mit Optionen, auch Vorschläge aus der Erstausstattung: Python, PowerShell, Microsoft Power Apps, Power Automate, Power BI, Teams Apps, Atlassian REST API, Atlassian Automatisierungen, Node.js, TypeScript, React, HubSpot, Docker). Prüfe, ob schon ein Skill zu dieser Technologie im Plugin (`${CLAUDE_PLUGIN_ROOT}/skills/`) oder im Projekt (`.claude/skills/`) liegt. Wenn ja: melde es, überschreibe nie, biete Erweiterung statt Neuanlage an (Rückfrage).
2. **Punkte abfragen.** Die sieben Inhalte eines Technologie-Skills gliedern die Abfrage; frage nur, was der Projektleiter beitragen kann: (1) Einsatzgebiet, Stärken, Grenzen, Lizenzmodell und Betriebskosten; (2) Verweise auf offizielle Dokumentation und Entwicklerdokumentation (auch Dokumentation hinter Zugangsdaten); (3) Zugangsprüfung (welche Werkzeuge und Zugangsdaten zu Beginn abzufragen sind); (4) Vorgaben für Prototyp, Entwicklung und Test; (5) Bausteine (Umsetzung des Baustein-Katalogs auf der Plattform, Erkennung von Einzelstücken durch den `drift-checker`); (6) Rechtemodell (Zugriffsschicht auf der Plattform, Erkennung von Zugriffen an ihr vorbei); (7) Schemaänderungen und Rollback. Weitere Angaben: Einsatzzweck im Projekt, vorhandene Zugänge, Lizenz- und Kostenrahmen, gewünschte Tiefe. Hole die Zustimmung zum Quellenzugriff ein.
3. **Recherchieren.** Beauftrage den `technology-expert` (bei Bedarf mehrfach parallel, je Technologiebereich; nur Bericht) mit Auftrag, Pflichtlektüre und den Angaben des Projektleiters: Dokumentation recherchieren und je Inhaltspunkt einen belegten Entwurf mit Fundstellen der Quellen liefern. Auftrag nach `coordination.md`, Abschnitt A (Pflichtlektüre getrennt vom Nachschlagen, `ways-of-working.md` in der Pflichtlektüre, Rückbericht mit gelesenen Dateien und Quellen). Zugangsdaten werden nie ausgelesen oder notiert; Zugänge einer Organisation nutzt er nur, wenn der Projektleiter die Zulässigkeit laut Zugangsprüfung bestätigt hat.
4. **Skill anlegen.** Du legst den Skill nach Vorlage im Projektordner für Skills an: `.claude/skills/tech-<name>/SKILL.md` (Namensschema `tech-<name>`, Kleinbuchstaben und Bindestriche, wie im Plugin). Der Skill enthält alle sieben Inhaltspunkte, jeweils mit Verweis auf Quellen, wo zutreffend. Inhalt: nur Allgemeines zur Technologie. Angaben einer Organisation (Umgebungen, Konventionen, Lizenzen) gehören ins Regelwerk-Profil, projektbezogene Angaben in die Projektdokumentation, nicht in den Skill. Nie Secrets, Zugangsdaten, Personendaten, Projektinhalte oder Organisationsangaben. Nur du schreibst den Skill; der `technology-expert` liefert nur Bericht.
5. **Prüfen lassen.** Beauftrage den `independent-reviewer` mit leerem Kontext, neutral formuliert („Stelle fest, ob der Skill … vollständig, belegt und frei von Projekt-, Organisations- und Personendaten ist“), mit der Prüfliste „Technologie-Skill“ (Vorlage und Punkte laut `${CLAUDE_PLUGIN_ROOT}/templates/technology-skill/SKILL.md` und den Prüflisten unter `${CLAUDE_PLUGIN_ROOT}/templates/review/`) und Verweis auf `${CLAUDE_PLUGIN_ROOT}/rules/review.md`. Wesentliche Befunde behebst du; höchstens eine Nachprüfung der geänderten Stellen. Befunde mit Wirkung für den Nutzer legst du dem Projektleiter vor. Ein Prüfbericht liegt in `docs/03-review/`, falls Befunde bestehen; sonst vermerke das Ergebnis im Abschlussbericht.
6. **Übergabe.** Der Skill ist sofort nutzbar; ordne ihn künftig den Fachexperten zu, die die Technologie betreffen. Bitte den Projektleiter um Bestätigung des angelegten Skills. Weise darauf hin, dass der Skill am Projekt erprobt wird und mit `/apptrellis:tech-promote` ins Plugin übernommen werden kann.
7. **Abschluss.** Abschlussbericht: Technologie, gelesene Dateien, Quellen der Recherche, Prüfergebnis, offene Punkte; dann Folge-Befehle.

Rückfragen und Freigaben: Technologie und Umfang (Schritt 1), Quellenzugriff (Schritt 2/3), Entscheidung bei Befunden mit Wirkung (Schritt 5), Bestätigung des angelegten Skills (Schritt 6).

## Ergebnisse

* Skill `tech-<name>/SKILL.md` im Projektordner für Skills (`.claude/skills/`), nach Vorlage.
* Ggf. Prüfbericht des `independent-reviewer` in `docs/03-review/`.

## Grenzen

* Ein vorhandener Skill wird nie überschrieben.
* Der Skill liegt im Projekt, nicht im Plugin. Änderungen am Plugin selbst gehen nicht von diesem Befehl aus (dafür `/apptrellis:tech-promote`).
* Setze nie `approved` (ein eigener Freigabeschritt ist für Skills nicht vorgesehen); ändere die Projektkonfiguration nicht.

## Folge-Befehle

* `/apptrellis:tech-promote` - erprobten Skill per Pull Request ins Plugin-Repo übernehmen
* `/apptrellis:design` bzw. der Befehl der aktuellen Phase - mit dem neuen Fachwissen weiterarbeiten
* `/apptrellis:status` - Stand abrufen
