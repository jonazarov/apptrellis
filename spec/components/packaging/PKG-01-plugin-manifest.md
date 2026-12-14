---
status: approved
version: 1.1.0
date: 2026-12-14
---

# PKG-01 – Manifest des Plugins (Claude Code)

Gilt nur für die Plattform Claude Code. Das Manifest für Codex (`.codex-plugin/plugin.json`) folgt mit dem Adapter für Codex (KI-Umsetzung 3.9, 9 Nr. 14) und bekommt eine eigene Spezifikation.

## Zweck

Beschreibt das Plugin `apptrellis` für Claude Code: Name, Version und Metadaten. Die Version in dieser Datei steuert die Aktualisierung bei den Projekten.

## Quellen

* KI-Umsetzung: 3.1 (Aufbau: `plugin/.claude-plugin/plugin.json` „Name, Version (Adapter Claude Code)“); 3.9 (Manifest je Plattform); 8 (Aktualisierung: `autoUpdate: true` setzen und bei jeder Änderung die `version` in `plugin.json` erhöhen); 1 (Plugin `apptrellis`); 4 (Repo-Vorlage setzt Plugin-Eintrag).
* Entscheidung DEC-001 (`spec/decisions.md`): Plugin in `plugin/`, Marketplace-Katalog im Wurzelordner.

## Auslöser und Voraussetzungen

* **Auslöser:** Bau des Plugins; jede Änderung unter `plugin/` (Versionserhöhung, siehe PKG-04).
* **Voraussetzungen:** Marketplace-Katalog (PKG-02) verweist auf `./plugin`; Ordnerstruktur nach KI-Umsetzung 3.1.

## Eingaben

* Ziel: `plugin/.claude-plugin/plugin.json`.
* Version aus PKG-04, Metadaten aus Repo (Name des Repos, Lizenz, Beschreibung). Das Änderungsprotokoll liegt in `plugin/CHANGELOG.md` (B-04).

## Ablauf

1. Datei `plugin/.claude-plugin/plugin.json` anlegen mit diesen Feldern (Annahme für Feldnamen: Schema des Plugin-Manifests von Claude Code; vor dem Bau gegen die offizielle Dokumentation prüfen):

   | Feld | Inhalt |
   |---|---|
   | `name` | `apptrellis` (bestimmt den Namensraum der Befehle: `/apptrellis:<befehl>`) |
   | `version` | aktuelle Version nach PKG-04 (zunächst `0.1.0`) |
   | `description` | ein Satz: KI-gestützte Anwendungsentwicklung von der Idee bis zum Betrieb, Documentation first |
   | `author` | Name des GitHub-Nutzers `jonazarov` (Repo-Eigentümer, laut KI-Umsetzung 3.1) |
   | `repository` | `https://github.com/jonazarov/apptrellis` |
   | `license` | `MIT` (laut Datei `LICENSE`) |
   | `keywords` | wenige Schlagwörter (z.B. `documentation-first`, `requirements`, `workflow`) |

2. Fachexperten, Befehle und Hooks werden **nicht** im Manifest aufgezählt: Die Plattform findet `agents/`, `skills/` und `hooks/hooks.json` an ihren Standardorten (Annahme; sonst Felder `agents`, `skills`, `hooks` ergänzen).
3. Das Manifest enthält keine Pfade außerhalb von `plugin/` (die Installation kopiert nur diesen Ordner; DEC-001).
4. Die Version wird bei jeder Änderung unter `plugin/` erhöht (PKG-04). Der Abgleich (PKG-03) prüft das.

## Ergebnisse

* `plugin/.claude-plugin/plugin.json`, gültiges JSON (UTF-8 ohne BOM). JSON erlaubt keinen Kommentar; der Verweis auf diese Spezifikation steht deshalb nur in `spec/traceability.md` (PKG-03).

## Regeln und Grenzen

* **Aktualisierung (KI-Umsetzung 8):** Claude Code aktualisiert ein Plugin nur, wenn sich die `version` ändert. Ohne Erhöhung erreicht eine Änderung die Projekte nicht. `autoUpdate: true` ist eine Einstellung der Marketplace-Registrierung des Projekts (Repo-Vorlage, `.claude/settings.json`, PKG-02), nicht des Plugin-Manifests (Annahme; offen, siehe unten). Das Manifest enthält deshalb kein `autoUpdate`.
* **Eine Version:** Version steht nur hier; der Marketplace-Eintrag trägt keine eigene Version (PKG-02), damit beide nicht auseinanderlaufen.
* Das Manifest enthält keine Geheimnisse oder Projektdaten.
* Nicht Teil dieser Spezifikation: Inhalt der Befehle, Fachexperten, Hooks.

## Wortlaut

Zwingend ist die Struktur; die Werte stammen aus der Tabelle (Version Beispiel):

```json
{
  "name": "apptrellis",
  "version": "0.1.0",
  "description": "<ein Satz>",
  "author": { "name": "jonazarov" },
  "repository": "https://github.com/jonazarov/apptrellis",
  "license": "MIT",
  "keywords": ["documentation-first"]
}
```

## Abnahme

| Nr. | Prüfung | Erwartung |
|---|---|---|
| 1 | Datei ist gültiges JSON, enthält `name` und `version` | ja |
| 2 | `name` ist `apptrellis` | ja |
| 3 | `version` entspricht SemVer `x.y.z` und dem obersten Eintrag in `plugin/CHANGELOG.md` | ja (PKG-03, PKG-04) |
| 4 | Änderung unter `plugin/` gegenüber dem letzten Release-Tag ohne Versionserhöhung | Abgleich meldet Befund |
| 5 | Plugin wird mit `claude plugin validate` (oder gleichwertiger Prüfung der Plattform) geprüft | ohne Fehler (Annahme: Prüfbefehl vorhanden, vor dem Bau bestätigen) |
| 6 | Installation aus einer lokalen Kopie des Marketplace: `/apptrellis:status` ist als Befehl auffindbar | ja |
| 7 | Manifest enthält kein `autoUpdate` und keine Pfade außerhalb von `plugin/` | ja |
| 8 | `description`, `author`, `repository` und `license` enthalten keine Personendaten außer dem öffentlichen GitHub-Nutzernamen | ja |

## Annahmen und offene Punkte

* **Annahme:** Feldnamen und Standardorte nach dem Manifest-Format von Claude Code; vor dem Bau an der offiziellen Dokumentation zu bestätigen (KI-Umsetzung 10 Quellen).
* **Annahme:** Startversion `0.1.0`; `1.0.0` nach dem ersten vollständigen Durchlauf eines Projekts (PKG-04, DEC-002).
* **Offen:** Ort der Einstellung `autoUpdate`. KI-Umsetzung 8 verlangt „`autoUpdate: true` setzen“ ohne den Ort zu nennen; angenommen wird die Marketplace-Registrierung im Projekt. Falls Claude Code die Einstellung nur je Nutzer kennt, ist das als Hinweis in die Dokumentation für Projektleiter aufzunehmen.
* **Offen:** Manifest für Codex (Pfad, Format): KI-Umsetzung 9 Nr. 14.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-04 (`CHANGELOG.md` liegt in `plugin/`); A-10: Marketplace-Name `apptrellis` (PKG-02), keine Änderung am Manifest |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | DEC-002: Bedingung für `1.0.0` |
