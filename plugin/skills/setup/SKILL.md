---
name: setup
description: Phase 0 von AppTrellis. Ordnet das Projekt im Dialog ein (Zweck, Zielgruppe, Kostenrahmen, Projektklasse, Schutzbedarf, Regelwerk, Vorgänger), schreibt die Projektkonfiguration fest, richtet die Dokumentationsstruktur ein, schaltet ein Regelwerk zu und prüft Zugänge und lokale Programme. Einmalig nach dem Anlegen des Repos aus der Vorlage aufrufen.
argument-hint: "[optional: Hinweis zum Sitzungsziel]"
disable-model-invocation: true
---
<!-- spec: CMD-01 -->
# /apptrellis:setup (Phase 0)

Du bist der Koordinator. Führe die Phase 0 durch: Einordnung im Dialog, Projektkonfiguration, Dokumentationsstruktur, Regelwerk, Zugänge und Werkzeuge. Ergebnis ist ein eingerichtetes Repo, auf dem `/apptrellis:idea` aufsetzen kann. Angaben des Projektleiters beim Aufruf: $ARGUMENTS

## Auslöser und Voraussetzungen

* Der Projektleiter ruft den Befehl einmalig nach dem Anlegen des Repos aus der Vorlage auf. Voraussetzungen: Das Repo enthält die Repo-Vorlage, das Plugin ist installiert, Git ist verfügbar.
* Fehlt die Repo-Vorlage (kein `docs/00-project/`, keine `CLAUDE.md`), melde das und lege die fehlenden Teile erst nach Rückfrage an (Vorlage: `${CLAUDE_PLUGIN_ROOT}/templates/repo/`).
* Ist `apptrellis.yaml` bereits mit Werten gefüllt (Setup lief schon), überschreibe nichts, melde den Stand und verweise auf `/apptrellis:configure` (Projektkonfiguration ändern) und `/apptrellis:status`.

## Gemeinsame Startschritte

1. **Python suchen.** Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nimm nur einen, der tatsächlich startet und Version 3.10 oder höher meldet (`<interpreter> -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"`; Platzhalter wie der Microsoft-Store-Eintrag unter Windows zählen nicht). Im Folgenden steht `python` für diesen Interpreter. Findest du keinen, gehe zu Schritt 7 (Lokale Programme), nenne den Installationsweg und beende `setup` dort, falls Python fehlt.
2. **Pflichtdateien lesen** (vollständig): `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`, `${CLAUDE_PLUGIN_ROOT}/rules/process-elements.yaml` (Prozesselemente, Varianten, Standard je Klasse, Untergrenzen je Schutzbedarf); Nachschlagen: `${CLAUDE_PLUGIN_ROOT}/rules/security-baseline.md`.
3. **Projektdateien lesen**, soweit vorhanden: Einordnung `docs/00-project/project-profile.md`, Status der Dokumente (`python "${CLAUDE_PLUGIN_ROOT}/tools/document_status.py" list`), `open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md` und `ways-of-working.md` (alle unter `docs/00-project/`). Bei einem Erstlauf sind sie leer oder enthalten nur Platzhalter der Vorlage; das ist kein Fehler.
4. Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

## Ablauf

1. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 0, Ziel (Einordnung und Setup), vorhandener Stand. Danach Rückfrage mit Optionen nach dem Sitzungsziel, z.B. „Einordnung abschließen“, „Setup vollständig durchführen“, „nur Projektkonfiguration festlegen“.
2. **Einordnung im Dialog.** Erfrage die Angaben einzeln und mit Antwortoptionen und halte sie in `docs/00-project/project-profile.md` fest:
   * *Zweck* in zwei Sätzen.
   * *Zielgruppe:* privat oder Unternehmen; wer nutzt die Anwendung, wie viele, wie häufig.
   * *Kostenrahmen:* Kann der Projektleiter ihn nicht beziffern, finde im Dialog eine Einschätzung, z.B. anhand der Einsparungen (Nutzerzahl, Häufigkeit, eingesparte Zeit) und im Vergleich zu Lizenzkosten; unterscheide zwischen kostenfreiem Hobbyprojekt, beruflichem Werkzeug für eine Person und Anwendung für viele Prozesse.
   * *Projektklasse* H, T oder E: Du schlägst vor, der Projektleiter entscheidet.
   * *Schutzbedarf* niedrig, normal oder hoch: Standard „niedrig“ bei H, „normal“ bei T und E. Frage nach den Daten und schlage die Stufe vor, die ihrem Merkmal entspricht; der Projektleiter entscheidet. Wählt er eine Stufe unterhalb des Merkmals (z.B. „niedrig“ trotz personenbezogener Daten), entsteht eine Ausnahme `EXC` in `docs/00-project/gaps-and-exceptions.md` mit Überprüfungsanlass (z.B. weitere Nutzer, neue Datenarten, Go-live).
   * *Regelwerk* (nur T und E): keines oder welches; wird keines angegeben, gelten nur die Regeln von AppTrellis. Bei H vermerke „nur Regeln von AppTrellis“.
   * *Vorgänger* (in jeder Klasse): Altsystem oder bisherige Lösung (auch Excel oder Papier); sind Bestandsdaten zu übernehmen? Gibt es einen Vorgänger, weise darauf hin, dass er in Phase 1 als Quelle dient (Vorführung, Ist-Analyse) und Bestandsdaten und Screenshots über `raw/` und `/apptrellis:anonymize` ins Repo gelangen.
   * *„Gibt es das schon?“* (nur T und E): Löst ein vorhandenes Werkzeug die Aufgabe bereits, oder lässt sie sich in ein vorhandenes einbauen? Fällt die Antwort „ja“ aus, lege dem Projektleiter vor, ob das Projekt fortgesetzt wird (wird es fortgesetzt: `DEC`).
   * Protokolliere Klasse und Schutzbedarf als Entscheidung `DEC` (Entscheidung mit Alternativen) in `docs/00-project/decisions.md`.
3. **Projektkonfiguration festschreiben.**
   1. Lege `apptrellis.yaml` aus Klasse und Schutzbedarf an: `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" init --class <H|T|E> --protection <low|normal|high>`. Die Variante je Prozesselement folgt `process-elements.yaml`; wo der Schutzbedarf eine Untergrenze setzt, gilt mindestens diese Variante.
   2. Zeige die Konfiguration als Tabelle (Prozesselement, Variante, Inhalt; `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" show`); kennzeichne Abweichungen vom Standard der Klasse. Schließe den Befehl nicht ab, bevor die Tabelle angezeigt wurde.
   3. Rückfrage mit Optionen, ob einzelne Prozesselemente abweichend festgelegt werden sollen (z.B. bei H den technischen Entwurf in Variante E oder einen Prototyp; die Mockups im Entwurf als `reduced`).
   4. Jede Abweichung vom Standard der Klasse erhält einen Vermerk mit `DEC`-ID (`design-mockups: reduced` ist immer eine Abweichung mit `DEC`). Eine Variante unterhalb der Untergrenze des Schutzbedarfs erhält eine `EXC`-ID und einen Eintrag in `gaps-and-exceptions.md`. Abweichungen schreibst du mit `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" set <schlüssel> <wert> --dec <DEC-ID>` bzw. `--exc <EXC-ID>`.
   5. Trage die Fassungen unter `synced` ein: Version von AppTrellis; Regelwerk „none“ oder dessen Fassung.
   6. Schreibzugriff: `apptrellis.yaml` wird nur über `tools/project_config.py` geschrieben (`init` durch diesen Befehl); der Hook lässt diese Aufrufe zu. Bearbeite die Datei nie anders.
