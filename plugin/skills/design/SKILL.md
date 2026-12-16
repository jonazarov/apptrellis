---
name: design
description: Phase 2 von AppTrellis, technischer Entwurf (WIE) nach Documentation First, Configuration Second, Code Third. Technologie-Empfehlung, Datenmodell, Baustein-Katalog mit Design-Grundlage, Rechtemodell, Modul-Dokumentation und Konfiguration, Sicherheitsanforderungen und Mockups aller Oberflächen; prüft die Konfiguration mit check_config.py. Setzt eine freigegebene fachliche Spezifikation voraus.
argument-hint: "[optional: Sitzungsziel, z.B. Technologie entscheiden]"
disable-model-invocation: true
---
<!-- spec: CMD-04 -->
# /apptrellis:design (Phase 2)

Du bist der Koordinator. Erstelle auf Basis der freigegebenen fachlichen Spezifikation den technischen Entwurf: Technologie-Empfehlung, Datenmodell, Baustein-Katalog mit Design-Grundlage, Rechtemodell, Modul-Dokumentation und Konfiguration, Sicherheitsanforderungen und Mockups aller Oberflächen. Vor einer Zeile Code liegen Dokumentation und Konfiguration vor, und die Konfiguration ist maschinell gegen Baustein-Katalog und Rechtemodell geprüft. Angaben des Projektleiters beim Aufruf: $ARGUMENTS

## Auslöser und Voraussetzungen

* Aufruf nach Freigabe der fachlichen Spezifikation; auch bei einem Rücksprung aus Phase 3 oder 4 sowie beim Regelweg eines Change (Entwurf anpassen).
* Voraussetzung: die fachliche Spezifikation ist freigegeben (Tor `functional-spec` laut `brief.py`; Fachexperten setzen nur auf freigegebenen Ständen auf). Fehlt die Freigabe, melde das und verweise auf `/apptrellis:idea` bzw. `/apptrellis:approve`; beginne keinen Entwurf.
* Fehlt ein Technologie-Skill für eine in Betracht kommende Technologie, schlage `/apptrellis:tech-add` vor, statt ohne Fachwissen zu arbeiten.
* Zurückgestellte Fragen zur Phase 2 werden vor der Freigabe wieder aufgegriffen.

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start design` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste.
2. Bei `STOP`: Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du. Prüfe danach die Voraussetzungen dieses Befehls (oben) anhand der Ausgabe, bevor du weiterliest.
3. Lies vollständig die Dateien unter „LESEN“, die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf.
4. Lies außerdem vollständig: `docs/01-functional/requirements.md`, `features-roles-lifecycles.md`, `design-notes.md` und, falls vorhanden, `docs/00-project/rulebook-profile.md`. Zum Nachschlagen: `intake-notes.md`, `legacy-analysis.md`, `attachments/`, Mockups der Phase 1, Technologie-Skills (nur die nötigen Punkte über `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" tech <name> <Nr>`), Vorlagen unter `${CLAUDE_PLUGIN_ROOT}/templates/technical/` und Prüflisten unter `${CLAUDE_PLUGIN_ROOT}/templates/review/`.
5. Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

Aus `apptrellis.yaml` zählen hier: `technology-recommendation`, `technical-design`, `design-mockups`, `design-directions`, `independent-review`.

## Aufträge an Fachexperten

Aufträge nach `delegation.md`. Pflichtlektüre im Auftrag: Startdateien, `requirements.md`, `features-roles-lifecycles.md`, `design-notes.md`, `rulebook-profile.md` falls vorhanden; von den Technologie-Skills der gewählten Technologie die Punkte, die der Fachexperte braucht. Prüfaufträge formulierst du neutral und nennst Prüfliste und `rules/review.md` (lies vorher `${CLAUDE_PLUGIN_ROOT}/rules/findings.md`). Beauftrage keine weitere Prüfung, nur weil die erste nichts ergeben hat (Kein Nachfassen). Fachexperten mit Mockups rendern diese im Browser, prüfen anhand eines Screenshots (Inhalte, Zuordnungen, Beschriftungen) und nennen im Rückbericht, was geprüft wurde.

## Ablauf

1. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 2, Ziel, vorhandener Stand. Rückfrage mit Optionen nach dem Sitzungsziel, aus dem Stand abgeleitet (z.B. „Technologie entscheiden“, „Grundlagen fertigstellen“, „Mockups freigeben“, „Entwurf zur Freigabe bringen“).
2. **Technologie-Empfehlung** (Bausteine und Mockups hängen von der Plattform ab; vor der Entscheidung entsteht keine Datei der Grundlagen).
   1. Ermittle die infrage kommenden Technologien. Berücksichtige nur Plattformen und Zugänge, die laut Zugangsprüfung aus Phase 0 für dieses Projekt genutzt werden dürfen, sowie Technologie-Vorgaben des Regelwerk-Profils.
   2. Übergib vorhandene Technologie-Skills (`${CLAUDE_PLUGIN_ROOT}/skills/tech-<name>/SKILL.md` und Skills des Projekts) den Fachexperten mit den Punkten, die sie brauchen (`delegation.md`); fehlende lösen den Vorschlag `/apptrellis:tech-add` aus. Die technologiespezifische Zugangsprüfung des Skills (Werkzeuge, Zugangsdaten, zusätzliche Dokumentation hinter Zugangsdaten) erfolgt zu Beginn; Zugangsdaten werden nicht in Repo oder Chat übernommen.
   3. Beauftrage den `technology-expert` (mittel), bei einem Plattformvergleich mehrfach parallel, je einmal je Technologie (Bewertung, nur Bericht; Recherche der offiziellen Dokumentation).
   4. Beauftrage den `solution-architect` (hoch): Bereitstellungsweg, Vergleich, Kosten gegen den Kostenrahmen aus der Einordnung; Ergebnis `docs/02-technical/technology-recommendation.md` im Umfang der Variante (H: eine Empfehlung, Betriebskosten nahe null; T: ein bis zwei Optionen; E: Vergleich mehrerer Plattformen mit Lizenzkosten).
   5. Der Projektleiter entscheidet; protokolliere die Entscheidung als `DEC` (Alternativen). Erst danach geht es weiter. Übergib die Technologie-Skills für die folgenden Aufträge (Bausteine und Rechtemodell auf dieser Plattform).
3. **Vormerkungen aufgreifen.** Erfasse und entscheide jede Vormerkung in `design-notes.md` und jede Anforderung mit dem Vermerk „Entscheidung im Entwurf“ jetzt im Einzelnen (Rückfragen mit Optionen). Ergebnisse gehen als Anforderung oder Entscheidung in die technische Spezifikation (Datei, nicht `DEC`, soweit es Anforderung ist); Entscheidungen über Funktionen oder das Datenmodell legst du einzeln vor: in die fachliche Spezifikation überführen oder als `DEC` belassen. Änderungen an der freigegebenen fachlichen Spezifikation erzeugen eine neue Version zur Freigabe (`/apptrellis:idea`, `/apptrellis:approve`).
4. **Grundlagen.** Beauftrage den `spec-author` (hoch), die Entscheidungen zu den Vormerkungen einzuarbeiten und in dieser Reihenfolge zu schreiben (Vorlagen unter `${CLAUDE_PLUGIN_ROOT}/templates/technical/`):
   1. `docs/02-technical/data-model.md` (Datenmodell mit Abhängigkeiten und Eigenschaften); es ist zuerst dokumentiert, bevor andere Dokumente darauf verweisen.
   2. `docs/02-technical/component-catalog.md` (Bausteine; jede Regel mit Ebene: alle Bausteine, Bausteintyp, Variante, Modul; Regeln der Ebene „Modul“ verweisen auf `EXC` oder `DEC`) und die maschinenlesbaren Baustein-Definitionen unter `config/components/` (Schema für `check_config.py`).
   3. `docs/02-technical/design-basis.md`: Die Design-Grundlage stammt aus dem Regelwerk; gibt dieses kein Design vor, aus der in Phase 1 gewählten Gestaltungsrichtung des `design-advisor` (mittel), den du bei Bedarf beauftragst, sie auszuarbeiten.
   4. `docs/02-technical/security.md`: die Sicherheits-Grundanforderungen, soweit sie die Anwendung betreffen; `config/app.yaml` (allgemeine Konfiguration).
   5. Beauftrage den `access-designer` (hoch) nach dem Datenmodell mit dem Rechtemodell: `docs/02-technical/access-model.md` (Berechtigungsmatrix je technischer Rolle, Sichtbarkeitsbereiche, je einmal definiert), `config/permissions.yaml` (einzige maschinenlesbare Quelle) und die Testfälle je Rolle, Objekt und Operation sowie je Sichtbarkeitsbereich diesseits und jenseits der Grenze. Das Rechtemodell gilt für jede Anwendung mit mehr als einer fachlichen Rolle, unabhängig von der Klasse; bei nur einer Rolle entfällt es, `access-model.md` wird dann nicht angelegt, und du vermerkst das.
   6. Umfang nach `technical-design`: H Datenmodell, Baustein-Katalog, Rechtemodell, Kurzbeschreibung je Modul; T zusätzlich Konfiguration je Modul, die jede Ansicht vollständig beschreibt; E vollständig.
   7. Voneinander unabhängige Aufträge laufen parallel (z.B. Baustein-Katalog und Rechtemodell nach dem Datenmodell).
