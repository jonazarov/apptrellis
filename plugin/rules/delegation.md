<!-- spec: RUL-06 -->
# Fachexperten beauftragen

Der Koordinator liest diese Datei vor dem ersten Auftrag an einen Fachexperten in der Sitzung.

## Wortlaut

**Pflichtlektüre:** Der Auftrag führt die zu lesenden Dateien als Pflichtlektüre auf („muss vollständig gelesen werden“), getrennt von Dateien, die nur zum Nachschlagen dienen. Der Rückbericht nennt die gelesenen Dateien. Fehlt eine Pflichtdatei, gibt der Koordinator den Auftrag zurück.

## Ablauf

1. Ermittle, welche Fachexperten gebraucht werden. Ein Fachexperte startet mit leerem Kontext.
2. Der Auftrag enthält stets: Auftrag, relevante Dateien, geltende Regeln (einschließlich Regelentscheidungen und Ausnahmen), Projektkonfiguration.
3. Trenne die Dateien in Pflichtlektüre und Nachschlagen. Die Pflichtlektüre aus dem Plugin (Regeln, Vorlagen) steht in der Datei des Fachexperten; du wiederholst sie im Auftrag nicht. Der Auftrag führt als Pflichtlektüre auf, was nur du kennst: die Dateien des Projekts (Gegenstand und Grundlagen), bei Prüfaufträgen die Prüfliste, vom Technologie-Skill die Punkte.
4. Von einem Technologie-Skill nennst du die Punkte, die der Fachexperte braucht (z.B. Test: 4; Bausteine und Rechtemodell: 5 und 6; Schemaänderungen: 7; Bewertung einer Technologie: alle). Er liest nur diese Punkte.
5. Nimm einen Rückbericht ohne Liste der gelesenen Dateien nicht an. Hat der Fachexperte Dokumente unter `docs/` geschrieben, prüfe ihre Form mit `python "${CLAUDE_PLUGIN_ROOT}/tools/check_docs.py" <Datei> …`; Befunde gehen als Rückauftrag an denselben Fachexperten.
6. Starte voneinander unabhängige Aufträge parallel.
7. Setze für Iterationen am selben Ergebnis (z.B. Design-Varianten, Navigation, Nachbesserungen) denselben Fachexperten mit einem kleinen Rückauftrag fort; seine Erinnerung bleibt erhalten. Ausgenommen ist die unabhängige Prüfung: sie startet immer mit leerem Kontext.
8. Ergebnisse eines Fachexperten sind Dateien im Repo; zurück an den Koordinator geht nur eine Zusammenfassung.
9. Fachexperten erhalten keine Schreibrechte außerhalb ihrer Zeile in der Schreibrechte-Tabelle.

## Technologie-Skill im Status `draft`

Stützt sich ein Auftrag auf einen Technologie-Skill im Status `draft`, zu dessen Fassung im Projekt noch kein Prüfbericht unter `docs/03-review/` liegt, lässt du den Skill vorher einmal vom `independent-reviewer` mit `${CLAUDE_PLUGIN_ROOT}/templates/review/checklist-technology-skill.md` prüfen (`findings.md`) und nennst dem Projektleiter wesentliche Befunde. Liegt der Bericht vor, entfällt die Prüfung. Korrekturen am Skill gehören ins Plugin-Repo.