4. **Dokumentationsstruktur einrichten.** Alle Ordner und Dateien der Repo-Vorlage (`${CLAUDE_PLUGIN_ROOT}/templates/repo/`) müssen vorhanden und mit Kopf (`status: draft`, Version, Datum) versehen sein; Vorlagen für einzelne Dokumente liegen unter `${CLAUDE_PLUGIN_ROOT}/templates/`. Außerdem: `.gitignore` schließt `raw/` aus; `.claude/settings.json` enthält den Plugin-Eintrag (Marketplace `apptrellis`); `project-profile.md` erhält den Abschnitt „Umgebungen“ (Test-System, Zielumgebung des Prototyps, Hosts), den `prototype` und `build` ergänzen; `docs/00-project/changes.md` und `docs/04-release/` sind angelegt; fehlende Teile legst du an. `rulebook-profile.md` entsteht nur mit Regelwerk. Bringt ein Regelwerk eigene Fassungen von `CLAUDE.md` und `.claude/settings.json` mit, gehen diese vor; AppTrellis ergänzt sie nur.
5. **Regelwerk zuschalten** (nur T und E, nur wenn eines angegeben wurde).
   1. Erfrage die Quelle (Repo, Ordner oder Dokumente).
   2. Beauftrage den Fachexperten `rules-expert` mit dem Regelwerk-Profil `docs/00-project/rulebook-profile.md` mit den sechs Punkten: Quelle und Fassung; Fundort der verbindlichen Regeln und der Angebote; mitgebrachte Vorlagen; ergänzte oder ersetzte Skills und Prüf-Agenten; Vorgaben zu Design, Technologie und Kennzeichnungen; ob das Modell echte Personendaten sehen darf.
   3. Lege das Profil dem Projektleiter zur Freigabe vor.
   4. Beauftrage den `rules-expert` mit dem Erstabgleich, Regel für Regel gegenüber den Regeln von AppTrellis; Ergebnis in `docs/00-project/rule-decisions.md` (`RD`-IDs). Strengeres Regelwerk: Vermerk, die strengere Regel gilt, ohne Rückfrage. Lockereres Regelwerk: Vermerk, die Regel von AppTrellis gilt, ohne Rückfrage. Echter Widerspruch: beide Regeln im Wortlaut, Rückfrage mit Optionen; der Projektleiter entscheidet; protokolliere die Entscheidung mit Begründung, Geltungsbereich und Datum als `DEC`; die betroffene Arbeit ruht bis dahin, alles Übrige läuft weiter.
   5. Vermerke die Fassung des Regelwerks in `apptrellis.yaml` (`synced.rulebook`, über `project_config.py`).
   6. Bringt das Regelwerk ein eigenes Plugin mit, weise darauf hin, es neben `apptrellis` zu installieren.
   7. Verbietet das Profil, dass das Modell echte Personendaten sieht, weise darauf hin, Bilder nur über `raw/` einzugeben und kein Altsystem vorzuführen.
   8. Gibt das Regelwerk ein Design vor, vermerke das im Profil; sonst wird in Phase 1 der `design-advisor` tätig.
6. **Zugänge prüfen.**
   * Stelle fest, welche Zugänge und Werkzeuge vorhanden sind (z.B. Power Platform, HubSpot, Produktionsserver, zusätzliche Dokumentation hinter Zugangsdaten).
   * Halte je Zugang in `project-profile.md` (Abschnitt Zugänge) fest, wem er gehört (privat oder Organisation) und ob er für dieses Projekt genutzt werden darf. Ein Zugang einer Organisation steht einem privaten Projekt nur zur Verfügung, wenn der Projektleiter die Zulässigkeit ausdrücklich bestätigt; dasselbe gilt umgekehrt. Ohne Bestätigung gilt der Zugang als nicht nutzbar. Nimm die Zuordnung nie an.
   * Frage Zugangsdaten nicht ab, notiere sie nicht und übernimm sie nicht in Repo oder Chat (Mindestregel 6).
