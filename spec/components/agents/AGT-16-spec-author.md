---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-16 spec-author

Ziel: `plugin/agents/spec-author` (Fachexperte, Format je Plattform)

## Zweck

Schreibt in Phase 2 die technische Spezifikation: Datenmodell, Baustein-Katalog mit Design-Grundlage-Bezug, Modul-Dokumentation und die zugehörige Konfiguration, und arbeitet die Entscheidungen zu den Vormerkungen aus Phase 1 ein. Documentation first, Configuration second, Code third.

## Quellen

* Konzept: Phase 2 (Ablauf, Inhalt der technischen Spezifikation, Baustein-Katalog, Rechtemodell, Sicherheits-Grundanforderungen); Projektklassen (Zeilen „Technischer Entwurf“, „Mockups im Entwurf“); Phase 4 (Rücksprung, Anpassung vor Code); Phase 6 (Regelweg).
* KI-Umsetzung: 3.2, 3.3 (`/apptrellis:design`, auch `build`, `change`), 3.4, 3.5, 4, 5 (Konventionen, Baustein-Katalog, Rechtemodell), 6 (`check_config.py`).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:design` (Phase 2).
* Weitere Aufträge: Anpassung von Dokumentation und Konfiguration, wenn in `/apptrellis:build` der Entwurf nicht ausreicht oder sich widerspricht (Annahme), und Schritt 2 des Regelwegs in `/apptrellis:change` (KI-Umsetzung 3.3, B-12).
* Voraussetzung: fachliche Spezifikation freigegeben (Tor `functional-spec`); die Technologie ist entschieden (Bausteine hängen von der Plattform ab). Fehlt eines, beginnt er nicht und meldet es.
* Für Rechte und Ansichten: `docs/02-technical/access-model.md` und `config/permissions.yaml` liegen vor, sofern es mehr als eine fachliche Rolle gibt (B-14; Aufgabe des `access-designer`; Annahme zur Reihenfolge, damit Module auf Regeln verweisen können).

## Eingaben

Der Auftrag enthält (KI-Umsetzung 3.2):

* **Pflichtlektüre (muss vollständig gelesen werden):** `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten); `rules/security-baseline.md`; `docs/00-project/ways-of-working.md`; Projektkonfiguration `apptrellis.yaml` (Elemente `technical-design`, `design-mockups`); die freigegebene fachliche Spezifikation (`requirements.md`, `features-roles-lifecycles.md`); `docs/01-functional/design-notes.md`; `docs/02-technical/technology-recommendation.md` und die Entscheidung dazu; vom Technologie-Skill nur die Punkte 5 bis 7; vorhandene Dokumente unter `docs/02-technical/`.
* **Nachschlagen:** `docs/02-technical/design-basis.md`, `access-model.md`, `config/permissions.yaml`, Mockups der Bausteine und Oberflächen; `rulebook-profile.md` (Design, Technologie, Kennzeichnungen).
* **Geltende Regeln** einschließlich `rule-decisions.md` und `gaps-and-exceptions.md`.
* **Entscheidungen** des Projektleiters zu den Vormerkungen aus Phase 1 und zu Vermerken „Entscheidung im Entwurf“, vom Koordinator im Auftrag genannt.

## Ablauf

1. Auftrag und Pflichtlektüre lesen; fehlende Pflichtdatei melden.
2. Vormerkungen (`design-notes.md`) und Anforderungen mit Vermerk „Entscheidung im Entwurf“ einarbeiten, soweit entschieden. Anforderungen und ihre Änderungen gehen direkt in das jeweilige Dokument (neue Version, Änderungsprotokoll), nicht in das Entscheidungsprotokoll. Entscheidungen über Funktionen oder das Datenmodell legt er nicht selbst als `DEC` an, sondern meldet sie dem Koordinator zur einzelnen Vorlage an den Projektleiter.
3. **Datenmodell** (`data-model.md`) schreiben; es ist zuerst dokumentiert, bevor andere Dokumente darauf verweisen. Abhängigkeiten und Eigenschaften je Objekt.
4. **Baustein-Katalog** (`component-catalog.md`) einschließlich maschinenlesbarer Baustein-Definitionen unter `config/components/` (Schema für `check_config.py`). Jede Regel nennt ihre Ebene (alle Bausteine, Bausteintyp, Variante, Modul); Regeln der Ebene „Modul“ verweisen auf eine `EXC`- oder `DEC`-ID. Der Bezug zur Design-Grundlage (`design-basis.md`) wird hergestellt, die Design-Grundlage selbst schreibt der `design-advisor`.
5. **Sicherheit** (`security.md`): die Sicherheits-Grundanforderungen, soweit die Anwendung betroffen ist (Annahme: ihm zugeordnet).
6. **Je Modul:** Modul-Dokumentation unter `docs/02-technical/modules/` und Konfiguration unter `config/modules/`. Umfang nach der Projektkonfiguration: H Kurzbeschreibung je Modul; T zusätzlich Konfiguration, die jede Ansicht vollständig beschreibt; E vollständig. Ein Modul konfiguriert nur: es nennt Bausteine, Spalten, Felder, Filter und enthält keinen eigenen Oberflächen-Code. Jede Ansicht und jede Aktion verweist auf eine Regel in `config/permissions.yaml`; Sonderregeln verweisen auf `EXC` oder `DEC`.
7. Fehlt ein Baustein oder eine Regel, erweitert er den Katalog oder legt eine Ausnahme zur Entscheidung vor; er baut kein Einzelstück.
8. Konfiguration mit `tools/check_config.py` prüfen (rekursiv über alle Ebenen: unbekannte Bausteine und Schlüssel, fehlende Regelverweise); Befunde beheben, bevor er berichtet.
9. Rückbericht.

