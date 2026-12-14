---
status: approved
version: 1.0.1
date: 2026-12-14
---

# PKG-02 – Marketplace-Katalog (Claude Code)

Gilt nur für die Plattform Claude Code.

## Zweck

Macht das Repo `jonazarov/apptrellis` zu einem Marketplace, aus dem Claude Code das Plugin `apptrellis` installiert. Der Marketplace-Name ist `apptrellis` (A-10, DEC-006); die Repo-Vorlage verwendet ihn.

## Quellen

* KI-Umsetzung: 3.1 (`.claude-plugin/marketplace.json`: „Katalog für Claude Code, verweist auf ./plugin“); 8 (Marketplace; Eintrag im Projekt: `extraKnownMarketplaces`, `enabledPlugins`; Installation je Klon `claude plugin install apptrellis@apptrellis --scope project`); 9 Nr. 9 (Marketplace-Name, erledigt); `spec/decisions.md` DEC-006; `spec/evolution.md` W-14; DEC-001.

## Auslöser und Voraussetzungen

* **Auslöser:** Bau des Plugin-Repos; Änderung der Plugin-Liste; Änderung des Marketplace-Namens (nach dem ersten Release nur mit Hauptversion, siehe Regeln).
* **Voraussetzungen:** Das Repo ist öffentlich; `plugin/` mit Manifest (PKG-01) existiert.

## Eingaben

* Ziel: `.claude-plugin/marketplace.json` im Wurzelordner des Repos (nicht in `plugin/`).
* Namen: Marketplace-Name `apptrellis`, Plugin-Name `apptrellis`, Quelle `./plugin`.

## Ablauf

1. Datei `.claude-plugin/marketplace.json` anlegen mit:

   | Feld | Inhalt |
   |---|---|
   | `name` | Marketplace-Name: `apptrellis` (DEC-006) |
   | `owner` | Name des GitHub-Nutzers `jonazarov` |
   | `metadata.description` | ein Satz zum Marketplace (ohne ihn warnt `claude plugin validate`) |
   | `plugins` | eine Liste mit genau einem Eintrag: `name: apptrellis`, `source: ./plugin`, `description` (wie im Manifest) |

2. Der Eintrag trägt keine `version`; die Version steht ausschließlich in `plugin/.claude-plugin/plugin.json` (PKG-01), damit es keine zwei Quellen gibt. Falls die Plattform einen Versionseintrag im Katalog verlangt, muss er dem Manifest gleichen; der Abgleich (PKG-03) prüft das.
3. Der Name wird in der Repo-Vorlage (`.claude/settings.json`) an zwei Stellen verwendet: als Schlüssel in `extraKnownMarketplaces` (mit Quelle GitHub-Repo `jonazarov/apptrellis`) und im Schlüssel `apptrellis@apptrellis` in `enabledPlugins`. `autoUpdate: true` setzt die Repo-Vorlage in der Registrierung des Marketplace (siehe PKG-01).
4. Installationsbefehl, der in Dokumentation und Setup genannt wird: `claude plugin install apptrellis@apptrellis --scope project` (je Klon einmal). Die Repo-Vorlage installiert nicht selbst (KI-Umsetzung 8).
5. Offener Punkt 9 (KI-Umsetzung) ist geschlossen; W-14 ist mit der Entscheidung erledigt; die Repo-Vorlage (TPL-01) verwendet den Namen.

## Ergebnisse

* `.claude-plugin/marketplace.json` im Wurzelordner, gültiges JSON (UTF-8 ohne BOM).
* Marketplace-Name `apptrellis`, dokumentiert in `spec/decisions.md` (DEC-006) und in der Repo-Vorlage.

## Regeln und Grenzen

* Der Marketplace enthält nur dieses Plugin. Ein Regelwerk-Plugin liegt in einem anderen Marketplace und wird daneben installiert (KI-Umsetzung 3.7; offener Punkt 4: Zusammenspiel nicht erprobt).
* **Der Name ist dauerhaft:** Er steht in den Einstellungen jedes Projekts. Eine Umbenennung nach dem ersten Release macht für alle bestehenden Projekte Nacharbeit nötig (PKG-04: Hauptversion, Eintrag in `plugin/CHANGELOG.md`).
* Der Name darf nicht mit reservierten Namen der Plattform kollidieren (Annahme zu den Namensregeln von Claude Code; vor dem Bau prüfen). Der Name „AppTrellis“ ist nicht auf Marken und Domains geprüft (KI-Umsetzung 9 Nr. 8, W-06): vor externer Verwendung klären.
* Keine Geheimnisse, keine Organisationsnamen im Katalog.

## Wortlaut

Zwingend ist die Struktur; Werte wie oben:

```json
{
  "name": "apptrellis",
  "owner": { "name": "jonazarov" },
  "plugins": [
    {
      "name": "apptrellis",
      "source": "./plugin",
      "description": "<ein Satz>"
    }
  ]
}
```

## Abnahme

| Nr. | Prüfung | Erwartung |
|---|---|---|
| 1 | Datei ist gültiges JSON und enthält `name`, `owner`, `plugins` | ja |
| 2 | Genau ein Eintrag in `plugins`; `name` ist `apptrellis`; `source` ist `./plugin` | ja |
| 3 | `source` löst im Repo auf einen Ordner mit `.claude-plugin/plugin.json` auf | ja (PKG-03) |
| 4 | Der Name stimmt mit `extraKnownMarketplaces` und `enabledPlugins` der Repo-Vorlage überein | ja (Abgleich der Vorlage) |
| 5 | Marketplace aus einem lokalen Klon hinzufügen (`/plugin marketplace add <Pfad>`) und das Plugin installieren | gelingt; Befehle `/apptrellis:…` stehen zur Verfügung |
| 6 | Marketplace-Eintrag trägt keine abweichende `version` | ja |
| 7 | Katalog liegt im Wurzelordner, nicht in `plugin/` | ja (die Installation kopiert nur `plugin/`) |
| 8 | Installationsbefehl aus Ablauf Ziffer 4 funktioniert in einem frischen Klon | ja |

## Annahmen und offene Punkte

* **Erledigt (A-10):** Marketplace-Name `apptrellis` (DEC-006, 2026-12-14). Begründung: stabil, ein Plugin je Repo. Verworfen: `apptrellis-marketplace`, `jonazarov-apptrellis`.
* **Annahme:** Feldnamen des Katalogs (`name`, `owner`, `plugins`, `source`) nach dem Katalogformat von Claude Code; vor dem Bau an der offiziellen Dokumentation zu bestätigen.
* **Offen:** Ob `autoUpdate` je Marketplace-Registrierung im Projekt oder nur je Nutzer eingestellt werden kann (siehe PKG-01).

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-10 (Marketplace-Name `apptrellis`, DEC-006), B-04 (`plugin/CHANGELOG.md`) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Marketplace-Beschreibung |
