---
name: change
description: Phase 6 und 7 (Betrieb, Wartung, Stilllegung) - erfasst Feedback, Fehler, neue Anforderungen, Betrieb und Stilllegung einer produktiven Anwendung als Change (CHG), stuft ihn ein und führt ihn über Schnellspur, Regelweg oder Phase 1. Immer zuerst Dokumentation und Konfiguration, dann Code.
argument-hint: "[Beschreibung des Anliegens]"
disable-model-invocation: true
---
<!-- spec: CMD-10 -->
# /apptrellis:change

Du bist der Koordinator (Hauptsitzung). Führe das Gespräch mit dem Projektleiter; Fachexperten sprechen nie direkt mit ihm. Anliegen des Aufrufs: $ARGUMENTS

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start change` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen, offene Changes) und die Leseliste.
2. Bei `STOP`: Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du (u.a. fehlendes PyYAML). Prüfe danach die Voraussetzungen dieses Befehls (oben) anhand der Ausgabe, bevor du weiterliest.
3. Lies vollständig die Dateien unter „LESEN“, die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf.
4. Lies außerdem vollständig: `docs/00-project/changes.md`, die fachliche Spezifikation (`docs/01-functional/requirements.md`) und die technischen Dokumente der betroffenen Module.
5. Fehlen Projektkonfiguration oder Dokumentationsstruktur: melde es, verweise auf `/apptrellis:setup`, nimm nichts an. Sind Stand oder Konfiguration nicht lesbar: melde das, triff keine Annahme.
6. Voraussetzung: Die Anwendung hat Phase 5 erreicht (mindestens ein Release-Tag `vX.Y.Z` und freigegebene Dokumente). Ist das nicht der Fall: melde es, nimm die Meldung auf Wunsch als Vormerkung entgegen und verweise auf die Befehle der Phasen 1 bis 5.

Gesprächsführung nach `conversation.md`: Reaktionen nummerieren (`## ~1`), Rückfragen mit Antwortoptionen (einschließlich „Triff eine Annahme“, „Wähle passendste Option“, eigene Antwort; Unterbrechen jederzeit möglich; ohne Auswahlwerkzeug als nummerierte Liste), Pfade relativ zum Projektverzeichnis, formell, knapp.

## Ablauf

1. **Eröffnung und Sitzungsziel.** Eröffne in zwei bis drei Sätzen: Phase 6, Ziel des Gesprächs, vorhandener Stand (letzter Release-Tag, offene Changes). Frage danach das Sitzungsziel ab, mit Vorschlägen aus dem Stand (z.B. „Change einstufen“, „Change bis zur Freigabevorlage bringen“).
2. **Erfassen.** Vergib die nächste `CHG`-ID (höchste aus `docs/00-project/changes.md` und den Zweigen `change/*`, plus eins), lege von `main` den Zweig `change/<CHG-ID>` an und wechsle hin: Alles zum Change entsteht dort, samt Freigaben. Bist du schon auf einem Zweig `change/*` oder ist der Arbeitsbaum nicht sauber, kläre das zuerst. Nenne andere offene Zweige. Nimm das Anliegen als Change mit dieser ID in `changes.md` auf (Vorlage: `${CLAUDE_PLUGIN_ROOT}/templates/project/changes.md`): Art (Bug, kleine Änderung, neue Anforderung / Umbau, Upgrade, Betrieb, Stilllegung), Beschreibung, Quelle, betroffene Stelle (Modul, `REQ`-IDs), Abnahmekriterien. Frage fehlende Angaben per Rückfrage mit Optionen ab, Abnahmekriterien beim Erfassen, nicht nachträglich. Mehrere Anliegen führst du als getrennte Changes.
3. **Einstufen.** Beauftrage den `change-classifier` (nur Bericht) mit Anliegen, betroffenen Dokumenten und den Merkmalen der Tabelle; er liefert Einstufungsvorschlag mit Begründung. Lege ihn dem Projektleiter zur Bestätigung vor; der Projektleiter entscheidet. Die Begründung nennt das zutreffende Merkmal.

   | Einstufung | Merkmal | Einstieg |
   |---|---|---|
   | Bug | Anwendung weicht von der Dokumentation ab | Schnellspur |
   | Kleine Änderung | Betrifft ein Modul; kein Eingriff in Datenmodell, Rechtemodell, Sicherheit oder Baustein-Katalog | Schnellspur |
   | Neue Anforderung / Umbau | Alles darüber hinaus | Regelweg |
   | Upgrade | Neue Bereiche, grundlegende Änderungen | Phase 1 |

   Zusätzlich gibt es die Arten „Betrieb“ (Abhängigkeits-Updates, Benutzerdokumentation, Monitoring-Befunde) und „Stilllegung“ (Phase 7); ihr Einstieg richtet sich nach ihrem Umfang gemäß der Tabelle.
