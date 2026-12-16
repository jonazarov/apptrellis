---
status: approved
version: 1.1.0
date: 2026-12-16
---

# TOL-10 – `check_docs.py`: Formprüfung der Dokumente

Ziel in `plugin/`: `tools/check_docs.py`

## Zweck

Prüft die Form der Projektdokumente gegen die Dokumentkonventionen. Fachexperten und Koordinator müssen die Konventionen dafür nicht vollständig lesen: Die Kurzfassung steht in `rules/agent-contract.md`, Abweichungen meldet das Werkzeug.

## Quellen

* KI-Umsetzung: 5 (Kopf und Versionen: Markdown-Dokumente mit Version und Datum; Freigabestand je Phasenschritt; IDs; Prüfbericht), 3.2 („Eine Stelle je Angabe“), 3.1 (nur Standardbibliothek).
* TPL-02 (Dokumentkonventionen), RUL-04 (Benennung der Prüfberichte), TOL-02 (Kopf lesen), TOL-11 (Freigabestand).

## Auslöser und Voraussetzungen

* **Auslöser:** Fachexperten mit Shell vor dem Rückbericht (`rules/agent-contract.md`); der Koordinator nach dem Rückbericht eines Fachexperten, der Dokumente geschrieben hat (`rules/delegation.md`).
* **Voraussetzungen:** Python ab 3.10, nur Standardbibliothek. Das Werkzeug schreibt nie.

## Eingaben

Markdown-Dateien unter `docs/`; `docs/00-project/approvals.yaml` (Dateien vorgelegter und freigegebener Schritte). Aufruf:

```
python check_docs.py [<Datei oder Ordner> ...] [--root <Projektordner>]
```

Ohne Pfad: alle Markdown-Dateien unter `docs/`. Ordner werden rekursiv durchsucht.

## Ablauf

Je Dokument (Inhalte in Codeblöcken zählen nicht):

| Code | Befund, wenn |
|---|---|
| `HEAD` | der Kopf fehlt |
| `STATUS` | `status` vorhanden, aber nicht `draft`, `submitted`, `approved` ist (`status` ist optional) |
| `VERSION` | `version` fehlt oder nicht die Form `x.y.z` hat |
| `DATE` | `date` fehlt oder nicht die Form `JJJJ-MM-TT` hat |
| `TITLE` | kein Titel (`# …`) vorhanden ist |
| `TOC` | der Abschnitt „Inhalt“ fehlt |
| `CHANGELOG` | der letzte Abschnitt nicht das Änderungsprotokoll ist |
| `CHANGELOG_VERSION` | das Änderungsprotokoll keine Zeile für die Version im Kopf hat |
| `PLACEHOLDER` | ein vorgelegtes oder freigegebenes Dokument offene Platzhalter `{{…}}` enthält |
| `COMMENT` | ein vorgelegtes oder freigegebenes Dokument Kommentare der Vorlage (`<!-- … -->`) enthält |
| `ID_DUPLICATE` | in Tabellen mit erster Spalte `ID` eine ID (`REQ`, `DEC`, `OQ`, `RD`, `EXC`, `CHG`, `LRN`) mehrfach vergeben ist |
| `ID_FORMAT` | eine solche ID nicht die Form `XX-001` hat (z.B. `REQ1`, `req-1`) |
| `REVIEW_NAME` | eine Datei unter `docs/03-review/` nicht `<JJJJ-MM-TT>-<art>[-<gegenstand>].md` heißt (Arten nach RUL-04; ausgenommen `maturity-decision.md`) |

Vorgelegt oder freigegeben ist ein Dokument, wenn es in einem Eintrag von `approvals.yaml` steht (gleich welcher Stand) oder im Kopf noch `status: submitted` bzw. `approved` trägt (Legacy). Offene Platzhalter in anderen Dokumenten sind ein `HINWEIS`, kein Befund.

## Ergebnisse

* Je Befund eine Zeile `<Pfad>: <Code> <Meldung>`; letzte Zeile: Zahl der Dokumente, Befunde und Hinweise.
* **Exitcodes:** 0 keine Befunde (Hinweise zählen nicht), 1 mindestens ein Befund, 2 Aufruffehler (Pfad nicht gefunden, `approvals.yaml` nicht lesbar).

## Regeln und Grenzen

* Geprüft wird nur die Form, nie der Inhalt; das Werkzeug ersetzt keine Prüfung nach RUL-04.
* Mockups (HTML) und Dateien unter `config/` prüft es nicht; sie tragen weder Status noch Version und brauchen keinen Kopfkommentar.
* Ob Versionen richtig erhöht wurden, erkennt es nicht (kein Vergleich mit dem vorigen Stand).

## Abnahme

Unit-Tests `tests/tools/test_check_docs.py`:

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | Dokument nach den Konventionen | kein Befund, Exitcode 0 |
| 2 | Kopf fehlt; Status, Version, Datum ungültig | `HEAD` bzw. `STATUS`, `VERSION`, `DATE` |
| 2a | Kopf ohne `status`; ohne `version` | kein Befund; `VERSION` |
| 3 | Titel, Inhaltsverzeichnis, Änderungsprotokoll fehlen | `TITLE`, `TOC`, `CHANGELOG` |
| 4 | Änderungsprotokoll ohne Zeile der aktuellen Version | `CHANGELOG_VERSION` |
| 5 | Platzhalter bei `draft` und bei `approved` | `HINWEIS` (Exitcode 0) bzw. `PLACEHOLDER` (Exitcode 1) |
| 5a | Platzhalter in einem Dokument ohne Kopfstatus, das in `approvals.yaml` steht | `PLACEHOLDER` |
| 6 | Platzhalter und Überschriften nur im Codeblock | kein Befund |
| 7 | Doppelte ID, ID in falscher Form | `ID_DUPLICATE`, `ID_FORMAT` |
| 8 | Prüfbericht mit gültigem und ungültigem Dateinamen, `maturity-decision.md` | nur der ungültige: `REVIEW_NAME` |
| 9 | Aufruf ohne Pfad, mit Ordner, mit fehlendem Pfad | alle Dokumente unter `docs/`; Exitcode 2 bei fehlendem Pfad |

## Annahmen und offene Punkte

* **Annahme:** Der Abschnitt des Inhaltsverzeichnisses heißt „Inhalt“ (so in allen Vorlagen).
* **Offen:** Ein Hook, der die Prüfung beim Schreiben unter `docs/` selbst auslöst, ist nicht vorgesehen; die Prüfung hängt am Aufruf durch Fachexperten und Koordinator.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt (Token-Sparsamkeit Stufe 2) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-16 | W-17: `status` im Kopf optional; vorgelegt oder freigegeben nach `approvals.yaml` (TOL-11); Mockups und `config/` ohne Kopfkommentar; freigegeben durch den Projektleiter |
