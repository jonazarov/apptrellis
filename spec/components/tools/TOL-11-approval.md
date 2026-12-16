---
status: approved
version: 1.0.0
date: 2026-12-16
---

# TOL-11 – `approval.py`: Freigabestand je Phasenschritt

Ziel in `plugin/`: `tools/approval.py`

## Zweck

Führt den Freigabestand je Phasenschritt in `docs/00-project/approvals.yaml`: legt Vorlage und Freigabe eines Schritts mit den Dateien und ihren Prüfsummen fest, errechnet daraus den Stand jedes Schritts und prüft die Tore für Code. Einziger Weg, die Datei zu schreiben; zugleich Modul für HOK-01 und HOK-02.

## Quellen

* Konzept: Begriffe „Freigabe“, „Phasenschritt“, „Freigabestand“; Mindestregel 2; Freigabestand und Versionierung.
* KI-Umsetzung: 5 (Freigabestand, Phasenschritte mit Tabelle, Bestehende Projekte, Kopf und Versionen); 6 (Zeilen „Kein Code ohne freigegebenen Entwurf“, „Kein Setzen von `approved`“); 3.1 (Hooks nur Standardbibliothek).
* HOK-01 (Torprüfung, bisherige Zuordnung Code → Dokument), HOK-02, TOL-02 (Kopfstatus), TOL-05 (Projektwurzel, Pfade).

## Auslöser und Voraussetzungen

* **Auslöser:** `/apptrellis:approve` (`submit` beim Zeigen der Freigabevorlage, `approve` nur nach ausdrücklicher Zustimmung des Projektleiters); `/apptrellis:status` und `brief.py` (`status`); `/apptrellis:sync` (`import-legacy`); HOK-01 (Torprüfung als Modul).
* **Voraussetzungen:** Python ab 3.10, nur Standardbibliothek. Projektwurzel mit `apptrellis.yaml` (`--root` oder Suche vom Arbeitsverzeichnis aufwärts); fehlt sie: Exitcode 2.

## Eingaben

* `docs/00-project/approvals.yaml` (fehlt sie, sind alle Schritte ohne Eintrag).
* Dateien im Umfang der Schritte; Köpfe der Dokumente für den Stand `legacy` (TOL-02).
* Aufruf:

```
python approval.py steps
python approval.py status  [--format text|json] [--root <Projektordner>]
python approval.py submit  <schritt> [--ref ID] [--root <Projektordner>]
python approval.py approve <schritt> [--ref ID] [--root <Projektordner>]
python approval.py gate    --path <ziel> [--root <Projektordner>]
python approval.py import-legacy [--write] [--root <Projektordner>]
```

## Ablauf

**Phasenschritte.** Konstante im Werkzeug, genau nach der Tabelle in KI-Umsetzung 5: Kennung, Phase, Titel, Umfang (Glob-Muster relativ zur Projektwurzel; `*` innerhalb eines Ordners, `**` über Ordner hinweg), Tor, Pflichtdateien. Der Umfang jedes Schritts steht fest.

| Kennung | Umfang | Art | Pflichtdateien |
|---|---|---|---|
| `functional-basis` | `docs/01-functional/features-roles-lifecycles.md` | – | – |
| `functional-mockups` | `docs/01-functional/mockups/**` | – | – |
| `functional-spec` | `requirements.md`, `features-roles-lifecycles.md` unter `docs/01-functional/` | Tor | `requirements.md` |
| `technology` | `docs/02-technical/technology-recommendation.md` | – | – |
| `design-foundation` | `data-model.md`, `component-catalog.md`, `design-basis.md`, `security.md`, `access-model.md` unter `docs/02-technical/`; `config/app.yaml`, `config/permissions.yaml`, `config/components/**` | – | – |
| `component-mockups` | `docs/02-technical/mockups/components/**` | – | – |
| `modules` | `docs/02-technical/modules/**`, `config/modules/**` | – | – |
| `surface-mockups` | `docs/02-technical/mockups/surfaces/**`, `docs/02-technical/mockups/index.html` | – | – |
| `design` | Umfang von `design-foundation` und `modules` | Tor | `data-model.md`, `component-catalog.md`, `design-basis.md`, `security.md`; `access-model.md`, sobald es oder `config/permissions.yaml` existiert |

`.gitkeep` zählt nie zum Umfang.

