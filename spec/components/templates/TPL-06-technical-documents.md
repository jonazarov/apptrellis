---
status: approved
version: 1.0.2
date: 2026-12-16
---

# TPL-06 Technische Dokumente (`docs/02-technical/`, `config/`)

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Gemeinsames](#3-gemeinsames)
4. [Vorlagen](#4-vorlagen)
5. [Umfang je Variante](#5-umfang-je-variante)
6. [Abnahme](#6-abnahme)
7. [Annahmen und offene Punkte](#7-annahmen-und-offene-punkte)
8. [Änderungsprotokoll](#8-änderungsprotokoll)

## 1. Zweck

Vorlagen der technischen Spezifikation (Phase 2): Technologie-Empfehlung, Datenmodell, Design-Grundlage, Baustein-Katalog, Rechtemodell, Sicherheit, Moduldokumentation, Mockups und das Schema von `config/permissions.yaml` in Grundzügen. Ziel in `plugin/`: `templates/technical/<name>.md`, `templates/technical/permissions.schema.md`.

## 2. Quellen

Konzept: Phase 2 (Ablauf, Architektur und Technologie, Inhalt der technischen Spezifikation, Baustein-Katalog, Rechtemodell, Sicherheits-Grundanforderungen), Projektklassen (Tabelle), Nachverfolgbarkeit. KI-Umsetzung 3.4, 3.5, 3.6, 4, 5, 6, 9 Nr. 10 und 11.

## 3. Gemeinsames

Kopf, Überblick, Inhaltsverzeichnis, Änderungsprotokoll nach TPL-02. Reihenfolge der Entstehung: Technologie-Empfehlung, Datenmodell (zuerst dokumentiert, bevor andere Dokumente darauf verweisen), Design-Grundlage, Baustein-Katalog, Rechtemodell, Sicherheit, Module, Mockups. Jede Aussage verweist auf `REQ`-IDs; Dokumente gehen nur auf freigegebenen Ständen auf. Fachexperte `spec-author` schreibt, soweit nicht anders genannt; Freigabe durch den Projektleiter; Prüfung nach Projektkonfiguration (TPL-08).

## 4. Vorlagen

### 4.1 `technology-recommendation.md`

* **Füllt:** `solution-architect` (Bereitstellungsweg, Plattformvergleich, Kosten gegen den Kostenrahmen) mit `technology-expert` je Technologie (Technologie-Skills, TPL-09); Entscheidung durch den Projektleiter (`DEC`).
* **Gliederung:** Anforderungsbezug (Nutzerzahl, Häufigkeit, Kostenrahmen, Schutzbedarf, Vorgänger); berücksichtigte Plattformen und Zugänge (nur solche, die laut Zugangsprüfung nutzbar sind); Option(en) je Plattform: Einsatz, Stärken, Grenzen, Lizenz und Betriebskosten, Eignung für Baustein-Katalog und Rechtemodell (Technologie-Skill Punkte 5 und 6), Risiken; Empfehlung mit Begründung; Entscheidung des Projektleiters (Verweis `DEC`); Fakten mit Quellen (Dokumentation).
* **Umfang:** H: eine Empfehlung, Betriebskosten nahe null. T: ein bis zwei Optionen. E: Vergleich mehrerer Plattformen mit Lizenzkosten.

### 4.2 `data-model.md`

* **Gliederung:** Überblick; Objekte (je Objekt: Zweck, `REQ`/fachliches Objekt, Eigenschaften mit Typ, Pflicht, Wertebereich); Beziehungen und Abhängigkeiten (Kardinalität, Löschverhalten); Integritätsregeln (nummeriert); Schemaänderungen (rückwärtsverträgliche Migration, Rollback; Verweis Technologie-Skill Punkt 7); Bestandsdaten-Zuordnung (nur bei Übernahme).
* **Regeln:** vor allen Dokumenten, die darauf verweisen; Entscheidungen zu Datenmodell-Fragen legt der Koordinator einzeln vor (überführen oder `DEC`). Maschinenlesbare Ablage ist nicht vorgeschrieben (Annahme).
* **Umfang:** in H, T und E vorhanden (Konzept: Datenmodell in allen Varianten); in E vollständig mit Integritätsregeln und Mengengerüst, in H knapp (Annahme).

### 4.3 `design-basis.md` (Design-Grundlage)

* **Füllt:** `design-advisor` (bei Regelwerk ohne Design-Vorgabe aus der in Phase 1 gewählten Gestaltungsrichtung; sonst Übernahme der Vorgabe des Regelwerks mit Quelle).
* **Gliederung:** Quelle (Regelwerk oder Gestaltungsrichtung, Verweis auf Phase-1-Mockup); Farben, Schrift, Abstände, Zustandsfarben, Ikonografie; Regeln gelten auf der Ebene „alle Bausteine“ des Baustein-Katalogs. Das Dokument ist die Grundlage; `component-catalog.md` verweist darauf.
* **Umfang:** nicht nach Variante gestaffelt; Anzahl der vorgelegten Richtungen in Phase 1 H: eine, T/E: zwei bis drei.

### 4.4 `component-catalog.md` (Baustein-Katalog)

* **Füllt:** `spec-author`; Freigabe zusammen mit den allgemeinen Mockups der Bausteine (Phasenschritte `design-foundation` und `component-mockups` über `approve`, B-02).
* **Gliederung:** Überblick; Geltungsebenen (die vier Ebenen aus dem Konzept); Bausteine (je Baustein: Zweck, Parameter mit Typ und Pflicht, Varianten, Zustände, Regeln mit Ebene, Verweis auf Mockup); Regeln mit Geltungsbereich (jede nennt Ebene: alle Bausteine, Bausteintyp, Variante, Modul; Regeln der Ebene „Modul“ verweisen auf `EXC`/`DEC`); Umsetzung auf der Plattform (Verweis Technologie-Skill Punkt 5); Drift-Erkennung (woran Einzelstücke erkannt werden).
* **Maschinenlesbare Form:** je Baustein eine Definition unter `config/components/` (Schema für `check_config.py`). Format offen (KI-Umsetzung 9 Nr. 10); Annahme: YAML; die Parameter der Dokumenttabelle und der Definition müssen dieselben Schlüssel haben (ein Befund aus dem Durchlauf: abweichende Schlüsselnamen machen die Prüfung unbrauchbar).
* **Regel:** Fehlt etwas, wird der Baustein erweitert oder eine Ausnahme vorgelegt; kein Einzelstück nebenbei.

### 4.5 `access-model.md` (Rechtemodell)

* **Füllt:** `access-designer` aus den Berechtigungen der fachlichen Spezifikation; gilt nur für Anwendungen mit mehr als einer fachlichen Rolle, unabhängig von der Klasse; bei nur einer Rolle entfällt das Dokument (Vermerk in `security.md`) und ist in der Repo-Vorlage bedingt (B-14).
* **Gliederung:** Überblick; technische Rollen (Zuordnung fachliche → technische Rolle); Operationen (ansehen, anlegen, ändern, löschen, exportieren … nach Bedarf); Berechtigungsmatrix je technischer Rolle (technische Rolle × Objekt × Operation → Sichtbarkeitsbereich oder „verboten“; B-13); Sichtbarkeitsbereiche (je Bereich einmal definiert: Name, Regel in Worten, Bezug zum Datenmodell); Wege (Liste, Detail, Suche, Export, Statistik, Schnittstelle: alle aus derselben Quelle); Sonderregeln (nur als `EXC`/`DEC`); Testfälle (aus der Matrix abgeleitet: je Rolle, Objekt, Operation ein erlaubter oder verbotener Zugriff, je Bereich ein Fall diesseits und jenseits der Grenze); Umsetzung der Zugriffsschicht (Verweis Technologie-Skill Punkt 6).
* **Regeln:** Was nicht ausdrücklich erlaubt ist, ist verboten; Ausblenden ersetzt nie die Prüfung auf dem Server; jede Aussage ist eindeutig genug, dass `permissions.yaml` ohne Rückfrage entsteht.

### 4.6 `config/permissions.yaml` (Schema in Grundzügen)

Maschinenlesbare Form von `access-model.md`; einzige Quelle für Zugriffsschicht, Bausteine und Tests (KI-Umsetzung 5). Format offen (KI-Umsetzung 9 Nr. 11); Annahme für den Bau (Grundzüge):

* `roles`: Liste technischer Rollen (Schlüssel, Beschreibung, Bezug auf fachliche Rolle).
* `operations`: Liste der Operationen (Schlüssel, Beschreibung).
* `scopes`: Sichtbarkeitsbereiche; je Bereich Schlüssel, Beschreibung, Regel (Ausdruck oder Verweis auf Implementierung).
* `objects`: je Objekt (Schlüssel aus dem Datenmodell) Tabelle `rules`: je Rolle und Operation Wert `scope` (Bereich), `deny`, mit optionalem `condition` und Verweis `req`.
* `exceptions`: Sonderregeln mit Verweis `EXC`/`DEC`.
* Jede Ansicht und jede Aktion in `config/modules/` verweist auf einen Regelschlüssel aus `objects`; `check_config.py` prüft: Verweise vorhanden, jede genannte Rolle, Operation und jeder Bereich definiert.
* Kein Test, keine Zugriffsschicht und kein Baustein enthält eine Regel, die hier nicht steht.

Die endgültige Festlegung (Schlüsselnamen, Typen, Schema-Datei) erfolgt in der Spezifikation des Werkzeugs `check_config.py`.

### 4.7 `security.md`

* **Gliederung:** Überblick; Sicherheits-Grundanforderungen im Wortlaut des Konzepts, je Anforderung „trifft zu / trifft nicht zu / Umsetzung“ (soweit die Anwendung betroffen); Umsetzung je Plattform; Bedrohungen und Annahmen; Protokollierung (Sicherheitsereignisse: Anmeldung, Rechteänderungen, Admin-Aktionen, Exporte; Löschfrist); Verweis auf Rechtemodell; Testkonten (nie in Produktion); Secrets (Verwaltung); Verweis auf `gaps-and-exceptions.md`.
* **Umfang:** nicht in der Konzepttabelle gestaffelt; Annahme: in H knapp (nur zutreffende Grundanforderungen), in T und E vollständig, ab Schutzbedarf normal Maßstab der Härtungsprüfung (A-04).

### 4.8 `modules/<modul>.md` und `config/modules/<modul>.yaml`

* **Zweck:** Dokumentation und Konfiguration je Modul.
* **Gliederung des Moduldokuments:** Überblick; Datenobjekte und Art der Interaktion (aus Datenmodell); Funktionen für den Nutzer (je Funktion `REQ`-Bezug); Ansichten und Dialoge (je Ansicht: Baustein, Variante, Verweis auf Konfigurationsschlüssel, Rechteregel); Ausnahmen (nur `EXC`/`DEC`); Tests/Abnahmekriterien.
* **Konfiguration:** Modul konfiguriert nur (Spalten, Felder, Filter, Such- und Sortierkonfiguration je Baustein); jeder verwendete Baustein und jede Einstellung muss im Katalog stehen; jede Ansicht und Aktion verweist auf eine Regel in `permissions.yaml`. Keine eigenen Oberflächen oder Rechteprüfungen.
* **Umfang:** H: Kurzbeschreibung je Modul. T: zusätzlich Konfiguration, die jede Ansicht vollständig beschreibt. E: vollständig.

### 4.9 Mockups (`docs/02-technical/mockups/`)

* **Füllt:** `ui-designer` (Phase 2): zuerst Mockups der grundlegenden Bausteine und Komponenten (zur Freigabe als Phasenschritt `component-mockups`, B-02), danach aller Oberflächen je fachlichem Lebenszyklus (Phasenschritt `surface-mockups`), ausschließlich aus freigegebenen Bausteinen und gemäß Konfiguration. Rendert und prüft im Browser (Screenshot) vor dem Rückbericht; der Rückbericht nennt, was geprüft wurde.
* **Ablage:** Bausteine und Komponenten in `components/`, Oberflächen in `surfaces/`, die Übersicht der Oberflächen als `index.html` direkt im Ordner; sonst liegt dort nichts.
* **Je Mockup eine Datei** ohne Status und Version im Kopf; Oberflächen nennen den fachlichen Lebenszyklus und die `REQ`-IDs. Ordnung nach fachlichem Lebenszyklus.
* **Umfang:** H und T: alle Oberflächen; E: alle Oberflächen einschließlich Zustände (leer, Fehler, fehlendes Recht). Wert `reduced` (nur Kernansichten und Baustein-Mockups) ist stets eine Abweichung mit `DEC`.
* Mockups der Phase 1 (`docs/01-functional/mockups/`) legen nur die Richtung fest.

## 5. Umfang je Variante

Zusammenfassung nach Konzept, Projektklassen, Element „technischer Entwurf“: H = Datenmodell, Baustein-Katalog, Rechtemodell (bei mehr als einer fachlichen Rolle), Kurzbeschreibung je Modul; T = zusätzlich Konfiguration je Modul, die jede Ansicht vollständig beschreibt; E = vollständig. Schutzbedarf hoch hebt das Element auf mindestens E. Das Dokument `security.md` (Konzept: Teil der technischen Spezifikation) ist in allen Varianten vorhanden.

## 6. Abnahme

* Jedes Dokument hat Kopf, Überblick, Inhaltsverzeichnis, Änderungsprotokoll (TPL-02) und die Pflichtgliederung seiner Vorlage.
* `data-model.md` ist vor den Dokumenten freigegeben, die darauf verweisen; jedes Objekt aus der fachlichen Spezifikation ist enthalten.
* `component-catalog.md`: Jede Regel nennt ihre Ebene; Regeln der Ebene Modul verweisen auf `EXC`/`DEC`; maschinenlesbare Definitionen unter `config/components/` stimmen mit den Parametertabellen überein.
* `access-model.md` und `permissions.yaml` (nur bei mehr als einer fachlichen Rolle): Matrix vollständig (keine leere Zelle); jeder Bereich definiert; Testfälle ableitbar.
* `check_config.py` läuft ohne Befund über `config/modules/` rekursiv (Baustein-Katalog und Rechtemodell).
* Moduldokument je Modul in der Tiefe der Variante; jede Aussage hat `REQ`-Bezug; jede `REQ` mit Muss ist mindestens einem Modul zugeordnet.
* Mockups: je Baustein und je Oberfläche eine Datei mit Lebenszyklus/`REQ`; nur Bausteine des Katalogs.
* Technologie-Empfehlung: nur Plattformen und Zugänge aus der Zugangsprüfung; Entscheidung als `DEC`.

## 7. Annahmen und offene Punkte

* Annahmen: wie in den Abschnitten gekennzeichnet (Format YAML, Umfang von `security.md` und `data-model.md` je Variante).
* Offen: Format der Baustein-Definitionen (KI-Umsetzung 9 Nr. 10) und von `permissions.yaml` (9 Nr. 11) sowie Umsetzung der Zugriffsschicht je Technologie.
* Offen: Ob `data-model.md` maschinenlesbar zu führen ist.
* Hinweis: Das Konzept führt Sicherheit als Teil der technischen Spezifikation; das Konzept staffelt sie nicht nach Variante.
* Beim Bau festgelegt (3f): Schema von `config/permissions.yaml` wie `check_config.py` es liest: `roles` und `operations` als Namenslisten, `scopes` als benannte Bereiche (`deny` ist ein Bereich), `rules` als Zuordnung Regel-ID → `{role, operation, scope, object}`; Beschreibungen in `access-model.md`. Beschrieben in `templates/technical/permissions.schema.md`.
* Beim Bau festgelegt (3f): Für Mockups (HTML) gibt es keine Vorlagendatei; sie tragen weder Status noch Version (W-17).

## 8. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-04 (Härtungsprüfung ab `normal`), B-02 (Teilfreigabe), B-13 (technische Rolle), B-14 (Rechtemodell bedingt) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Festlegungen beim Bau (3f) |
| 1.0.2 | 2026-12-16 | W-17: Freigabestand je Phasenschritt statt Status im Dokumentkopf; Mockups des Entwurfs getrennt nach `mockups/components/` und `mockups/surfaces/`; freigegeben durch den Projektleiter |
