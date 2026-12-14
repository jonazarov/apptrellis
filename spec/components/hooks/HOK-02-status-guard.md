---
status: approved
version: 1.0.0
date: 2026-12-14
---

# HOK-02 – Status `approved` nur durch `approve`

## Zweck

Verhindert, dass ein Dokument den Status `approved` auf einem anderen Weg erhält als durch `/apptrellis:approve` nach ausdrücklicher Zustimmung des Projektleiters.

## Quellen

* Konzept: Mindestregel 2; Status und Versionierung der Dokumente; „Freigabe“ (Begriffe).
* KI-Umsetzung: 5 (Status: „Nur `/apptrellis:approve` setzt `approved`“); 6 (Zeile „Kein Setzen von `approved` durch Fachexperten“); 9 Nr. 1 und 2.

## Auslöser und Voraussetzungen

* **Ereignisse:** (a) vor einem Schreibzugriff auf eine Datei; (b) vor einem Shell-Befehl.
* **Voraussetzung:** Projektwurzel mit `apptrellis.yaml`; sonst erlauben.
* **Skript:** `tools/hook_status_guard.py`; nutzt TOL-05 (Ereignis, Befehlszerlegung) und TOL-02 (Kopf lesen). Der freigegebene Weg ist `tools/set_status.py` (TOL-03).

## Eingaben

* Ereignis (normiert): Art `write` mit Pfad und, soweit die Plattform sie liefert, neuem Inhalt bzw. Ersetzung (`old_text`, `new_text`); oder Art `shell` mit Befehlstext.
* Bisheriger Inhalt der Zieldatei (falls vorhanden).
* Wurzelordner des Plugins (vom Adapter geliefert), um den freigegebenen Aufruf zu erkennen.

## Ablauf

**Prüflogik, Schreibzugriff**

1. Zielpfad normalisieren (wie HOK-01). Gilt nur für Dateien, die einen Kopf im Sinne von TOL-02 tragen können: Markdown- und YAML-Dateien.
2. Status vorher bestimmen (Datei fehlt: kein Status).
3. Status nachher bestimmen: bei Überschreiben aus dem neuen Inhalt; bei Ersetzung durch Anwenden der Ersetzung auf den bisherigen Inhalt (`replace_all` beachten). Lässt sich das Ergebnis nicht bilden (Datei unlesbar), gilt: Enthält `new_text` bzw. der neue Inhalt eine Zeile `status: approved`, wird der Fall als Statuswechsel behandelt.
4. Ist der Status nachher `approved` und vorher nicht `approved`: blockieren. Das gilt auch für neu angelegte Dateien mit `status: approved`.
5. Sonst erlauben. Insbesondere erlaubt: Statuswerte `draft` und `submitted` setzen; Inhalt eines bereits `approved`-Dokuments ändern, wenn der Status gleich bleibt (siehe offene Punkte).

**Prüflogik, Shell-Befehl**

1. Befehlstext in Segmente zerlegen (TOL-05; auch verschachtelte `-c`/`-Command`-Zeichenketten).
2. Ist ein Segment der Aufruf von `set_status.py` aus dem Plugin (Interpreter `python`, `python3` oder `py`; Skriptpfad löst in den Wurzelordner des Plugins unter `tools/` auf): dieses Segment erlauben, auch mit Status `approved`.
3. Für alle übrigen Segmente: blockieren, wenn das Segment (a) das Wort `approved` und mindestens eines der Wörter `status`, `draft`, `submitted` enthält und (b) ein Schreibmuster enthält: Umleitung (`>`, `>>`), `tee`, `sed -i`, `perl -p`/`-i`, `awk -i inplace`, `Set-Content`, `Add-Content`, `Out-File`, `-replace`, `python`/`node` mit Inline-Code, `cp`/`mv`/`copy`/`move` auf eine Datei unter `docs/`.
4. Sonst erlauben.

## Ergebnisse

**Reaktion:** Blockieren mit Begründung: „Der Status `approved` wird nur durch `/apptrellis:approve` gesetzt, nach ausdrücklicher Zustimmung des Projektleiters. Setze höchstens `submitted`.“ Die Begründung nennt Datei und erkannten Wechsel (z.B. `draft` → `approved`). Es wird nichts gemeldet, wenn erlaubt.

## Regeln und Grenzen

**Ausnahmen**