4. **Einstieg.** Die Tabelle gilt in allen Varianten, auch in H: Bug und kleine Änderung gehen in die Schnellspur, neue Anforderung und Umbau in den Regelweg, ein Upgrade zu Phase 1.
5. **Abgleich der Grundlagen.** Oberhalb der Schnellspur (Regelweg, Phase 1) führe vor dem Einstieg den Ablauf von `/apptrellis:sync` selbst aus (Datei `${CLAUDE_PLUGIN_ROOT}/skills/sync/SKILL.md` lesen und befolgen, ohne eigene Eröffnung). Die Entscheidung des Projektleiters (jetzt, später, bewusst nicht) wird dort protokolliert; der Change fährt danach fort. In der Schnellspur entfällt der Abgleich.
6. **Schnellspur.** Immer zuerst Dokumentation und Konfiguration, dann Code; reduziert ist nur der Freigabeumfang. Die Schnellspur ersetzt nie Tests und nie die Dokumentation.
   * Fachliche Spezifikation nur anfassen, wenn die Änderung fachlich relevant ist (neue Version, Eintrag im Änderungsprotokoll). Anforderungen gehen direkt in die Spezifikation, nicht ins Entscheidungsprotokoll.
   * Bug bei korrekter Dokumentation: nur der Code wird korrigiert und getestet (`developer`, `tester`). Ist die Dokumentation selbst falsch, wird sie zuerst korrigiert.
   * Technische Dokumentation und Konfiguration der betroffenen Stellen anpassen (`spec-author`); betrifft es Konfiguration, führe `python "${CLAUDE_PLUGIN_ROOT}/tools/check_config.py"` aus.
   * Der Projektleiter erhält eine einzige knappe Freigabevorlage: Was ändert sich in Dokumentation, Konfiguration und Code. Freigabe der geänderten Phasenschritte über `/apptrellis:approve` mit Bezug auf die `CHG`-ID; die unabhängige Prüfung entfällt. Stattdessen prüfst allein du, ob die geänderte Anforderung gegen bestehende Anforderungen verstößt.
   * Code, Tests und ggf. Migration (rückwärtsverträglich) entstehen erst nach Freigabe der Dokumentation.
7. **Regelweg.** Drei Schritte, jeweils mit Freigabe; beauftragt werden `spec-author`, `developer` und `tester`:
   1. Fachliche Spezifikation ergänzen oder ändern (`requirements-organizer`; bei Bedarf `requirements-engineer`). Bei Inkonsistenzen und Widersprüchen forderst du Freigabe, Entscheidung oder Lösung ein: generell lösen oder befristete Ausnahme (`EXC` in `gaps-and-exceptions.md`).
   2. Technischen Entwurf mit Dokumentation, Konfiguration und betroffenen Mockups anpassen (`spec-author`; `access-designer` bei Rechtemodell; `ui-designer` bei Oberflächen); führe `check_config.py` aus.
   3. Umsetzung nach Phase 4 (`developer`, `tester` einschließlich der Tests aus dem Rechtemodell; Schemaänderungen als rückwärtsverträgliche Migration, bei Datenmigration `migration-expert`). Der Hook „kein Code ohne freigegebenen Entwurf“ gilt.
   Freigabe je geändertem Phasenschritt über `/apptrellis:approve` mit Bezug auf die `CHG`-ID (mit Prüfbericht, soweit die Projektkonfiguration es vorsieht). Auf Wunsch kann der `drift-checker` Dokumentation und Code abgleichen.