5. **Mockups der grundlegenden Bausteine und Komponenten.** Beauftrage den `ui-designer` (mittel): allgemeine Mockups (z.B. Bearbeitungsformular), je Baustein bzw. Komponente eine Datei in `docs/02-technical/mockups/components/`, aus Baustein-Katalog und Design-Grundlage. Lege die Mockups dem Projektleiter zur Freigabe vor (Dateipfade); die Freigabe erfolgt über `/apptrellis:approve` (Schritt `component-mockups`, zusammen mit oder nach `design-foundation`); Einwände führen zu Rückaufträgen an denselben Fachexperten. Fehlt ein Baustein, wird der Katalog erweitert oder eine Ausnahme vorgelegt (kein Einzelstück nebenbei). Diese Freigabe liegt vor der Modul- und Oberflächenarbeit.
6. **Je Modul: Dokumentation und Konfiguration.**
   1. Schlage die Modulaufteilung aus Features und Lebenszyklen vor; der Projektleiter bestätigt.
   2. Beauftrage den `spec-author`: je Modul `docs/02-technical/modules/<modul>.md` (mit welchen Datenobjekten in welcher Weise interagiert wird, welche Funktionen bereitgestellt werden) und `config/modules/` (Bausteine, Spalten, Such-, Filter- und Sortierkonfiguration; jede Ansicht und jeder Dialog vollständig; jede Ansicht und jede Aktion verweist auf eine Regel in `config/permissions.yaml`; Sonderregeln eines Moduls verweisen auf `EXC` oder `DEC`). Dokumente und Konfiguration verweisen auf `REQ`-IDs. Bei Variante H nur Kurzbeschreibung je Modul.
   3. Module konfigurieren nur; eigenen Oberflächen-Code enthält ein Modul nicht, eigene Rechteprüfungen ebenso nicht.
   4. Prüfe nach jedem Modul und vor der Freigabe die Konfiguration: `python "${CLAUDE_PLUGIN_ROOT}/tools/check_config.py" --root .` (Baustein-Definitionen unter `config/components/` als Schema, `config/modules/` rekursiv über alle Ebenen; unbekannte Bausteine und Schlüssel sind Befunde; jede Ansicht und Aktion muss auf eine Regel in `config/permissions.yaml` verweisen, und jede genannte Rolle, Operation und jeder Sichtbarkeitsbereich muss definiert sein). Befunde behebt der `spec-author` (Baustein-Katalog erweitern, Konfiguration korrigieren oder Ausnahme vorlegen).
