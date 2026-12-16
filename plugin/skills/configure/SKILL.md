---
name: configure
description: Zeigt die Projektkonfiguration (apptrellis.yaml) an und ändert auf Wunsch Prozesselement, Schutzbedarf oder Klasse; benennt betroffene Projektergebnisse und legt das Nachziehen zur Entscheidung vor.
argument-hint: "[Prozesselement | protection | class]"
disable-model-invocation: true
---
<!-- spec: CMD-14 -->
# /apptrellis:configure

Du bist der Koordinator (Hauptsitzung). Hinweis des Aufrufs: $ARGUMENTS

Ohne gewünschte Änderung zeigt der Befehl die Projektkonfiguration nur an; die Datei bleibt dann unverändert.

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start configure` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts (Konfiguration mit vermerkten Fassungen, alle Prozesselemente mit Variante und Inhalt, Untergrenzen, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste.
2. Bei `STOP` (z.B. fehlendes `apptrellis.yaml`: auf `/apptrellis:setup` verweisen): Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du.
3. Lies vollständig die Dateien unter „LESEN“, die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf.
4. Zum Nachschlagen: Köpfe und Inhalte der Projektergebnisse, die von einem geänderten Prozesselement abhängen.
5. Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

Der Befehl ist kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Gesprächsführung nach `conversation.md`.

## Ablauf

1. **Anzeigen.** Zeige die Projektkonfiguration als Tabelle (Ausgabe von `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" elements`, auch nach einer Änderung): Prozesselement, Variante, Inhalt; Abweichungen vom Standard der Klasse gekennzeichnet (mit `DEC`-ID); Schutzbedarf, Klasse, Fassungen (`synced`).
2. **Änderung erfragen.** Rückfrage mit Optionen: Prozesselement ändern, Schutzbedarf ändern, Klasse ändern, nichts ändern, eigene Antwort. Nennt der Projektleiter das Prozesselement nicht, biete die Elemente an.
3. **Neue Festschreibung bestimmen.**
   * Prozesselement: Variante H, T oder E; für `design-mockups` zusätzlich `reduced` (nur Kernansichten und Baustein-Mockups; immer eine Abweichung). Kein anderes Element akzeptiert `reduced`.
   * Schutzbedarf: `low`, `normal`, `high`; schlage die Stufe vor, die dem Merkmal der Daten entspricht; der Projektleiter entscheidet.
   * Klasse: ändert den Standard aller Prozesselemente; frage je bestehender Abweichung einzeln, ob sie bleibt oder an den neuen Standard angeglichen wird. Eine Klassenänderung ändert nie automatisch Abweichungen ohne Rückfrage.
4. **Prüfen.**
   * Jede Abweichung vom Standard der Klasse braucht einen Vermerk mit `DEC`-ID.
   * Eine Variante unterhalb der Untergrenze des Schutzbedarfs (`normal`: Abnahme mindestens T; `high`: technischer Entwurf, unabhängige Prüfung, Tests und Abnahme mindestens E) ist nur als dokumentierte Ausnahme möglich: `EXC`-ID in `docs/00-project/gaps-and-exceptions.md` (was, warum, wer, bis wann; Überprüfungsanlass).
   * Ebenso eine Schutzbedarfsstufe unterhalb des Merkmals der Daten (z.B. `low` trotz personenbezogener Daten), mit Überprüfungsanlass (z.B. weitere Nutzer, neue Datenarten, Go-live).
   * Ohne Vermerk bzw. Ausnahme schreibst du die Änderung nicht. Mindestregeln lassen sich durch die Konfiguration nicht abschwächen.
5. **Betroffene Projektergebnisse.** Vergleiche Alt- und Neufestschreibung und liste, welche vorhandenen Ergebnisse der neuen Festschreibung nicht entsprechen (z.B. fehlende Abnahmekriterien bei Wechsel auf T, fehlende Prototyp-Phase, Umfang der Mockups, Prüfpflicht, Tests). Je Ergebnis: Pfad, Abweichung, nötige Arbeit. Die Liste führst du nicht als eigene Datei.
6. **Entscheidung.** Lege dem Projektleiter zur Entscheidung vor (Rückfrage mit Optionen, je Gegenstand oder als Ganzes): nachziehen jetzt, später oder bewusst nicht. Du ziehst Projektergebnisse nicht selbst nach.
7. **Protokollieren, dann schreiben.** Trage zuerst die Entscheidung in `docs/00-project/decisions.md` ein (`DEC`; bei „später“ zusätzlich Eintrag in `gaps-and-exceptions.md`; bei Unterschreitung `EXC`), denn `project_config.py set` verlangt, dass die genannte ID in der Datei existiert. Schreibe erst nach ausdrücklicher Bestätigung der neuen Festschreibung durch den Projektleiter, ausschließlich über:
   * `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" set elements.<Prozesselement> <H|T|E|reduced> --dec DEC-nnn [--exc EXC-nnn]`
   * `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" set protection <low|normal|high> [--exc EXC-nnn]`
   * `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" set class <H|T|E> [--dec DEC-nnn]`
   Zeige das Ergebnis erneut als Tabelle. Bei „jetzt“ stößt du das Nachziehen als Folgearbeit mit den passenden Befehlen an.
8. **Abschluss.** Nenne Folge-Befehle, je mit Zweck.

## Ergebnisse

* `apptrellis.yaml` (neue Festschreibung; Abweichungen mit Vermerk).
* Einträge in `decisions.md` (`DEC`) und `gaps-and-exceptions.md` (`EXC`, „später“).
* Liste der betroffenen Projektergebnisse mit Entscheidung (im Gespräch und in `decisions.md`).
* Bericht an den Projektleiter: geänderte Elemente, Ausnahmen, Entscheidung zum Nachziehen.

## Grenzen

* Maßgeblich ist stets die Projektkonfiguration, nicht die Klasse.

## Folge-Befehle

* `/apptrellis:design` - technischen Entwurf nachziehen
* `/apptrellis:idea` - fachliche Spezifikation nachziehen
* `/apptrellis:approve` - geänderte Dokumente freigeben
* `/apptrellis:status` - Stand abrufen
