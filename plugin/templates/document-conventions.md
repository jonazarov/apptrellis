# Dokumentkonventionen

Gemeinsame Regeln für alle Projektdokumente unter `docs/` (einschließlich `docs/04-release/`), auch Prüfberichte und Prüflisten. Jede Dokumentvorlage verweist hierher und wiederholt sie nicht. Pflichtlektüre jedes Auftrags, der ein Dokument schreibt. Das Gerippe jedes Dokuments steht in Abschnitt 6.

Ausnahmen: Mockups (HTML) und Dateien unter `config/` tragen weder Status noch Version.

## Inhalt

1. [Kopf](#1-kopf)
2. [Version x.y.z](#2-version-xyz)
3. [Aufbau](#3-aufbau)
4. [IDs](#4-ids)
5. [Sprache und Stil](#5-sprache-und-stil)
6. [Gerippe jedes Dokuments](#6-gerippe-jedes-dokuments)
7. [Platzhalter in Vorlagen](#7-platzhalter-in-vorlagen)

## 1. Kopf

Jedes Dokument beginnt mit einem Kopf (YAML-Frontmatter):

```
---
version: x.y.z
date: JJJJ-MM-TT
---
```

* Einen Status trägt der Kopf nicht. Freigegeben wird je Phasenschritt; der Freigabestand steht in `docs/00-project/approvals.yaml` (offen, `submitted` = vorgelegt, `approved` = freigegeben; „geändert“, wenn eine Datei des Schritts seit der Freigabe abweicht).
* Nur `/apptrellis:approve` setzt `submitted` (beim Zeigen der Freigabevorlage) und `approved`, Letzteres nur nach ausdrücklicher Zustimmung des Projektleiters. Die Datei schreibt nur `tools/approval.py`, nie von Hand; Fachexperten setzen keinen Freigabestand.
* Fachexperten setzen nur auf freigegebenen Ständen auf; Entwürfe behandeln sie als solche.
* Dokumente außerhalb der Phasenschritte (Register unter `docs/00-project/`, Notizen, Prüfberichte, `docs/04-release/`) haben keinen Freigabestand.
* Bestehende Projekte: Ein `status` im Kopf gilt weiter, solange der Schritt keinen Eintrag in `approvals.yaml` hat; er wird nicht mehr gesetzt und beim Bearbeiten des Dokuments entfernt.
* `date` ist das Datum der letzten Änderung.

## 2. Version x.y.z

* Jeder neue Durchlauf innerhalb der Phasen 1 bis 4 erhöht `y`; Änderungen innerhalb einer Phase erhöhen `z`.
* Nach dem Erreichen von Phase 5 führen neue Anforderungen und Changes zu einem höheren `x`; `y` beginnt bei 0, `z` bei 1.
* Jede Änderung an einem freigegebenen Dokument erzeugt eine neue Version mit Eintrag im Änderungsprotokoll; der Phasenschritt gilt damit als geändert und wird erneut zur Freigabe vorgelegt.
* Ein neu angelegtes Dokument beginnt mit `0.1.0`. `z` wird ohne Durchlaufwechsel bei jeder inhaltlichen Änderung erhöht; reine Schreibweisen- und Verweiskorrekturen erhöhen `z` ebenfalls (Änderungsprotokoll erforderlich).
* Die Versionen verschiedener Dokumente sind unabhängig; der Release-Tag `vX.Y.Z` kennzeichnet den veröffentlichten Stand der Anwendung.

## 3. Aufbau

1. Kopf.
2. Titel (`# …`).
3. **Überblick** in wenigen Sätzen (Zweck, Gegenstand, Stand), damit das Dokument ohne Einzelheiten überblickt werden kann. Der Überblick steht vor dem Inhaltsverzeichnis, wenn er höchstens drei Sätze hat; sonst als Abschnitt 1.
4. **Inhaltsverzeichnis** mit Sprungmarken (nummerierte Liste mit Links auf die Überschriften).
5. Inhalt vom Allgemeinen zum Besonderen; an den Gabelungen kann der Projektleiter gezielt vertiefen oder Stichproben nehmen.
6. **Änderungsprotokoll am Ende** (Tabelle: Version, Datum, Änderung). Keine Änderungsübersichten am Anfang.

## 4. IDs

| Art | ID | Geführt in |
|---|---|---|
| Anforderung | `REQ-001` | `requirements.md` |
| Entscheidung | `DEC-001` | `decisions.md` |
| Offene Frage | `OQ-001` | `open-questions.md` |
| Regelentscheidung | `RD-001` | `rule-decisions.md` |
| Ausnahme / Lücke | `EXC-001` | `gaps-and-exceptions.md` |
| Change | `CHG-001` | `changes.md` |
| Erkenntnis zur Arbeitsweise | `LRN-001` | `ways-of-working.md` |

* IDs werden fortlaufend vergeben, nie wiederverwendet; ein entfallener Eintrag bleibt als „entfallen“ stehen.
* Spezifikation, Konfiguration, Code und Tests nennen die zugehörige `REQ`-ID (Nachverfolgbarkeit).
* Features erhalten in `features-roles-lifecycles.md` Kurz-IDs `K-n` (Kern) und `U-n` (unterstützend); sie gelten nur in diesem Dokument.
* Befund-IDs in Prüfberichten (`W-n`, `H-n`) gelten nur im Bericht.

## 5. Sprache und Stil

Deutsch; Namen von Befehlen, Fachexperten, Dateien und Ordnern englisch. Keine echten Personendaten, keine Secrets. Dateipfade relativ zum Projektverzeichnis.

## 6. Gerippe jedes Dokuments

Pflicht: Kopf, Titel, Überblick, Inhaltsverzeichnis, mindestens ein Inhaltsabschnitt, Änderungsprotokoll mit Eintrag für die aktuelle Version. Kann: Verweisliste auf Quellen und zugehörige Dokumente (bei abgeleiteten Dokumenten als erster Abschnitt „Grundlage“).

Gerippe (Vorlage für ein neues Dokument ohne eigene Vorlage):

```
---
version: 0.1.0
date: {{DATE}}
---

# {{TITLE}}

{{OVERVIEW}}

## Inhalt

1. [{{SECTION_1}}](#1-{{SECTION_1_ANCHOR}})
2. [Änderungsprotokoll](#2-änderungsprotokoll)

## 1. {{SECTION_1}}

{{CONTENT}}

## 2. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |
```

## 7. Platzhalter in Vorlagen

Vorlagen kennzeichnen auszufüllende Stellen als `{{NAME}}` (Großbuchstaben, Unterstrich). Beim Anlegen eines Dokuments aus einer Vorlage werden alle Platzhalter ersetzt; kein Dokument mit offenem Platzhalter geht zur Freigabe.

| Platzhalter | Bedeutung |
|---|---|
| `{{PROJECT_NAME}}` | Name der Anwendung |
| `{{PURPOSE}}` | Zweck der Anwendung in einem Satz |
| `{{DATE}}` | Datum der Anlage oder letzten Änderung, `JJJJ-MM-TT` |
| `{{OVERVIEW}}` | Überblick des Dokuments in wenigen Sätzen |
| `{{…}}` (weitere) | Platzhalter mit sprechendem Namen für einzelne Angaben (z.B. `{{HOST}}`, `{{REQ_ID}}`); die Vorlage nennt, was einzusetzen ist |

HTML-Kommentare `<!-- … -->` in Vorlagen sind Hinweise zum Ausfüllen und werden beim Anlegen entfernt.
