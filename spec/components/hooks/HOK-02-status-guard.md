---
status: approved
version: 1.1.0
date: 2026-12-16
---

# HOK-02 – Freigabestand nur durch `approve`

## Zweck

Verhindert, dass der Freigabestand (`docs/00-project/approvals.yaml`) auf einem anderen Weg geändert wird als durch `/apptrellis:approve` über `tools/approval.py`, und dass ein Dokument im Kopf den Status `approved` erhält.

## Quellen

* Konzept: Mindestregel 2; Freigabestand und Versionierung; „Freigabe“, „Freigabestand“ (Begriffe).
* KI-Umsetzung: 5 (Freigabestand: „Die Datei schreibt nur `tools/approval.py`“; Bestehende Projekte: Kopfstatus wird nicht mehr neu gesetzt); 6 (Zeile „Kein Setzen von `approved` durch Fachexperten“); 9 Nr. 1 und 2; `spec/evolution.md` W-17.

## Auslöser und Voraussetzungen

* **Ereignisse:** (a) vor einem Schreibzugriff auf eine Datei; (b) vor einem Shell-Befehl.
* **Voraussetzung:** Projektwurzel mit `apptrellis.yaml`; sonst erlauben.
* **Skript:** `tools/hook_status_guard.py`; nutzt TOL-05 (Ereignis, Befehlszerlegung) und TOL-02 (Kopf lesen). Der freigegebene Weg ist `tools/approval.py` (TOL-11).

## Eingaben

* Ereignis (normiert): Art `write` mit Pfad und, soweit die Plattform sie liefert, neuem Inhalt bzw. Ersetzung (`old_text`, `new_text`); oder Art `shell` mit Befehlstext.
* Bisheriger Inhalt der Zieldatei (falls vorhanden).
* Wurzelordner des Plugins (vom Adapter geliefert), um den freigegebenen Aufruf zu erkennen.

## Ablauf

**Prüflogik, Schreibzugriff**

1. Zielpfad normalisieren (wie HOK-01). Ist er `docs/00-project/approvals.yaml` (unter Windows ohne Beachtung der Groß-/Kleinschreibung): blockieren, gleich welcher Inhalt.
2. Die folgenden Schritte gelten nur für Dateien, die einen Kopf im Sinne von TOL-02 tragen können: Markdown- und YAML-Dateien.
3. Status vorher bestimmen (Datei fehlt: kein Status).
4. Status nachher bestimmen: bei Überschreiben aus dem neuen Inhalt; bei Ersetzung durch Anwenden der Ersetzung auf den bisherigen Inhalt (`replace_all` beachten). Lässt sich das Ergebnis nicht bilden (Datei unlesbar), gilt: Enthält `new_text` bzw. der neue Inhalt eine Zeile `status: approved`, wird der Fall als Statuswechsel behandelt.
5. Ist der Status nachher `approved` und vorher nicht `approved`: blockieren. Das gilt auch für neu angelegte Dateien mit `status: approved`.
6. Sonst erlauben. Insbesondere erlaubt: Kopfstatus entfernen, `draft` oder `submitted` setzen; Inhalt eines Dokuments mit Kopfstatus `approved` ändern, wenn der Status gleich bleibt (die Änderung erkennt der Freigabestand, TOL-11).

**Prüflogik, Shell-Befehl**

1. Befehlstext in Segmente zerlegen (TOL-05; auch verschachtelte `-c`/`-Command`-Zeichenketten).
2. Ist ein Segment der Aufruf von `approval.py` aus dem Plugin (Interpreter `python`, `python3` oder `py`; Skriptpfad löst in den Wurzelordner des Plugins unter `tools/` auf): dieses Segment erlauben.
3. Für alle übrigen Segmente (Segmente einer Pipeline gelten als Einheit):
   * blockieren, wenn das Segment `approvals.yaml` (bzw. `approvals.yml`) nennt und ein Schreibmuster (wie unten), ein Lösch- oder Verschiebemuster enthält: `rm`, `del`, `erase`, `rmdir`, `unlink`, `truncate`, `cp`, `mv`, `copy`, `move`, `rename`, `ln`, `dd`, `rsync`, `install`, `Remove-Item`, `Rename-Item`, `Copy-Item`, `Move-Item`, `Clear-Content`, `New-Item` (samt Kurzformen), `git rm|mv|checkout|restore|reset|stash|clean`;
   * blockieren, wenn das Segment (a) das Wort `approved` und mindestens eines der Wörter `status`, `draft`, `submitted` enthält und (b) ein Schreibmuster enthält: Umleitung (`>`, `>>`), `tee`, `sed -i`, `perl -p`/`-i`, `awk -i inplace`, `Set-Content`, `Add-Content`, `Out-File`, `-replace`, `python`/`node` mit Inline-Code, `cp`/`mv`/`copy`/`move` auf eine Datei unter `docs/`.