8. **Upgrade.** Halte den Change fest und verweise auf `/apptrellis:idea`; die Phasen 1 bis 4 werden mit neuer Versionsnummer erneut durchlaufen. Übergib nicht selbst in `idea`.
9. **Wechsel des Weges.** Treffen die Merkmale der Schnellspur im Verlauf nicht mehr zu, schlage den Wechsel auf den Regelweg vor; der Projektleiter entscheidet.
10. **Abschluss.** Geänderte Markdown-Dokumente tragen eine neue Version; ihr Phasenschritt gilt bis zur erneuten Freigabe als geändert. Wurde inzwischen ein anderer Change veröffentlicht, bringe den Zweig vor der nächsten Freigabe auf den Stand von `main`. Nach `main` führt nur `/apptrellis:accept`. Versionsnummer nach Erreichen von Phase 5: nächsthöheres x, y = 0, z = 1 (Annahme; als solche kennzeichnen). Neue Abhängigkeiten nennst du gesondert (Mindestregel 8).
11. **Betrieb und Stilllegung (Phase 7).** Abhängigkeits-Updates, Benutzerdokumentation und Monitoring-Befunde führst du als Change der Art „Betrieb“. Äußert der Projektleiter den Wunsch, die Anwendung abzulösen, erfasse einen Change der Art „Stilllegung“ (Ablösung planen, Daten archivieren oder migrieren, letzten Stand des Repos kennzeichnen). Beide laufen auf dem Weg, den ihr Umfang nach der Tabelle ergibt.

## Beauftragung der Fachexperten

Beauftrage nach `delegation.md`. Vor einem Prüfauftrag (z.B. `drift-checker`) und beim Auswerten eines Prüfberichts lies `${CLAUDE_PLUGIN_ROOT}/rules/findings.md`. Fachfragen und Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter; ohne Rückfrage behebst du nur Inkonsistenzen ohne fachliche Wirkung.

Rückfragen und Freigaben: Bestätigung der Einstufung; Entscheidung zum Abgleich; Entscheidung bei Widersprüchen; Wechsel des Weges; Freigaben der Dokumente (über `approve`).

## Ergebnisse

* Change-Eintrag mit `CHG`-ID, Art und Einstufung in `docs/00-project/changes.md`.
* Zweig `change/<CHG-ID>` mit neuen Versionen der betroffenen Dokumente, Konfiguration, Mockups, Code, Tests.
* Freigabevorlage (Schnellspur: eine knappe; Regelweg: je Phasenschritt über `approve`).
* Protokolleinträge: `decisions.md` (Einstufungs- oder Wegentscheidungen mit Alternativen, Abgleichsentscheidung), `gaps-and-exceptions.md` (Ausnahmen).
* Abschlussbericht an den Projektleiter: Einstufung, gewählter Weg, geänderte Dateien, offene Punkte.

## Grenzen

* Kein Code vor freigegebener Dokumentation und Konfiguration.
* Wird `apptrellis.yaml` durch den Change berührt, verweise auf `/apptrellis:configure`.

## Folge-Befehle

Beende mit einer kurzen Liste, je mit Zweck:

* `/apptrellis:approve` - Dokumente freigeben
* `/apptrellis:sync` - Grundlagen abgleichen
* `/apptrellis:idea` - bei Upgrade die Phase 1 erneut durchlaufen
* `/apptrellis:design` - technischen Entwurf anpassen (Regelweg)
* `/apptrellis:build` - Umsetzung (Regelweg)
* `/apptrellis:accept` - Release
* `/apptrellis:status` - Stand abrufen