**Datei `approvals.yaml`.** Festes Teilformat, gültiges YAML, ohne Fremdpaket gelesen und geschrieben:

```yaml
# Freigabestand je Phasenschritt. Nur tools/approval.py schreibt diese Datei.
schema: 1
steps:
  design:
    status: approved
    date: 2026-12-16
    ref: CHG-012
    files:
      docs/02-technical/data-model.md: <sha256 hex>
```

* Schritte in der Reihenfolge der Tabelle; Einträge zu unbekannten Kennungen (aus anderen Fassungen) bleiben erhalten und folgen alphabetisch. Pfade mit `/`, sortiert. Pfade und Werte mit Sonderzeichen (Doppelpunkt, `#`, Anführungszeichen, Leerzeichen am Rand, Wert, den YAML als Zahl läse) stehen in doppelten Anführungszeichen mit JSON-Escapes.
* `status` ist `submitted` oder `approved`, `date` das Datum des Aufrufs, `ref` optional. Ein Eintrag wird bei erneutem Aufruf überschrieben; die Geschichte steht in Git.
* Gelesen werden Kommentarzeilen, Kommentare nach einem einfachen Wert und Einrückung beliebiger Breite. Unbekanntes `schema`, ungültiger `status`, fehlendes `date`, Tabulatoren oder falsche Einrückung: Lesefehler.
* Geschrieben wird atomar (Zwischendatei `.approvals_*` im selben Ordner, dann ersetzen).

**Prüfsumme.** SHA-256 über den Dateiinhalt nach Entfernen eines UTF-8-BOM und Umwandeln von CRLF in LF.

**Stand eines Schritts**

| Stand | Bedingung |
|---|---|
| `open` (offen) | kein Eintrag, keine Datei im Umfang mit Kopfstatus |
| `legacy` | kein Eintrag, Dateien im Umfang tragen einen Kopfstatus (Markdown: Kopf nach TOL-02; YAML: Kommentarzeilen am Dateianfang `# status: …`; HTML: erster Kommentar am Dateianfang mit `status: …`); Detail nennt die Werte |
| `submitted` (zur Freigabe vorgelegt) | Eintrag `submitted` |
| `approved` (freigegeben) | Eintrag `approved`, alle Dateien unverändert |
| `changed` (geändert) | Eintrag `approved`, aber eine Datei weicht ab, fehlt oder eine Datei im Umfang ist neu |

**Befehle**

1. `steps`: Tabelle der Schritte.
2. `status`: je Schritt Stand, Datum, Bezug, Zahl der Dateien, geänderte, neue und fehlende Dateien (Text gekürzt; JSON vollständig: `step`, `state`, `date`, `ref`, `files`, `changed`, `new`, `missing`, `legacy`).
3. `submit <schritt>`: Dateien bestimmen (siehe unten), Eintrag `submitted` mit Datum, Bezug und Prüfsummen schreiben.
4. `approve <schritt>`: Dateien bestimmen.
   * Hat der Schritt einen Eintrag `submitted`, wird genau der vorgelegte Inhalt freigegeben: Weicht eine Datei von ihrer Prüfsumme ab, ist sie neu oder fehlt sie, wird abgelehnt mit „seit der Vorlage geändert; erneut vorlegen“ und den Dateien. Ohne `--ref` bleibt der Bezug der Vorlage.
   * Ohne Eintrag `submitted` (kein Eintrag, oder `approved` bzw. geändert) gibt `approve` den aktuellen Inhalt frei. Dass die Freigabevorlage diesen Inhalt gezeigt hat, sichert der Befehl (CMD-11), nicht das Werkzeug. Das gilt für die Schnellspur und für die Übernahme bestehender Freigaben.
5. `gate --path <ziel>`: Torprüfung (siehe unten); Exitcode 0 frei, 1 blockiert, Begründung auf der Standardausgabe.
6. `import-legacy [--write]`: je Schritt ohne Eintrag: Tragen Dateien im Umfang einen Kopfstatus, sind alle diese `approved` und liegen die Pflichtdateien vor, wird ein Eintrag `approved` mit `ref: legacy` über alle Dateien im Umfang vorgeschlagen (`VORSCHLAG`) bzw. mit `--write` geschrieben (`GESCHRIEBEN`); sonst `AUSGELASSEN` mit Grund (keine Datei mit Kopfstatus, nicht freigegebene Dateien, fehlende Pflichtdateien).