4. Sonst erlauben. Lesen, `git add`, `git diff` und `git commit` der Datei bleiben erlaubt.

## Ergebnisse

**Reaktion:** Blockieren mit Begründung: „Der Freigabestand wird nur durch `/apptrellis:approve` gesetzt (tools/approval.py), nach ausdrücklicher Zustimmung des Projektleiters. `status: approved` im Kopf eines Dokuments wird nicht mehr gesetzt.“ Die Begründung nennt Datei und erkannten Zugriff bzw. Wechsel (z.B. `draft` → `approved`). Es wird nichts gemeldet, wenn erlaubt.

## Regeln und Grenzen

**Ausnahmen**

* Der Aufruf von `approval.py` (TOL-11) aus dem Plugin, durch `/apptrellis:approve` (`submit`, `approve`) und `/apptrellis:sync` (`import-legacy`).
* Dateien ohne Kopf mit Statusfeld (außer `approvals.yaml`).

**Grenzen** (KI-Umsetzung 9)

1. Plugin-Hooks gelten für die Sitzung; Subagents ignorieren eigene Hooks (Punkt 1). Der Schutz der Fachexperten besteht deshalb aus zwei Teilen: den Schreibrechten in deren Dateien und diesem Hook in `hooks/hooks.json`.
2. Der Hook kann nicht erkennen, wer `approval.py` aufruft. Dass nur `approve` es mit `approve` aufruft und erst nach Zustimmung des Projektleiters, ist Prozess (Befehlstext), kein technischer Zwang. Verbindlichkeit: hoch gegen versehentliche oder abgekürzte Wege, nicht gegen absichtliche Umgehung. Die Freigabe als eigener Commit (KI-Umsetzung 5) macht Umgehungen nachvollziehbar.
3. Die Erkennung im Shell-Befehl ist eine Heuristik auf Befehlstext (Punkt 3 betrifft Sperrregeln, gilt hier sinngemäß: ob PowerShell-Befehle zuverlässig erfasst werden, ist nicht bestätigt). Verschleierte Befehle (Kodierung, Variablen, Skriptdateien) werden nicht erkannt.
4. Statuswechsel durch Git (`checkout` eines älteren Stands, `revert`) erfasst der Hook nur, wenn der Befehl `approvals.yaml` nennt.
5. Leitet ein Aufruf von `approval.py` aus dem Plugin seine Ausgabe in `approvals.yaml` um, wird das nicht erkannt (das ganze Segment ist erlaubt).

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
| 13 | Shell: `python <Plugin>/tools/approval.py approve design --ref CHG-012`, `… submit surface-mockups --ref CHG-012` | erlauben |
| 14 | Shell: Umleitung, `sed -i`, `rm`, `mv`, `cp`, `git checkout`, `python -c`, `Set-Content`, `Remove-Item`, `bash -c "rm …"` auf `approvals.yaml`; `python ./approval.py … > approvals.yaml` (Skript nicht aus dem Plugin) | blockieren |
| 15 | Shell: `python <Plugin>/tools/approval.py approve design; sed -i 's/draft/approved/' docs/y.md` bzw. `… && rm docs/00-project/approvals.yaml` | blockieren (das zweite Segment) |
| 16 | Shell: `git status`, `grep approved docs/x.md`, `cat`, `git add`, `git diff` auf `approvals.yaml` | erlauben |
| 17 | Projekt ohne `apptrellis.yaml` | erlauben |
| 18 | Schreibzugriff der Plattform (Überschreiben, Ersetzen) auf `docs/00-project/approvals.yaml`, auch in anderer Schreibweise unter Windows | blockieren |

## Annahmen und offene Punkte

* **Weg für `approve` (KI-Umsetzung 5):** Den Freigabestand schreibt nur `approval.py` (TOL-11), das der Hook ausdrücklich zulässt. Das frühere Werkzeug `set_status.py` (TOL-03) entfällt; ein Kopfstatus wird nicht mehr gesetzt.
* **Annahme:** Heuristik für Shell-Befehle wie oben; Wortliste ist Anfangsstand und wird mit Befunden erweitert.
* **Erledigt (W-17):** Eine Änderung nach der Freigabe erkennt der Freigabestand über die Prüfsummen; ein Zurücksetzen des Kopfstatus entfällt.
* **Erledigt (B-16):** `submitted` setzt `approve` beim Zeigen der Freigabevorlage (wie CMD-11); der Hook unterscheidet den Aufrufer weiterhin nicht.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-02 (Teilfreigaben über `approve`), B-16 (wer `submitted` setzt) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-16 | W-17: Schutz von `docs/00-project/approvals.yaml`; erlaubter Weg `approval.py` (TOL-11) statt `set_status.py` (Fälle 13 bis 15, 18); freigegeben durch den Projektleiter |
