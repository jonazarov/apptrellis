---
status: approved
version: 1.1.0
date: 2026-12-16
---

# TPL-02 Dokumentkonventionen

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Geltung](#3-geltung)
4. [Konventionen](#4-konventionen)
5. [Gerippe jedes Dokuments](#5-gerippe-jedes-dokuments)
6. [Abnahme](#6-abnahme)
7. [Annahmen und offene Punkte](#7-annahmen-und-offene-punkte)
8. [Änderungsprotokoll](#8-änderungsprotokoll)

## 1. Zweck

Gemeinsame Regeln für alle Projektdokumente: Kopf, Status, Version, Überblick, Inhaltsverzeichnis, Änderungsprotokoll, IDs. Jede Dokumentvorlage (TPL-03 bis TPL-10) verweist darauf und wiederholt sie nicht. Ziel in `plugin/`: `templates/document-conventions.md` (zur Pflichtlektüre jedes Auftrags, der ein Dokument schreibt) und Gerippe `templates/document-skeleton.md`.

## 2. Quellen

Konzept: Freigabestand und Versionierung; Phasenüberblick (Versions-Nomenklatur); Nachverfolgbarkeit; Entscheidungsprotokoll und offene Fragen. KI-Umsetzung 5 (Konventionen).

## 3. Geltung

Alle Dokumente unter `docs/` (einschließlich `docs/04-release/`), auch Prüfberichte und Prüflisten. Ausnahmen: Mockups (HTML) und Dateien unter `config/` tragen weder Status noch Version (siehe TPL-06 „Mockups“).

## 4. Konventionen

### 4.1 Kopf

Jedes Dokument beginnt mit einem Kopf (YAML-Frontmatter):

```
---
version: x.y.z
date: JJJJ-MM-TT
---
```

* Einen Status trägt der Kopf nicht. Freigegeben wird je Phasenschritt; der Freigabestand steht in `docs/00-project/approvals.yaml` (offen, `submitted` = vorgelegt, `approved` = freigegeben; „geändert“, wenn eine Datei des Schritts seit der Freigabe abweicht; Konzept: „Freigabestand und Versionierung“). Die Statuswerte stehen in der Datei englisch, im Text deutsch (B-17).
* Nur `/apptrellis:approve` setzt `submitted` (beim Zeigen der Freigabevorlage, B-16) und `approved`, Letzteres nur nach ausdrücklicher Zustimmung des Projektleiters. Die Datei schreibt nur `tools/approval.py` (TOL-11), nie von Hand; Fachexperten setzen keinen Freigabestand (Hook, KI-Umsetzung 6). Bei Mockups nennt der Koordinator die Dateien oder Muster (B-02).
* Fachexperten setzen nur auf freigegebenen Ständen auf; Entwürfe behandeln sie als solche (Mindestregel 2).
* Dokumente außerhalb der Phasenschritte (Register unter `docs/00-project/`, Notizen, Prüfberichte, `docs/04-release/`) haben keinen Freigabestand.
* Bestehende Projekte: Ein `status` im Kopf gilt weiter, solange der Schritt keinen Eintrag in `approvals.yaml` hat; er wird nicht mehr gesetzt und beim Bearbeiten des Dokuments entfernt.
* Annahme: `date` ist das Datum der letzten Änderung.

### 4.2 Version x.y.z

Nach Konzept, Phasenüberblick:

* Jeder neue Durchlauf innerhalb der Phasen 1 bis 4 erhöht `y`; Änderungen innerhalb einer Phase erhöhen `z`.
* Nach dem Erreichen von Phase 5 führen neue Anforderungen und Changes zu einem höheren `x`; `y` beginnt bei 0, `z` bei 1.
* Jede Änderung an einem freigegebenen Dokument erzeugt eine neue Version mit Eintrag im Änderungsprotokoll; der Phasenschritt gilt damit als geändert und wird erneut zur Freigabe vorgelegt.
* Annahme: Ein neu angelegtes Dokument beginnt mit `0.1.0`; die Quellen nennen keine Startversion. Annahme: `z` wird ohne Durchlaufwechsel bei jeder inhaltlichen Änderung erhöht; reine Schreibweisen- und Verweiskorrekturen erhöhen `z` ebenfalls (Änderungsprotokoll erforderlich).
* Die Versionen verschiedener Dokumente sind unabhängig; der Release-Tag `vX.Y.Z` kennzeichnet den veröffentlichten Stand der Anwendung (Konzept, Phase 5).

### 4.3 Aufbau

1. Kopf.
2. Titel (`# …`).
3. **Überblick** in wenigen Sätzen (Zweck, Gegenstand, Stand), damit das Dokument ohne Einzelheiten überblickt werden kann. Annahme: Der Überblick steht vor dem Inhaltsverzeichnis, wenn er höchstens drei Sätze hat; sonst als Abschnitt 1.
4. **Inhaltsverzeichnis** mit Sprungmarken (nummerierte Liste mit Links auf die Überschriften).
5. Inhalt vom Allgemeinen zum Besonderen; an den Gabelungen kann der Projektleiter gezielt vertiefen oder Stichproben nehmen.
6. **Änderungsprotokoll am Ende** (Tabelle: Version, Datum, Änderung). Keine Änderungsübersichten am Anfang (sie verdrängen den Inhalt).

### 4.4 IDs

| Art | ID | Geführt in |
|---|---|---|
| Anforderung | `REQ-001` | `requirements.md` |
| Entscheidung | `DEC-001` | `decisions.md` |
| Offene Frage | `OQ-001` | `open-questions.md` |
| Regelentscheidung | `RD-001` | `rule-decisions.md` |
| Ausnahme / Lücke | `EXC-001` | `gaps-and-exceptions.md` |
| Change | `CHG-001` | `changes.md` (B-03) |
| Erkenntnis zur Arbeitsweise | `LRN-001` | `ways-of-working.md` |

* IDs werden fortlaufend vergeben, nie wiederverwendet; ein entfallener Eintrag bleibt als „entfallen“ stehen.
* Spezifikation, Konfiguration, Code und Tests nennen die zugehörige `REQ`-ID (Nachverfolgbarkeit).
* Annahme: Features erhalten in `features-roles-lifecycles.md` Kurz-IDs `K-n` (Kern) und `U-n` (unterstützend); sie gelten nur in diesem Dokument (siehe TPL-05).
* Befund-IDs in Prüfberichten gelten nur im Bericht (TPL-07).

### 4.5 Sprache und Stil

Deutsch; Namen von Befehlen, Fachexperten, Dateien und Ordnern englisch. Keine echten Personendaten (Mindestregel 7), keine Secrets (Mindestregel 6). Dateipfade relativ zum Projektverzeichnis.

## 5. Gerippe jedes Dokuments

Pflicht: Kopf, Titel, Überblick, Inhaltsverzeichnis, mindestens ein Inhaltsabschnitt, Änderungsprotokoll mit Eintrag für die aktuelle Version. Kann: Verweisliste auf Quellen und zugehörige Dokumente (Annahme: als erster Abschnitt „Grundlage“ bei abgeleiteten Dokumenten).

## 6. Abnahme

* Jedes Dokument hat einen gültigen Kopf (Version `x.y.z`, Datum), ohne `status` (Ausnahme: bestehende Projekte bis zur Übernahme in `approvals.yaml`).
* Änderungsprotokoll steht am Ende und enthält die Kopf-Version.
* Inhaltsverzeichnis stimmt mit den Überschriften überein, Sprungmarken funktionieren.
* Kein Phasenschritt hat den Stand `approved` ohne Freigabevermerk im Gespräch/Commit (Git: jede Freigabe ein eigener Commit, KI-Umsetzung 5).
* IDs sind eindeutig und fortlaufend.

## 7. Annahmen und offene Punkte

* Annahmen siehe 4.1 bis 4.4. Erledigt (B-03): Changes (`CHG`) werden in `docs/00-project/changes.md` geführt (TPL-03).
* Widerspruch: keiner. Das Konzept nennt Status in Worten, die KI-Umsetzung die Kennungen; hier abgebildet in 4.1 (Erledigt, B-17: englisch in `approvals.yaml`, deutsch im Text).
* Beim Bau festgelegt (3f): Das Gerippe eines Dokuments steht als Abschnitt in `templates/document-conventions.md`, nicht als eigene Datei `document-skeleton.md` (Zuordnung in `traceability.md`).

## 8. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-07 (`docs/04-release/`, TPL-10), B-02 (Teilfreigabe), B-03 (`changes.md`), B-16 (`approve` setzt `submitted`), B-17 (Statuswerte) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Festlegungen beim Bau (3f) |
| 1.1.0 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
