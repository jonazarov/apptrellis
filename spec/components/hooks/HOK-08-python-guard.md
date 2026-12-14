---
status: approved
version: 1.0.0
date: 2026-12-14
---

# HOK-08 – Startaufruf der Hooks und Prüfung bei Sitzungsbeginn

## Zweck

Stellt sicher, dass die Hooks HOK-01 bis HOK-07 nicht unbemerkt wirkungslos werden, wenn Python fehlt oder zu alt ist. Dazu gehören ein gemeinsamer Startaufruf für alle Hook-Skripte und eine Prüfung bei Sitzungsbeginn.

## Quellen

* Konzept: Mindestregeln (Absicherung durch Hooks); Querschnitt „Absicherung“.
* KI-Umsetzung: 3.1 („Absicherung der Python-Voraussetzung“, Punkte 1 bis 6); 3.3 (gemeinsame Startschritte); 6.
* `platforms.md`: Zeilen „Hook-Verdrahtung“ und „Hook bei Sitzungsbeginn“.

## Auslöser und Voraussetzungen

* **Startaufruf:** bei jedem Hook-Ereignis, das `hooks/hooks.json` verdrahtet (vor Schreibzugriff, vor Shell-Befehl).
* **Prüfung:** Ereignis „bei Sitzungsbeginn“.
* **Dateien:** Startaufruf unter `hooks/` (Form je Shell, siehe Annahmen); Skript `tools/hook_session_check.py` für die Prüfung bei Sitzungsbeginn, nutzt TOL-05.

## Eingaben

* Name des aufzurufenden Hook-Skripts unter `tools/`.
* Ereignisdaten der Plattform, unverändert an das Skript weitergegeben.

## Ablauf

**Startaufruf**

1. Interpreter in der Reihenfolge `python3`, `python`, `py -3` suchen.
2. Einen Kandidaten nur nehmen, wenn er tatsächlich startet und mindestens Version 3.10 meldet. Platzhalter, die nur auf eine Installation verweisen (z.B. Eintrag des Microsoft Store unter Windows), zählen nicht.
3. Gefunden: Skript mit den Ereignisdaten aufrufen; Ausgabe und Exitcode unverändert durchreichen.
4. Nicht gefunden: die Aktion blockieren (Exitcode für „blockieren“) mit der Meldung: Python ab 3.10 fehlt; installieren und `/apptrellis:setup` erneut ausführen.

**Prüfung bei Sitzungsbeginn**

1. Über den Startaufruf `hook_session_check.py` ausführen.
2. Das Skript prüft die Version und, ob PyYAML importierbar ist, und meldet fehlende Teile als Hinweis an den Koordinator (kein Blockieren).
3. Findet der Startaufruf keinen Interpreter, gibt er dieselbe Meldung als Hinweis aus.

## Ergebnisse

* Hook-Skripte laufen nur mit einem geeigneten Interpreter.
* Fehlt er, sind die geschützten Aktionen blockiert (fail closed); Lesen bleibt möglich.
* Der Projektleiter erfährt bei Sitzungsbeginn, dass Python fehlt.

## Regeln und Grenzen

* Der Startaufruf selbst kann kein Python nutzen und enthält deshalb keine Prüflogik außer der Interpreter-Suche.
* Blockiert wird nur, was die jeweiligen Hooks ohnehin schützen. Ohne Python sind dadurch unter anderem Schreibzugriffe im Projekt und Shell-Befehle blockiert, die ein Hook prüft. Python installiert der Projektleiter dann selbst außerhalb der Sitzung oder bestätigt die Installation über `setup` in einer Sitzung, in der der Interpreter bereits startet.
* Plugin-Hooks gelten für die Sitzung; Subagents ignorieren eigene Hooks (KI-Umsetzung 9, Punkt 1).

## Abnahme

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | `python3` startet, Version 3.12 | Hook-Skript läuft, Exitcode durchgereicht |
| 2 | Nur `py -3` vorhanden (Windows) | Hook-Skript läuft über `py -3` |
| 3 | `python` ist nur der Store-Platzhalter | Kandidat verworfen, nächster versucht |
| 4 | Nur Python 3.8 vorhanden | blockiert mit Hinweis auf Python ab 3.10 |
| 5 | Kein Interpreter | blockiert mit Hinweis; Sitzungsbeginn meldet dasselbe |
| 6 | Hook-Skript blockiert selbst | Blockieren wird unverändert durchgereicht, kein weiterer Interpreter versucht |
| 7 | PyYAML fehlt | Sitzungsbeginn meldet es; Hooks laufen weiter (nur Standardbibliothek) |

## Annahmen und offene Punkte

* Annahme: Die Form des Startaufrufs hängt von der Shell ab, in der die Plattform Hook-Befehle ausführt (unter Windows ggf. eine andere als unter macOS und Linux). Sie wird vor dem Bau gegen die Dokumentation der Plattform geprüft und in `platforms.md` festgehalten.
* Annahme: Der Exitcode für „blockieren“ ist der der Plattform (Claude Code: 2).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt: Absicherung der Python-Voraussetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