**Dateien bestimmen (`submit`, `approve`)**

* Alle vorhandenen Dateien im Umfang des Schritts.
* Mockups ohne Schritt: Dateien direkt in `docs/02-technical/mockups/` außer `index.html` (frühere Ablage) gehören zu keinem Schritt. `status` nennt sie unter „Mockups ohne Schritt“ mit Verweis auf `/apptrellis:sync`; das Modul liefert sie über `unassigned_mockups` (für TOL-09).
* Ablehnen, wenn die Dateiliste leer ist oder Pflichtdateien fehlen.

**Torprüfung** (Funktion für HOK-01, auch `gate`)

1. Ziel nicht unter `src/` oder `prototype/` (oder der Ordner selbst): frei.
2. Modul bestimmen: nur für `src/<ordner>/…`, wenn `docs/02-technical/modules/<ordner>.md` oder `config/modules/<ordner>.*` existiert (Regel aus HOK-01).
3. Je Tor `functional-spec` und `design`:
   * **Eintrag vorhanden:** Er muss `approved` und unverändert sein. Beim Tor `design` zählen nur die allgemeinen Dateien (alle außer `docs/02-technical/modules/**` und `config/modules/**`) und die des Moduls (`modules/<modul>.md`, `modules/<modul>/**`, `config/modules/<modul>.*`, `config/modules/<modul>/**`); bei `prototype/` und Ordnern, die kein Modul sind, nur die allgemeinen Dateien.
   * **Kein Eintrag:** bisherige Regel über den Kopfstatus (HOK-01, TOL-02): `functional-spec` verlangt `requirements.md` mit `status: approved`; `design` die übrigen Pflichtdokumente, `access-model.md` (sobald es oder `config/permissions.yaml` existiert) und bei Code eines Moduls das Modul-Dokument.
4. Begründung beim Blockieren: Zielpfad, je Tor Stand (nicht freigegeben, zur Freigabe vorgelegt, seit der Freigabe vom … geändert), Dateien mit Art der Abweichung bzw. Kopfstatus, Hinweis auf `/apptrellis:approve`; insgesamt höchstens zehn Zeilen („… und n weitere Dateien“).
5. `approvals.yaml` nicht lesbar: Lesefehler; HOK-01 blockiert dann.

## Ergebnisse

* `docs/00-project/approvals.yaml` (nur `submit`, `approve`, `import-legacy --write`).
* Ausgabe auf der Standardausgabe; Ablehnungen und Fehler auf der Standardfehlerausgabe.
* **Exitcodes:** 0 ausgeführt bzw. Tore frei; 1 abgelehnt bzw. Tor blockiert; 2 Aufruf-, Lese- oder Schreibfehler (unbekannter Schritt, unbekannte Option, Projektwurzel fehlt, `approvals.yaml` nicht lesbar).

## Regeln und Grenzen

* Das Werkzeug unterscheidet den Aufrufer nicht. Dass nur `/apptrellis:approve` es mit `approve` aufruft, und nur nach ausdrücklicher Zustimmung, ist Prozess (CMD-11); HOK-02 sperrt alle anderen Wege zur Datei.
* Es setzt keinen Kopfstatus, keine Version und kein Datum in Dokumenten und committet nicht.
* Offene oder zurückgestellte Fragen prüft es nicht; das tut `/apptrellis:approve` vor dem Aufruf.
* Umfang und Tore sind Konstanten im Werkzeug. Frühere Freigaben bleiben gültig, wenn sich die Tabelle ändert, weil die Dateien mit der Freigabe festgehalten sind; ein neu eingeführter Schritt hat in bestehenden Projekten keinen Eintrag und blockiert nichts, solange er kein Tor ist.

## Abnahme

Unit-Tests `tests/tools/test_approval.py`; Torprüfung im Hook: HOK-01, Fälle 17 bis 24.