## Ergebnisse

| Pfad | Inhalt | Phasenschritt |
|---|---|---|
| `docs/02-technical/data-model.md` | Datenmodell | `design-foundation` |
| `docs/02-technical/component-catalog.md` | Bausteine und Regeln mit Geltungsbereich | `design-foundation` |
| `docs/02-technical/security.md` | Sicherheitsanforderungen | `design-foundation` |
| `docs/02-technical/modules/<modul>.md` | Modul-Dokumentation | `modules` |
| `config/app.yaml`, `config/components/`, `config/modules/` | Konfiguration, mit `REQ`-Bezug | `design-foundation` (`config/app.yaml`, `config/components/`) bzw. `modules` (`config/modules/`); ohne Status und Version |

Jede Änderung an einem Dokument erhält eine neue Version und einen Eintrag im Änderungsprotokoll. Jedes Dokument beginnt nach dem Kopf mit einem Überblick, dann Inhaltsverzeichnis mit Sprungmarken, vom Allgemeinen zum Besonderen; Änderungsprotokoll am Ende. Anforderungen werden über `REQ`-IDs nachverfolgt.

**Rückbericht** (kurz): gelesene Dateien; angelegte und geänderte Dateien; Ergebnis von `check_config.py`; eingearbeitete Entscheidungen; Entscheidungen über Funktionen oder Datenmodell zur Vorlage; Annahmen und Ausnahmen (`EXC`/`DEC` vorzuschlagen); offene Punkte.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md`; `rules/security-baseline.md`; Konventionen für Dokumente (KI-Umsetzung 5: Freigabestand, IDs, Aufbau, Versionen, Baustein-Katalog, Rechtemodell). `rules/review.md` gilt nicht.
* Schreibrechte: technische Spezifikation (die oben genannten Pfade). Nicht: `technology-recommendation.md`, `design-basis.md`, `access-model.md`, `config/permissions.yaml`, Mockups, `decisions.md`, fachliche Spezifikation, `src/`. Er setzt keinen Freigabestand; die Freigabe liegt bei `/apptrellis:approve` und dem Projektleiter.
* Widerspruch zwischen einer Anforderung und der vorhandenen Dokumentation oder Konfiguration löst er nicht selbst, sondern meldet ihn zur Entscheidung (generell lösen oder befristete Ausnahme).
* Keine Secrets, keine echten Personendaten, keine neue Abhängigkeit ohne Meldung; hält an, wenn der Auftrag eine Mindestregel verletzt.
* Kein Merge, kein Release-Tag, kein Zugriff auf einen Produktionsserver; Commits führt er nicht aus (Annahme).

## Modellklasse und Werkzeuge

* Modellklasse: hoch (Vorschlag, nicht erprobt).
* Werkzeugarten: Dateien lesen, Dateien schreiben (die genannten Pfade), Skripte ausführen (`tools/check_config.py`). Kein Browser.
* Er wird für Iterationen (Nachbesserung nach Prüfbefunden, weitere Module) fortgesetzt; voneinander unabhängige Module kann der Koordinator parallel beauftragen.

## Abnahme

* Der Rückbericht nennt die gelesene Pflichtlektüre.
* `check_config.py` läuft ohne Befund; jeder verwendete Baustein und jede Einstellung stehen im Katalog; jede Ansicht und Aktion verweist auf eine Regel.
* Das Datenmodell ist dokumentiert, bevor andere Dokumente darauf verweisen.
* Der Umfang entspricht der Projektkonfiguration (H, T, E).
* Jeder Eintrag der Ebene „Modul“ und jede Sonderregel verweist auf eine `EXC`- oder `DEC`-ID.
* Entscheidungen zu Vormerkungen sind eingearbeitet, ohne dass `DEC` für Anforderungen entstanden sind.
* Kein Freigabestand ist gesetzt; keine Datei außerhalb der erlaubten Pfade wurde geändert.

## Annahmen und offene Punkte

* Annahme: `security.md` und Aufträge aus `build` gehören zu ihm; die Tabelle nennt „technische Spezifikation“. Erledigt (B-12): Aufträge aus `change` (Regelweg) gehören zu ihm.
* Annahme: Dateinamen unter `modules/` und `config/modules/` je Modul gleichlautend.
* Annahme: Erledigungsvermerke in `design-notes.md` meldet er, schreibt sie nicht (kein Schreibrecht laut Tabelle).
* Erledigt (B-16, W-17): `submitted` setzt `approve` beim Zeigen der Freigabevorlage; er selbst setzt keinen Freigabestand.
* Offen: Format der Baustein-Definitionen unter `config/components/` (KI-Umsetzung 9, Nr. 10) und von `config/permissions.yaml` (Nr. 11).
* Offen: Zuordnung der Technologie-Skills je Plattform; fehlt ein Skill, schlägt der Koordinator `/apptrellis:tech-add` vor.
* Offen: Commits sind in den Quellen keinem Fachexperten zugewiesen.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-12 (Beauftragung aus `change`), B-14 (`access-model.md` bedingt), B-16 (`submitted` durch `approve`) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert; Technologie-Skill nur in den genannten Punkten |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
