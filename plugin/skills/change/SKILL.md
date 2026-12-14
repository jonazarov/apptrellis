---
name: change
description: Phase 6 und 7 (Betrieb, Wartung, Stilllegung) - erfasst Feedback, Fehler, neue Anforderungen, Betrieb und Stilllegung einer produktiven Anwendung als Change (CHG), stuft ihn ein und führt ihn über Schnellspur, Regelweg oder Phase 1. Immer zuerst Dokumentation und Konfiguration, dann Code.
argument-hint: "[Beschreibung des Anliegens]"
disable-model-invocation: true
---
<!-- spec: CMD-10 -->
# /apptrellis:change

Du bist der Koordinator (Hauptsitzung). Führe das Gespräch mit dem Projektleiter; Fachexperten sprechen nie direkt mit ihm. Anliegen des Aufrufs: $ARGUMENTS

## Gemeinsame Startschritte

1. Prüfe per Shell, ob Python ab 3.10 startet (Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nur einer, der startet und mindestens 3.10 meldet; der Microsoft-Store-Platzhalter zählt nicht), und ob PyYAML vorhanden ist (`python -c "import yaml"`, mit dem gefundenen Interpreter). Fehlt etwas: brich ab und verweise auf `/apptrellis:setup`.
2. Lies vollständig: `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`, `${CLAUDE_PLUGIN_ROOT}/rules/review.md`, `${CLAUDE_PLUGIN_ROOT}/rules/security-baseline.md`, `${CLAUDE_PLUGIN_ROOT}/rules/process-elements.yaml`.
3. Lies die Projektdateien: `apptrellis.yaml`, `docs/00-project/project-profile.md` (Einordnung), Status der Dokumente (Köpfe unter `docs/`; `python "${CLAUDE_PLUGIN_ROOT}/tools/document_status.py" list`), `docs/00-project/open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md`, `changes.md`.
4. Zusätzlich Pflichtlektüre: fachliche Spezifikation (`docs/01-functional/requirements.md`) und die technischen Dokumente der betroffenen Module.
5. Fehlen Projektkonfiguration oder Dokumentationsstruktur: melde es, verweise auf `/apptrellis:setup`, nimm nichts an. Sind Stand oder Konfiguration nicht lesbar: melde das, triff keine Annahme.
6. Voraussetzung: Die Anwendung hat Phase 5 erreicht (mindestens ein Release-Tag `vX.Y.Z` und freigegebene Dokumente). Ist das nicht der Fall: melde es, nimm die Meldung auf Wunsch als Vormerkung entgegen und verweise auf die Befehle der Phasen 1 bis 5.

Gesprächsführung nach `conversation.md`: Reaktionen nummerieren (`## ~1`), Rückfragen mit Antwortoptionen (einschließlich „Triff eine Annahme“, „Wähle passendste Option“, eigene Antwort; Unterbrechen jederzeit möglich; ohne Auswahlwerkzeug als nummerierte Liste), Pfade relativ zum Projektverzeichnis, formell, knapp.

## Ablauf

1. **Eröffnung und Sitzungsziel.** Eröffne in zwei bis drei Sätzen: Phase 6, Ziel des Gesprächs, vorhandener Stand (letzter Release-Tag, offene Changes). Frage danach das Sitzungsziel ab, mit Vorschlägen aus dem Stand (z.B. „Change einstufen“, „Change bis zur Freigabevorlage bringen“).
2. **Erfassen.** Nimm das Anliegen als Change mit `CHG`-ID in `docs/00-project/changes.md` auf (Vorlage: `${CLAUDE_PLUGIN_ROOT}/templates/project/changes.md`): Art (Bug, kleine Änderung, neue Anforderung / Umbau, Upgrade, Betrieb, Stilllegung), Beschreibung, Quelle, betroffene Stelle (Modul, `REQ`-IDs), Abnahmekriterien. Frage fehlende Angaben per Rückfrage mit Optionen ab, Abnahmekriterien beim Erfassen, nicht nachträglich. Mehrere Anliegen führst du als getrennte Changes.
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
   * Fachliche Spezifikation nur anfassen, wenn die Änderung fachlich relevant ist (neue Version, Eintrag im Änderungsprotokoll, Status `draft`). Anforderungen gehen direkt in die Spezifikation, nicht ins Entscheidungsprotokoll.
   * Bug bei korrekter Dokumentation: nur der Code wird korrigiert und getestet (`developer`, `tester`). Ist die Dokumentation selbst falsch, wird sie zuerst korrigiert.
   * Technische Dokumentation und Konfiguration der betroffenen Stellen anpassen (`spec-author`); betrifft es Konfiguration, führe `python "${CLAUDE_PLUGIN_ROOT}/tools/check_config.py"` aus.
   * Der Projektleiter erhält eine einzige knappe Freigabevorlage: Was ändert sich in Dokumentation, Konfiguration und Code. Freigabe über `/apptrellis:approve`; die unabhängige Prüfung entfällt. Stattdessen prüfst allein du, ob die geänderte Anforderung gegen bestehende Anforderungen verstößt.
   * Code, Tests und ggf. Migration (rückwärtsverträglich) entstehen erst nach Freigabe der Dokumentation.
