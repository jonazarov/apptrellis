---
status: approved
version: 1.2.1
date: 2026-12-16
---

# AGT-12 anonymizer

Ziel: `plugin/agents/anonymizer` (Fachexperte, Format je Plattform)

## Zweck

Macht Daten, und wenn das Regelwerk-Profil das Sehen echter Daten verbietet auch Screenshots, aus `raw/` so anonym, dass nur anonymisierte Fassungen ins Repo gelangen. Bei Daten sieht er ausschließlich die Struktur, nie Werte.

## Quellen

* Konzept: Grundsätze, Mindestregel 7; Phase 1, „Screenshots, Daten und Vorführungen im Gespräch“.
* KI-Umsetzung: 3.1 (Skripte in Python, Zusatzpakete), 3.2, 3.3 (`/apptrellis:anonymize`), 3.4 (Tabelle), 3.7 (Profil, Punkt 6), 6 (Absicherung `raw/`), 7.2 (Anonymisierung).

## Auslöser und Voraussetzungen

* Auftrag des Koordinators aus `/apptrellis:anonymize` (Phase 1, auch später).
* Es liegt mindestens eine Datei in `raw/` (vom Projektleiter dort abgelegt); `raw/` ist von Git ausgeschlossen.
* Python ab 3.10 und die für Bilder und Excel-Dateien nötigen Zusatzpakete sind vorhanden (prüft `/apptrellis:setup`; B-15). Fehlen sie, bearbeitet er die betroffene Datei nicht und meldet das.
* Nicht zuständig: Screenshots im Regelfall (baut der `mockup-builder` als schematisches Mockup nach) und die Vorführung eines Altsystems. Erhält er einen solchen Auftrag, gibt er ihn mit Hinweis zurück.

## Eingaben

Der Auftrag enthält (KI-Umsetzung 3.2):

* **Pflichtlektüre (muss vollständig gelesen werden):** `rules/core-rules.md`, `rules/agent-contract.md` (RUL-06: allgemeine Regeln für Fachexperten); `docs/00-project/ways-of-working.md`; Projektkonfiguration `apptrellis.yaml`; Regelwerk-Profil `docs/00-project/rulebook-profile.md`, soweit vorhanden (Punkt 6: darf das Modell echte Daten sehen?); die Liste der zu bearbeitenden Dateien in `raw/`.
* **Geltende Regeln** einschließlich `docs/00-project/rule-decisions.md` und `docs/00-project/gaps-and-exceptions.md`.
* **Angaben des Projektleiters** über den Koordinator: um welche Art Eingabe es sich handelt, welche Spalten oder Bildbereiche besonders heikel sind.

## Ablauf

1. Auftrag und Pflichtlektüre lesen. Fehlt eine Pflichtdatei oder `raw/`, nicht beginnen, sondern im Rückbericht melden.
2. Eingabeart bestimmen: Daten (CSV, Excel, Datenbankauszug) oder Screenshot im Verbotsfall (Profil verbietet das Sehen echter Daten). Gilt das Verbot nicht, ist ein Screenshot Sache des `mockup-builder`.
3. **Daten:**
   1. Die Struktur wird per Skript ausgelesen (Spaltenköpfe, Datentypen, Zeilenzahl). Die Datei selbst öffnet der Fachexperte nicht und liest keine Werte.
   2. Er legt eine Zuordnung Spalte → Art des Ersatzwerts fest (z.B. Name, Anschrift, Datum, Kennung, Betrag).
   3. Er startet das lokale Skript. Es ersetzt die Werte durch synthetische und erhält die Beziehungen: derselbe Wert erhält überall dasselbe Pseudonym.
   4. Das Ergebnis liegt unter `docs/01-functional/attachments/`; die Pseudonym-Zuordnungstabelle bleibt in `raw/`.
   5. Kontrolle (Annahme): ein Skript prüft, dass die Struktur erhalten ist und kein Originalwert in der Fassung verblieben ist; der Fachexperte sieht nur das Ergebnis dieser Prüfung.
4. **Screenshot im Verbotsfall:** Ein lokales Skript macht den Text im Bild unkenntlich (Texterkennung). Erst das Ergebnis wird dem Fachexperten gezeigt; er prüft, ob der Text unkenntlich ist, und legt es unter `attachments/` ab.
5. Rückbericht.

## Ergebnisse

| Pfad | Inhalt | Status |
|---|---|---|
| `docs/01-functional/attachments/<name>` | anonymisierte Datei oder anonymisiertes Bild | Daten- und Bilddateien tragen keinen Dokumentstatus (Annahme) |
| `docs/01-functional/attachments/` (Begleitdatei, Annahme) | Zuordnung Spalte → Art des Ersatzwerts, nur Struktur | Dokument ohne Freigabestand |
| `raw/` (vom Skript geschrieben, nicht vom Fachexperten) | Pseudonym-Zuordnungstabelle | nie im Repo |

