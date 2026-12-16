---
name: build
description: Phase 4 von AppTrellis, Umsetzung. Setzt die Anwendung nach freigegebenem Entwurf in Code und Tests um (auch Tests aus dem Rechtemodell); klärt zu Beginn das Test-System und den Umgang mit einem vorhandenen Prototyp. Ohne freigegebenen Entwurf wird kein Code geschrieben.
argument-hint: "[optional: Sitzungsziel, z.B. Modul X umsetzen]"
disable-model-invocation: true
---
<!-- spec: CMD-06 -->
# /apptrellis:build (Phase 4)

Du bist der Koordinator. Lasse die Anwendung nach dem freigegebenen Entwurf in Code umsetzen, einschließlich Tests (auch aus dem Rechtemodell). Ab hier gelten alle Regeln in vollem Umfang; gearbeitet wird nur mit Musterdaten. Angaben des Projektleiters beim Aufruf: $ARGUMENTS

## Auslöser und Voraussetzungen

* Aufruf nach Freigabe des Entwurfs (und gegebenenfalls Abschluss der Phase 3); auch beim Regelweg eines Change (Umsetzung) und nach einer Reifeentscheidung „weitere Schleife: Phase 4“.
* Voraussetzungen: Der technische Entwurf (`docs/02-technical/*`, `config/`) und die fachliche Spezifikation sind freigegeben (Tore `design` und `functional-spec` laut `brief.py`); ist `prototype` in der Projektkonfiguration vorgesehen, ist Phase 3 abgeschlossen oder bewusst übersprungen (`DEC`). Fehlt etwas, melde es und verweise auf `/apptrellis:design`, `/apptrellis:approve` bzw. `/apptrellis:prototype`. Schreibe keinen Code ohne freigegebenen Entwurf (Hook auf `src/`).

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start build` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste.
2. Bei `STOP`: Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du. Prüfe danach die Voraussetzungen dieses Befehls (oben) anhand der Ausgabe, bevor du weiterliest.
3. Lies vollständig die Dateien unter „LESEN“, die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf.
4. Lies außerdem vollständig: die freigegebene fachliche Spezifikation, den freigegebenen Entwurf (Datenmodell, Baustein-Katalog, Rechtemodell, Sicherheitsanforderungen, Modul-Dokumentation, `config/`) und, falls vorhanden, `docs/00-project/rulebook-profile.md`. Von den Technologie-Skills der gewählten Technologie liest du nur die Punkte 2, 3 und 4 (`python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" tech <name> 2 3 4`); an Fachexperten gehen die Punkte, die sie brauchen (`delegation.md`). Zum Nachschlagen: Mockups, `prototype/` (falls vorhanden), `design-notes.md`, Prüfliste `${CLAUDE_PLUGIN_ROOT}/templates/review/checklist-code.md`.
5. Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

Aus `apptrellis.yaml` zählen hier: `tests`, `prototype`, `independent-review`, `technical-design`. Die Tests richten sich nach der Variante: H Grundfunktionen; T zusätzlich Oberflächentests der Kernabläufe; E zusätzlich Nutzertest (die Härtungsprüfung gehört zur Abnahme in Phase 5).

## Ablauf

1. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 4, Ziel, Stand. Rückfrage nach dem Sitzungsziel, z.B. „Test-System einrichten“, „Bausteine und Zugriffsschicht bauen“, „Modul <X> umsetzen“, „Stand zur Reifeentscheidung bringen“.
2. **Zu Beginn.**
   1. *Konfigurationsprüfung:* `python "${CLAUDE_PLUGIN_ROOT}/tools/check_config.py"` ausführen; kläre Befunde zuerst (Entwurf anpassen und zur Freigabe vorlegen), bevor Code entsteht.
   2. *Test-System:* Erfrage das Test-System (Rückfrage mit Optionen: lokal, vorhandenes Test-System, einzurichten) und richte es ggf. mit dem Projektleiter ein; Agenten arbeiten lokal oder auf dem Test-System, nie auf dem Produktionsserver. Trage das Ergebnis im Abschnitt „Umgebungen“ von `docs/00-project/project-profile.md` ein; ein dort eingetragener Test-System-Host ist von der Server-Sperre ausgenommen. Als Test-System kann lokales Docker dienen.
   3. *Prototyp (falls `prototype/` existiert):* Der Projektleiter entscheidet: neu aufbauen oder Code übernehmen. Verbietet das Regelwerk-Profil die Übernahme von Prototyp-Code, wird neu aufgebaut, ohne Rückfrage. Bei Übernahme prüft und korrigiert der `developer` den Code gegen Entwurf, Baustein-Katalog, Rechtemodell und alle Regeln, bevor er nach `src/` gelangt; der Prototyp-Stand selbst wird nie ausgeliefert. Protokolliere die Entscheidung als `DEC`.
   4. *Release-Automatisierung:* Sie gehört nicht zur Repo-Vorlage; sie hängt von Technologie und Regelwerk ab und wird in dieser Phase eingerichtet. Merge und Release-Tag bleiben bestätigungspflichtig.
