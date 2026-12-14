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

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen: nenne den Installationsweg (Windows: `winget install Python.Python.3.12`; macOS: Homebrew; Linux: Paketverwaltung), installiere nur nach Rückfrage und beende `setup` mit dem Hinweis, es danach erneut auszuführen (ohne Python blockieren die Hooks).

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start setup` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts und die Leseliste. Bei einem Erstlauf ist der Stand leer; das ist kein Fehler.
2. Bei `STOP`: Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du.
3. Lies vollständig die Dateien unter „LESEN“, die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf.
4. Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

## Ablauf

1. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 0, Ziel (Einordnung und Setup), vorhandener Stand. Danach Rückfrage mit Optionen nach dem Sitzungsziel, z.B. „Einordnung abschließen“, „Setup vollständig durchführen“, „nur Projektkonfiguration festlegen“.
2. **Einordnung im Dialog.** Klassen, Schutzbedarfsstufen (Merkmal der Daten, Untergrenzen) und Inhalt der Varianten nennt `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" elements`. Erfrage die Angaben einzeln und mit Antwortoptionen und halte sie in `docs/00-project/project-profile.md` fest:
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
   1. Lege `apptrellis.yaml` aus Klasse und Schutzbedarf an: `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" init --class <H|T|E> --protection <low|normal|high>`. Die Variante je Prozesselement ist die der Klasse; wo der Schutzbedarf eine Untergrenze setzt, gilt mindestens diese Variante.
   2. Zeige die Konfiguration als Tabelle (Prozesselement, Variante, Inhalt; `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" elements`); kennzeichne Abweichungen vom Standard der Klasse. Schließe den Befehl nicht ab, bevor die Tabelle angezeigt wurde.
   3. Rückfrage mit Optionen, ob einzelne Prozesselemente abweichend festgelegt werden sollen (z.B. bei H den technischen Entwurf in Variante E oder einen Prototyp; die Mockups im Entwurf als `reduced`).
   4. Jede Abweichung vom Standard der Klasse erhält einen Vermerk mit `DEC`-ID (`design-mockups: reduced` ist immer eine Abweichung mit `DEC`). Eine Variante unterhalb der Untergrenze des Schutzbedarfs erhält eine `EXC`-ID und einen Eintrag in `gaps-and-exceptions.md`. Abweichungen schreibst du mit `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" set <schlüssel> <wert> --dec <DEC-ID>` bzw. `--exc <EXC-ID>`.
   5. Trage die Fassungen unter `synced` ein: Version von AppTrellis; Regelwerk „none“ oder dessen Fassung.
   6. Schreibzugriff: `apptrellis.yaml` wird nur über `tools/project_config.py` geschrieben (`init` durch diesen Befehl); der Hook lässt diese Aufrufe zu. Bearbeite die Datei nie anders.
4. **Dokumentationsstruktur einrichten.** Alle Ordner und Dateien der Repo-Vorlage (`${CLAUDE_PLUGIN_ROOT}/templates/repo/`) müssen vorhanden und mit Kopf (`status: draft`, Version, Datum) versehen sein; Vorlagen für einzelne Dokumente liegen unter `${CLAUDE_PLUGIN_ROOT}/templates/`. Außerdem: `.gitignore` schließt `raw/` aus; `.claude/settings.json` enthält den Plugin-Eintrag (Marketplace `apptrellis`); `project-profile.md` erhält den Abschnitt „Umgebungen“ (Test-System, Zielumgebung des Prototyps, Hosts), den `prototype` und `build` ergänzen; `docs/00-project/changes.md` und `docs/04-release/` sind angelegt; fehlende Teile legst du an. `rulebook-profile.md` entsteht nur mit Regelwerk. Bringt ein Regelwerk eigene Fassungen von `CLAUDE.md` und `.claude/settings.json` mit, gehen diese vor; AppTrellis ergänzt sie nur.
5. **Regelwerk zuschalten** (nur T und E, nur wenn eines angegeben wurde): Lies dann `${CLAUDE_PLUGIN_ROOT}/skills/setup/rulebook.md` und verfahre danach; sonst liest du die Datei nicht.
6. **Zugänge prüfen.**
   * Stelle fest, welche Zugänge und Werkzeuge vorhanden sind (z.B. Power Platform, HubSpot, Produktionsserver, zusätzliche Dokumentation hinter Zugangsdaten).
   * Halte je Zugang in `project-profile.md` (Abschnitt Zugänge) fest, wem er gehört (privat oder Organisation) und ob er für dieses Projekt genutzt werden darf. Ein Zugang einer Organisation steht einem privaten Projekt nur zur Verfügung, wenn der Projektleiter die Zulässigkeit ausdrücklich bestätigt; dasselbe gilt umgekehrt. Ohne Bestätigung gilt der Zugang als nicht nutzbar. Nimm die Zuordnung nie an.
   * Frage Zugangsdaten nicht ab, notiere sie nicht und übernimm sie nicht in Repo oder Chat (Mindestregel 6).
7. **Lokale Programme prüfen.** Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" doctor` aus und nenne dem Projektleiter, was fehlt, mit Zweck und Installationsweg aus der Ausgabe. Pflicht sind Git (unter Windows mit Git Bash, weil die Hooks in Bash starten) und Python ab 3.10. Alles Übrige nur, soweit das Projekt es braucht. Installiert wird nur nach Rückfrage (Mindestregel 8: neue Abhängigkeiten prüft ein Mensch).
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

* Klasse, Schutzbedarf und jede Abweichung entscheidet der Projektleiter; du schlägst vor.
* Schreibe weder in `src/` noch in `prototype/` und führe keine Befehle mit Zugangsdaten aus.