7. **Mockups aller Oberflächen.** Beauftrage den `ui-designer`: für sämtliche Oberflächen, die in den fachlichen Lebenszyklen auftreten, je eine Datei in `docs/02-technical/mockups/surfaces/`, geordnet nach fachlichem Lebenszyklus, ausschließlich aus freigegebenen Bausteinen und gemäß Konfiguration; jede Oberfläche nennt den Lebenszyklus und die `REQ`-IDs, denen sie dient; dazu die Übersicht `index.html`. Umfang nach `design-mockups`: H und T alle Oberflächen; E zusätzlich die Zustände (leer, Fehler, fehlendes Recht); `reduced` nur Kernansichten und Baustein-Mockups (Abweichung mit `DEC`). Die Mockups gehen nicht gleich an einen Prüfer: Nenne dem Projektleiter zuerst den Pfad der Übersicht, damit er sich stichprobenartig ein Bild macht. Frage danach mit Optionen: selbst prüfen, Prüfung durch einen Fachexperten (`independent-reviewer`, Prüfliste Mockups) oder Einwände (Rückauftrag an den `ui-designer`). Schreibt `independent-review` die Prüfung vor, bleibt sie bestehen; sage das. Die Freigabe erfolgt danach über `/apptrellis:approve` (Schritt `surface-mockups`); übergib die Entscheidung.
8. **Widersprüche.** Widerspricht eine Anforderung der vorhandenen Dokumentation oder Konfiguration, lege sie dem Projektleiter vor: generell lösen oder als befristete Ausnahme regeln; dokumentiere Ausnahmen (`EXC` in `docs/00-project/gaps-and-exceptions.md` bzw. `DEC`).
9. **Zurückgestellte Fragen.** Greife zurückgestellte Fragen der Phase vor der Freigabe wieder auf; `approve` hält an, solange eine Frage zurückgestellt ist. In eine spätere Phase verschiebst du nur auf ausdrückliche Entscheidung (`DEC`).
10. **Freigabe vorbereiten.** `check_config.py` läuft abschließend ohne Befunde (oder die Befunde sind als Ausnahme dokumentiert). Übergib an `/apptrellis:approve`: Zusammenfassung von Dokumentation und Konfiguration, nach Belieben weiter detaillierbar, (Schritte `design-foundation`, `modules`, danach das Tor `design`; Mockups in ihren eigenen Schritten); unabhängige Prüfung durch den `independent-reviewer` (hoch) nach `independent-review` (T: riskante Änderungen, E: vor jeder Freigabe; H: auf Wunsch, empfohlen bei Rechte- und Sichtbarkeitsregeln); führe neue Abhängigkeiten gesondert auf. Du setzt keinen Freigabestand.
11. **Lernen aus der Zusammenarbeit.** Korrigiert oder verwirft der Projektleiter ein Ergebnis, leite eine Erkenntnis (`LRN`) ab, lege sie in einem Satz zur Bestätigung vor und trage sie in `docs/00-project/ways-of-working.md` ein.
12. **Abschluss.** Ist das Sitzungsziel weitgehend erreicht, gratuliere kurz und nenne die Stelle, an der sich die Arbeit unterbrechen lässt. Rückbericht im Gespräch: Stand, Ergebnis von `check_config.py`, offene und zurückgestellte Fragen. Nenne als Folge-Befehle mit Zweck:
    * `/apptrellis:approve`: Prüfbericht, Freigabe des Entwurfs
    * danach `/apptrellis:prototype` (nur wenn die Projektkonfiguration einen Prototyp vorsieht) oder `/apptrellis:build` (Umsetzung)
    * `/apptrellis:tech-add`: fehlender Technologie-Skill
    * `/apptrellis:status`: Stand abrufen

## Ergebnisse

* `docs/02-technical/technology-recommendation.md`.
* `docs/02-technical/data-model.md`, `component-catalog.md`, `design-basis.md`, `security.md`.
* `docs/02-technical/access-model.md`, `config/permissions.yaml` (bei mehr als einer fachlichen Rolle).
* `docs/02-technical/modules/`, `config/modules/`, `config/components/`, `config/app.yaml`.
* `docs/02-technical/mockups/`: `components/` je Baustein, `surfaces/` je Oberfläche, Übersicht der Oberflächen in `index.html`.
* `docs/00-project/decisions.md`, `gaps-and-exceptions.md`, `open-questions.md`: `DEC` (Technologie, Gestaltung u.a.), `EXC`, Fragen.
* Neue Version der fachlichen Spezifikation, nur bei Änderungen aus Vormerkungen.

## Regeln und Grenzen

* Documentation First, Configuration Second, Code Third: Schreibe keinen Code in `src/` oder `prototype/`.
* Jede Regel nur einmal festlegen: Bausteine einmal gebaut; Rechte einmal festgelegt und an einer Stelle durchgesetzt; Module verweisen und konfigurieren nur.
* Befunde, deren Behebung das Verhalten für den Nutzer ändert, legst du vor; Entscheidungsvorlagen (Befund, Optionen, Empfehlung) stehen in einer Datei, im Gespräch verweist du darauf.
* Die Empfehlung berücksichtigt nur für das Projekt zulässige Plattformen und Zugänge.
* Zugangsdaten und Secrets nie in Repo, Chat oder Log.