| Nr. | Fall | Erwartung |
|---|---|---|
| 1 | `steps` | neun Schritte in der Reihenfolge der Tabelle; Tore `functional-spec`, `design`; kein Schritt mit Auswahl |
| 2 | Prüfsumme mit BOM und CRLF | gleich wie ohne; andere Inhalte verschieden |
| 3 | Schreiben und Lesen mit Pfaden mit Doppelpunkt, `#`, Anführungszeichen, Leerzeichen, Umlauten | gleicher Inhalt; Sonderfälle in Anführungszeichen; Datum ohne |
| 4 | Datei mit PyYAML lesen (falls vorhanden) | gültiges YAML, gleiche Werte |
| 5 | Kommentar nach Wert; unbekanntes Schema, ungültiger Status, falsche Einrückung, offene Anführungszeichen | gelesen bzw. Lesefehler, `status` Exitcode 2 |
| 6 | Keine `approvals.yaml` | alle Schritte ohne Eintrag (`open` bzw. `legacy`) |
| 7 | `submit`, dann `approve` | Eintrag `submitted` mit Datum, Bezug, Prüfsummen; danach `approved`, Bezug bleibt |
| 8 | Datei nach `submit` geändert, dann `approve` | Exitcode 1, „seit der Vorlage geändert; erneut vorlegen“ mit Datei |
| 9 | Datei nach `submit` neu im Umfang | Exitcode 1, nennt sie als neu |
| 10 | `approve` ohne `submit`; Umfang leer | freigegeben; bei leerem Umfang Exitcode 1 |
| 11 | Pflichtdatei fehlt (`requirements.md`, `security.md`, `access-model.md` bei vorhandener `permissions.yaml`) | Exitcode 1 |
| 12 | Mockups in `components/`, `surfaces/`, `index.html` und eine Datei direkt im Ordner; `--files` bei `design`; `.gitkeep` | Einträge je Schritt mit genau den Dateien seines Ordners (`index.html` bei `surface-mockups`); `status` nennt die Datei direkt im Ordner unter „Mockups ohne Schritt“; Exitcode 2; `.gitkeep` nie im Eintrag |
| 13 | Unbekannter Schritt; Ordner ohne `apptrellis.yaml` | Exitcode 2 |
| 14 | Freigegeben, dann Datei geändert, Datei neu, Datei gelöscht | Stand `changed` mit `changed`, `new`, `missing` |
| 15 | Nur Zeilenenden geändert | Stand `approved` |
| 16 | `surface-mockups` freigegeben, neue Datei in `surfaces/` | Stand `changed`, Datei unter „neu“ |
| 17 | Kopfstatus in Markdown, YAML-Kommentar, HTML-Kommentar; `status` Text und JSON | Stand `legacy` mit den Werten; Schritt ohne Dateien `open` |
| 18 | `gate` ohne Einträge, nach Freigabe, außerhalb von `src/`, nach Änderung | 1 / 0 / 0 / 1 mit Datei |
| 19 | Viele geänderte Dateien | Begründung höchstens zehn Zeilen, „weitere Dateien“ |
| 20 | `import-legacy` mit freigegebenen, nicht freigegebenen und statuslosen Schritten | Vorschläge ohne Schreiben; mit `--write` Einträge `ref: legacy`, danach Stand `approved`; Mockup-Schritte ohne Kopfstatus ausgelassen |

## Annahmen und offene Punkte

* **Annahme (Regel für `approve`):** wie im Ablauf: mit Vorlage genau der vorgelegte Inhalt, ohne Vorlage der aktuelle Inhalt. Die KI-Umsetzung legt nur fest, dass `approve` erst nach ausdrücklicher Zustimmung aufgerufen wird.
* **Annahme:** Kopfstatus in YAML- und HTML-Dateien wird nur für den Stand `legacy` gelesen; das Format des HTML-Kopfkommentars war nicht festgelegt, gelesen wird eine Zeile `status: …` im ersten Kommentar.
* **Annahme:** `import-legacy` übernimmt alle Dateien im Umfang, auch solche ohne Kopfstatus (z.B. Konfiguration ohne Kommentar).
* **Offen:** Ein Aufruf des Werkzeugs aus dem Plugin, dessen Ausgabe in `approvals.yaml` umgeleitet wird, erkennt HOK-02 nicht als Schreibzugriff.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-16 | Angelegt (W-17: Freigabestand je Phasenschritt; ersetzt TOL-03); Mockup-Schritte mit festem Umfang (`mockups/components/`, `mockups/surfaces/`), ohne Auswahl von Dateien; Meldung „Mockups ohne Schritt“ |
| 1.0.0 | 2026-12-16 | Freigegeben durch den Projektleiter |