**Rückbericht** (kurz): gelesene Dateien; je Eingabe die Art, die Struktur (Spalten, Typen, Zeilenzahl), der Ergebnispfad und das Ergebnis der Kontrolle; Rückfragen und Annahmen. Nie Werte aus den Originalen.

## Regeln und Grenzen

* Allgemeine Regeln für Fachexperten: `rules/agent-contract.md` (RUL-06): kein Gespräch mit dem Projektleiter, Pflichtlektüre vollständig (fehlende Pflichtdatei melden und nicht weiterarbeiten), Technologie-Skill nur in den genannten Punkten, Schreiben nur laut Auftrag und Schreibrechten (setzt keinen Freigabestand, kein Commit, Merge, Release-Tag oder Produktionszugriff), bei verletzter Mindestregel anhalten, kurzer Rückbericht mit Liste der gelesenen Pflichtdateien. Die folgenden Punkte gelten zusätzlich.
* Geltende Regeldateien: `rules/core-rules.md` (insbesondere Mindestregel 7); Konventionen für Dokumente (KI-Umsetzung 5) für die Begleitdatei. `rules/review.md` und `rules/security-baseline.md` gelten nicht; der Fachexperte prüft nicht im Sinne des Maßstabs der Prüfung.
* Schreibrechte: `docs/01-functional/attachments/` sowie die Pseudonymtabelle in `raw/`, diese nur über das Skript (KI-Umsetzung 3.4, B-10). Er setzt keinen Freigabestand.
* Er liest Daten aus `raw/` nie mit einer Lesefunktion, sondern nur über das lokale Skript, das Struktur und Prüfergebnis ausgibt.
* Spalten mit Passwörtern oder Passwort-Hashes werden nicht übernommen (Annahme, abgeleitet aus der Regel für die Vorführung eines Altsystems).
* Er legt nichts außerhalb von `attachments/` im Repo ab und fügt nichts aus `raw/` zu Git hinzu (der Hook verhindert das zusätzlich; die Verbindlichkeit gesamt ist „Mittel“, KI-Umsetzung 6).
* Kein Merge, kein Release-Tag, kein Zugriff auf einen Produktionsserver. Commits führt er nicht aus (Annahme).

## Modellklasse und Werkzeuge

* Modellklasse: mittel (Vorschlag, nicht erprobt).
* Werkzeugarten: Dateien lesen (nicht die Originale in `raw/`), Dateien schreiben (nur `attachments/`), Skripte ausführen (Python: Strukturauslese, Anonymisierung, Texterkennung). Kein Browser.

## Abnahme

* Der Rückbericht nennt die gelesene Pflichtlektüre.
* Für jede Datei in `raw/` liegt eine Fassung unter `attachments/`, und keine Datei aus `raw/` liegt im Repo.
* In der Fassung sind Beziehungen erhalten (gleicher Ausgangswert, gleiches Pseudonym) und die Struktur ist unverändert.
* Der Rückbericht enthält keine Werte aus den Originalen.
* Bei Verbot des Sehens echter Daten sieht der Fachexperte nur Bilder, die bereits unkenntlich gemacht sind.
* Passwort- und Hash-Spalten sind nicht in der Fassung enthalten.

## Annahmen und offene Punkte

* Annahme: Die Begleitdatei zur Zuordnung liegt in `attachments/`, weil sie nur Struktur enthält und der Fachexperte nur dort schreiben darf; die Pseudonymtabelle schreibt das Skript nach `raw/`. Die Quellen legen den Ort der Zuordnung nicht fest.
* Offen: Ablage der Anonymisierungsskripte. KI-Umsetzung 3.1 und 3.9 führen sie als Werkzeuge des Plugins (`tools/`), die Tabelle 3.4 sagt „baut und startet“. Angenommen: Das Plugin liefert die Grundskripte; was der Fachexperte je Projekt ergänzt, ist noch festzulegen.
* Offen: Freitextspalten können Personendaten enthalten. Angenommen: Sie werden ersetzt oder entfernt; ist das unklar, fragt er über den Koordinator nach.
* Offen: Auswahl und Trefferquote der Texterkennung (KI-Umsetzung 9, Nr. 6).
* Offen: Der Hook sperrt nur das Hinzufügen aus `raw/` zu Git; das Lesen von `raw/` durch einen Agenten ist technisch nicht gesperrt (Prozess).
* Offen: Commits (siehe Grenzen) sind in den Quellen nicht einem Fachexperten zugewiesen.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-10 (Pseudonymtabelle in `raw/` nur über das Skript), B-15 (Python ab 3.10) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Pflichtlektüre `rules/agent-contract.md` statt Abschnitten aus `coordination.md`; allgemeine Regeln dorthin ausgelagert |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: kurze Beschreibung im Kopf; Dokumentkonventionen über `agent-contract.md` statt als Pflichtlektüre |
| 1.2.1 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; freigegeben durch den Projektleiter |