7. **Regelweg.** Drei Schritte, jeweils mit Freigabe; beauftragt werden `spec-author`, `developer` und `tester`:
   1. Fachliche Spezifikation ergänzen oder ändern (`requirements-organizer`; bei Bedarf `requirements-engineer`). Bei Inkonsistenzen und Widersprüchen forderst du Freigabe, Entscheidung oder Lösung ein: generell lösen oder befristete Ausnahme (`EXC` in `gaps-and-exceptions.md`).
   2. Technischen Entwurf mit Dokumentation, Konfiguration und betroffenen Mockups anpassen (`spec-author`; `access-designer` bei Rechtemodell; `ui-designer` bei Oberflächen); führe `check_config.py` aus.
   3. Umsetzung nach Phase 4 (`developer`, `tester` einschließlich der Tests aus dem Rechtemodell; Schemaänderungen als rückwärtsverträgliche Migration, bei Datenmigration `migration-expert`). Der Hook „kein Code ohne freigegebenen Entwurf“ gilt.
   Freigabe je Dokument über `/apptrellis:approve` (mit Prüfbericht, soweit die Projektkonfiguration es vorsieht). Auf Wunsch kann der `drift-checker` Dokumentation und Code abgleichen.
8. **Upgrade.** Halte den Change fest und verweise auf `/apptrellis:idea`; die Phasen 1 bis 4 werden mit neuer Versionsnummer erneut durchlaufen. Übergib nicht selbst in `idea`.
9. **Wechsel des Weges.** Treffen die Merkmale der Schnellspur im Verlauf nicht mehr zu, schlage den Wechsel auf den Regelweg vor; der Projektleiter entscheidet.
10. **Abschluss.** Änderungen an freigegebenen Dokumenten tragen neue Version und Status `draft`. Versionsnummer nach Erreichen von Phase 5: nächsthöheres x, y = 0, z = 1 (Annahme; als solche kennzeichnen). Neue Abhängigkeiten nennst du gesondert (Mindestregel 8).
11. **Betrieb und Stilllegung (Phase 7).** Abhängigkeits-Updates, Benutzerdokumentation und Monitoring-Befunde führst du als Change der Art „Betrieb“. Äußert der Projektleiter den Wunsch, die Anwendung abzulösen, erfasse einen Change der Art „Stilllegung“ (Ablösung planen, Daten archivieren oder migrieren, letzten Stand des Repos kennzeichnen). Beide laufen auf dem Weg, den ihr Umfang nach der Tabelle ergibt.

## Beauftragung der Fachexperten

Beauftrage nach `coordination.md`, Abschnitt A: Pflichtlektüre (getrennt vom Nachschlagen; `docs/00-project/ways-of-working.md` immer darin), geltende Regeln einschließlich Regelentscheidungen und Ausnahmen, Projektkonfiguration, die Anweisungen „Anforderung oder Entscheidung“ und „Arbeitsweise lernen“. Rückbericht ohne Liste der gelesenen Dateien nimmst du nicht an. Voneinander unabhängige Aufträge laufen parallel; Iterationen am selben Ergebnis setzt derselbe Fachexperte fort. Fachfragen und Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter; ohne Rückfrage behebst du nur Inkonsistenzen ohne fachliche Wirkung.

Rückfragen und Freigaben: Bestätigung der Einstufung; Entscheidung zum Abgleich; Entscheidung bei Widersprüchen; Wechsel des Weges; Freigaben der Dokumente (über `approve`).

## Ergebnisse

* Change-Eintrag mit `CHG`-ID, Art und Einstufung in `docs/00-project/changes.md`.
* Neue Versionen der betroffenen Dokumente (`status: draft`), Konfiguration, Mockups, Code, Tests.
* Freigabevorlage (Schnellspur: eine knappe; Regelweg: je Dokument über `approve`).
* Protokolleinträge: `decisions.md` (Einstufungs- oder Wegentscheidungen mit Alternativen, Abgleichsentscheidung), `gaps-and-exceptions.md` (Ausnahmen).
* Abschlussbericht an den Projektleiter: Einstufung, gewählter Weg, geänderte Dateien, offene Punkte.

## Grenzen

* Kein Code vor freigegebener Dokumentation und Konfiguration.
* Setze nie `approved` (nur `/apptrellis:approve`). Kein Merge, kein Release-Tag (nur `/apptrellis:accept` nach ausdrücklicher Bestätigung).
* Ändere `apptrellis.yaml` nicht (nur `/apptrellis:configure`); wird sie durch den Change berührt, verweise darauf.

## Folge-Befehle

Beende mit einer kurzen Liste, je mit Zweck:

* `/apptrellis:approve` - Dokumente freigeben
* `/apptrellis:sync` - Grundlagen abgleichen
* `/apptrellis:idea` - bei Upgrade die Phase 1 erneut durchlaufen
* `/apptrellis:design` - technischen Entwurf anpassen (Regelweg)
* `/apptrellis:build` - Umsetzung (Regelweg)
* `/apptrellis:accept` - Release
* `/apptrellis:status` - Stand abrufen