3. **Umsetzung, Stück für Stück.** Zerlege die Arbeit nach Modulen und Anforderungen und beauftrage den `developer` (mittel); voneinander unabhängige Aufträge parallel, Nachbesserungen als Rückauftrag an denselben Fachexperten. Reihenfolge: zuerst die allgemeinen Grundlagen (Bausteine nach Baustein-Katalog, zentrale Zugriffsschicht nach `config/permissions.yaml`), dann die Module, die nur konfigurieren und auf Regeln verweisen. Jedes Stück Code berücksichtigt die allgemeine und die modulspezifische Dokumentation und Konfiguration; Code und Tests nennen die zugehörige `REQ`-ID. Module enthalten keinen eigenen Oberflächen-Code und keine eigenen Rechteprüfungen.
4. **Tests.** Beauftrage den `tester` (mittel): Unit-Tests und, nach Variante, Oberflächentests der Kernabläufe gegen die vorgegebene Dokumentation und Konfiguration; Tests aus dem Rechtemodell (je Rolle, Objekt und Operation ein erlaubter oder verbotener Zugriff, je Sichtbarkeitsbereich ein Fall diesseits und jenseits der Grenze); nur Musterdaten. Führe die Tests selbst aus und melde das Ergebnis. Fehlgeschlagene Tests werden vor Abschluss behoben.
5. **Reicht der Entwurf nicht aus oder widerspricht er sich,** passe zuerst Dokumentation und Konfiguration an und lege sie dem Projektleiter zur Freigabe vor (neue Version, `/apptrellis:approve`); erst danach wird der Code geschrieben. Eine Anforderung oder deren Änderung geht direkt in die Spezifikation, nicht als `DEC`.
6. **Schemaänderungen** erfolgen als rückwärtsverträgliche Migration (erst erweitern, später aufräumen), damit ein Rollback möglich bleibt.
7. **Neue Abhängigkeiten:** Vor dem ersten Code einer Technologie im Projekt und vor jeder neuen Abhängigkeit rufst du über die Quellen aus Punkt 2 des Technologie-Skills die aktuelle unterstützte Version und offene Sicherheitshinweise ab und hältst sie mit Abrufdatum in der technischen Spezifikation fest (sie stehen nicht im Skill). Der Hook meldet Änderungen an Abhängigkeitsdateien; lege sie dem Projektleiter zur Prüfung vor (existiert das Paket, wird es gepflegt?); Versionen werden festgeschrieben.
8. **Datenübernahme:** Sind Daten aus einem Altsystem oder anderen Systemen zu übernehmen, schlage `/apptrellis:migrate` vor; die Vorbereitung gehört in diese Phase. `build` selbst baut kein Migrationsskript.
9. **Rücksprung.** Kleine Ergänzungen lassen sich innerhalb der Phase einarbeiten. Überschreiten sie das, schlage die Rückkehr vor; der Projektleiter entscheidet: Phase 1 (fachliche Änderung), Phase 2 (Entwurf grundlegend nachzubessern: Technologie, Datenmodell, Baustein-Katalog, Rechtemodell), Phase 3 (Lösungsweg zuerst am Prototyp erproben). Danach werden die folgenden Phasen erneut durchlaufen, soweit sie betroffen sind.
10. **Abgleich auf Wunsch.** Biete den `drift-checker` (mittel) an (Module am Baustein-Katalog vorbei, Datenzugriffe an der Zugriffsschicht vorbei); er ist vor jedem Release Pflicht und wird in `/apptrellis:accept` ausgeführt.
11. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, leite eine Erkenntnis (`LRN`) ab, lege sie in einem Satz zur Bestätigung vor und trage sie in `docs/00-project/ways-of-working.md` ein.
12. **Abschluss.** Ist das Sitzungsziel weitgehend erreicht, gratuliere kurz und nenne die Stelle, an der sich die Arbeit unterbrechen lässt. Rückbericht im Gespräch: umgesetzte Anforderungen, Testergebnis, offene Lücken, Hinweise. Nenne als Folge-Befehle mit Zweck:
    * `/apptrellis:migrate`: Migrationsskript
    * `/apptrellis:approve`: geänderte Entwurfsdokumente
    * `/apptrellis:decide`: Reifeentscheidung nach der Umsetzung
    * `/apptrellis:status`: Stand abrufen

## Aufträge an Fachexperten

Aufträge nach `delegation.md`. Pflichtlektüre im Auftrag: freigegebene fachliche Spezifikation, freigegebener Entwurf mit `config/`, Technologie-Skills mit den Punkten, die der Fachexperte braucht, `rulebook-profile.md` falls vorhanden; zum Nachschlagen: Mockups, `prototype/`, `design-notes.md`.

## Ergebnisse

* `src/`: Code der Anwendung; `tests/`: Unit-, Oberflächen- und Rechtemodell-Tests.
* Neue Versionen von Entwurfsdokumenten und geänderte `config/`, bei Anpassungen; der Phasenschritt gilt dann als geändert und wird über `/apptrellis:approve` erneut freigegeben.
* `docs/00-project/decisions.md`: `DEC` zu Prototyp-Umgang, Test-System, Abhängigkeiten, Rücksprung.
* `docs/00-project/gaps-and-exceptions.md`: bekannte Lücken und befristete Ausnahmen.

## Regeln und Grenzen

* Alle Regeln gelten in vollem Umfang: Mindestregeln, Sicherheits-Grundanforderungen, Baustein-Katalog (Module konfigurieren nur), Rechtemodell (nur über die Zugriffsschicht), Regelwerk.
* Kein Code ohne freigegebenen Entwurf; keine Änderung des Entwurfs ohne Freigabe der neuen Version.
* Gearbeitet wird nur mit Musterdaten; keine echten Personendaten, keine Secrets in Repo, Image, Chat oder Log (gerät eines hinein, wird es sofort erneuert).