* Der Aufruf von `set_status.py` (TOL-03) aus dem Plugin, durch `/apptrellis:approve`; dazu gehört die Teilfreigabe einzelner Dateien oder Gruppen von Dateien (z.B. Baustein-Mockups, Oberflächen-Mockups; B-02): `approve` ruft das Werkzeug je Datei auf.
* Dateien ohne Kopf mit Statusfeld.

**Grenzen** (KI-Umsetzung 9)

1. Plugin-Hooks gelten für die Sitzung; Subagents ignorieren eigene Hooks (Punkt 1). Der Schutz der Fachexperten besteht deshalb aus zwei Teilen: den Schreibrechten in deren Dateien und diesem Hook in `hooks/hooks.json`.
2. Der Hook kann nicht erkennen, wer `set_status.py` aufruft. Dass nur `approve` es mit `approved` aufruft und erst nach Zustimmung des Projektleiters, ist Prozess (Befehlstext), kein technischer Zwang. Verbindlichkeit: hoch gegen versehentliche oder abgekürzte Wege, nicht gegen absichtliche Umgehung. Die Freigabe als eigener Commit (KI-Umsetzung 5) macht Umgehungen nachvollziehbar.
3. Die Erkennung im Shell-Befehl ist eine Heuristik auf Befehlstext (Punkt 3 betrifft Sperrregeln, gilt hier sinngemäß: ob PowerShell-Befehle zuverlässig erfasst werden, ist nicht bestätigt). Verschleierte Befehle (Kodierung, Variablen, Skriptdateien) werden nicht erkannt.
4. Statuswechsel durch Git (`checkout` eines älteren Stands, `revert`) erfasst der Hook nicht.

## Abnahme

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Schreiben eines Dokuments, Status `draft` → `approved` | blockieren |
| 2 | Ersetzen `status: draft` → `status: approved` in einem Zugriff mit Ersetzung | blockieren |
| 3 | Ersetzen `status: submitted` → `status: approved` | blockieren |
| 4 | Neue Datei mit `status: approved` | blockieren |
| 5 | Status `draft` → `submitted` | erlauben |
| 6 | Inhalt eines `approved`-Dokuments ändern, Status bleibt `approved` | erlauben |
| 7 | Text `approved` im Fließtext, Kopf unverändert (`draft`) | erlauben |
| 8 | Datei ohne Kopf, Fließtext „status: approved“ im Beispielblock weiter unten | erlauben (nur der Kopf zählt) |
| 9 | Shell: `sed -i 's/status: draft/status: approved/' docs/x.md` | blockieren |
| 10 | Shell (PowerShell): `(Get-Content docs/x.md) -replace 'draft','approved' \| Set-Content docs/x.md` mit `status` im Befehl | blockieren |
| 11 | Shell: `echo "status: approved" >> docs/x.md` | blockieren |
| 12 | Shell: `bash -c "sed -i 's/draft/approved/' docs/x.md"` (Status im verschachtelten Text, Wort `status` fehlt, aber `draft`) | blockieren |
| 13 | Shell: `python <Plugin>/tools/set_status.py docs/x.md approved` | erlauben |
| 14 | Shell: `python ./set_status.py docs/x.md approved` (Skript nicht aus dem Plugin) | blockieren |
| 15 | Shell: `python <Plugin>/tools/set_status.py docs/x.md approved; sed -i 's/draft/approved/' docs/y.md` | blockieren (das zweite Segment) |
| 16 | Shell: `git status` oder `grep approved docs/x.md` | erlauben |
| 17 | Projekt ohne `apptrellis.yaml` | erlauben |

## Annahmen und offene Punkte

* **Annahme (Weg für `approve`):** Statt einer Freigabemarke setzt `/apptrellis:approve` den Status über das Werkzeug `set_status.py` (TOL-03), das der Hook ausdrücklich zulässt. Eine Marke müsste selbst vor Fälschung geschützt werden, was denselben Hook-Typ bräuchte. Die Quellen legen den Weg nicht fest.
* **Annahme:** Heuristik für Shell-Befehle wie oben; Wortliste ist Anfangsstand und wird mit Befunden erweitert.
* **Offen:** Soll der Hook zusätzlich verlangen, dass ein Schreibzugriff auf ein `approved`-Dokument den Status auf `draft` und die Version erhöht (Konzept: Status und Versionierung)? Die KI-Umsetzung sieht das nicht als Hook vor.
* **Erledigt (B-16):** `submitted` setzt `approve` beim Zeigen der Freigabevorlage (wie CMD-11); der Hook unterscheidet den Aufrufer weiterhin nicht.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-02 (Teilfreigaben über `approve`), B-16 (wer `submitted` setzt) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