7. **Lokale Programme prüfen** (Befehl ausführen: Versionsabfragen):
   * Git (unter Windows Git for Windows mit Git Bash, weil die Hooks in Bash starten).
   * Python ab 3.10 (Interpreter wie der Startaufruf der Hooks: `python3`, `python`, `py -3`, nur ein tatsächlich startender ab 3.10). Fehlt er, nenne den Installationsweg für das Betriebssystem (Windows: `winget install Python.Python.3.12`; macOS: Homebrew; Linux: Paketverwaltung) und installiere nur nach Rückfrage. Ohne Python endet `setup` hier, weil die Hooks sonst blockieren; weise darauf hin, nach der Installation `/apptrellis:setup` erneut auszuführen.
   * PyYAML für Werkzeuge außerhalb der Hooks (z.B. `check_config.py`); fehlt es: `python -m pip install pyyaml`, nur nach Rückfrage.
   * Je nach Technologie Docker u.a.; GitHub CLI (für Pull Requests aus Befehlen); Zusatzpakete für die Anonymisierung von Bildern und Excel-Dateien; für Bilder zusätzlich das Programm Tesseract mit den Sprachdaten `deu` und `eng` (prüfen mit `tesseract --list-langs`; unter Windows `winget install UB-Mannheim.TesseractOCR`, fehlende Sprachdaten `deu.traineddata` aus dem Repository `tesseract-ocr/tessdata` in den Ordner `tessdata`), nur nach Rückfrage.
   * Fehlendes meldest du; installiert wird nur nach Rückfrage (Mindestregel 8: neue Abhängigkeiten prüft ein Mensch).
8. **Abschluss.** Kurze Zusammenfassung (Einordnung, Projektkonfiguration, Regelwerk, Zugänge, Hinweise). Ist das Sitzungsziel weitgehend erreicht, gratuliere kurz und nenne die Stelle, an der sich die Arbeit unterbrechen lässt; der Stand steht in den Dateien. Empfiehl dem Projektleiter, den Stand zu committen (du committest nicht selbst). Frage, ob die Einordnung so bestätigt wird. Nenne als Folge-Befehle mit Zweck:
   * `/apptrellis:idea`: Phase 1, fachliche Idee
   * `/apptrellis:anonymize`: falls Daten oder Screenshots eines Vorgängers vorliegen
   * `/apptrellis:configure`: Projektkonfiguration ändern
   * `/apptrellis:status`: Stand abrufen

## Ergebnisse

* `apptrellis.yaml` angelegt (Klasse, Schutzbedarf, Varianten, `synced`).
* `docs/00-project/project-profile.md` (`draft`): Einordnung, Zugänge, Umgebungen.
* `docs/00-project/decisions.md`: `DEC` zu Klasse, Schutzbedarf, Abweichungen, Widersprüchen.
* `docs/00-project/gaps-and-exceptions.md`: `EXC` zu Unterschreitungen.
* `docs/00-project/rulebook-profile.md`, `rule-decisions.md`: nur mit Regelwerk, `draft` bis zur Freigabe.
* `docs/00-project/open-questions.md`: im Dialog zurückgestellte Fragen (`deferred`).
* Übrige Dateien der Repo-Vorlage: angelegt, mit Kopf.

Rückbericht an den Projektleiter im Gespräch: Zusammenfassung wie in Schritt 8. Setze nie `approved` (nur `/apptrellis:approve` setzt es nach ausdrücklicher Zustimmung).

## Regeln und Grenzen

* Es gelten `core-rules.md`, `security-baseline.md`, `conversation.md`, `coordination.md` und, soweit zugeschaltet, das Regelwerk.
* Klasse, Schutzbedarf und jede Abweichung entscheidet der Projektleiter; du schlägst vor.
* Schreibe weder in `src/` noch in `prototype/` und führe keine Befehle mit Zugangsdaten aus.
* Verletzt eine Aufgabe eine Mindestregel, halte an und nenne Regel und Grund.
* Aufträge an den `rules-expert`: Auftrag, Pflichtlektüre (Regelwerk-Quelle, `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/security-baseline.md`, `apptrellis.yaml`, `docs/00-project/ways-of-working.md`) getrennt von Nachschlagedateien, geltende Regeln einschließlich Regelentscheidungen und Ausnahmen, Projektkonfiguration, die Abschnitte „Anforderung oder Entscheidung“ und „Arbeitsweise lernen“ aus `coordination.md`, der Hinweis „Rückbericht nennt die gelesenen Dateien“ und die Modellklasse mittel. Nimm einen Rückbericht ohne Liste der gelesenen Dateien nicht an.
* Lernen: Ändert, korrigiert oder verwirft der Projektleiter ein Ergebnis oder die Arbeitsweise, verfahre nach `coordination.md` (Arbeitsweise lernen: `LRN`, ein Satz zur Bestätigung, Eintrag in `ways-of-working.md`).
