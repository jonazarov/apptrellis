# AppTrellis – KI-Umsetzung

Stand: 16.12.2026 (Freigabestand je Phasenschritt, fachliches Rollenkonzept, Mockup-Übersicht, Zweig je Change, Ort der Datenübernahme: 3.3, 3.4, 4 bis 7; davor Technologie-Skills ohne tagesaktuelle Angaben, 3.5; davor Token-Sparsamkeit Stufe 1 und 2: Startwerkzeug, Lesen nur nach Bedarf, eine Stelle je Angabe, 3.1 bis 3.6)

Dieses Dokument legt fest, wie das Konzept (`spec/concept.md`) technisch umgesetzt wird. Begriffe wie im Konzept, Abschnitt „Begriffe und Sprache“. Namen von Befehlen, Fachexperten, Dateien und Ordnern sind englisch, Inhalte deutsch.

# 1. Entscheidung

AppTrellis wird als Claude-Code-Plugin `apptrellis` mit einer schlanken Repo-Vorlage umgesetzt. Nutzer ist der Projektleiter; er führt auch die Gespräche mit Fachbereichen und lässt die KI dabei mitlaufen.

Das Plugin wird selbst nach „Documentation first“ entwickelt: Seine Spezifikation liegt im selben Repo, und aus ihr lässt sich das Plugin jederzeit neu schreiben (siehe 3.8). Der Kern ist plattformunabhängig; Claude Code ist die erste Plattform, Codex soll als zweite folgen (siehe 3.9).

Verworfen: reines Vorlagen-Repo (Verbesserungen erreichen bestehende Projekte nicht), eigene Anwendung auf Basis des Agent SDK (unverhältnismäßiger Aufwand), getrennte Anforderungsaufnahme über einen Agenten außerhalb des Projekts.

# 2. Bestandteile

| Bestandteil | Inhalt | Pflicht |
|---|---|---|
| Plugin `apptrellis` | Fachexperten, Befehle, Hooks, Mindestregeln, Sicherheits-Grundanforderungen, Regeln der Gesprächsführung, Dokumentvorlagen, Skripte | ja |
| Repo-Vorlage | Dokumentationsstruktur und Projektanweisungen | ja |
| Regelwerk-Profil | Je Projekt: Beschreibung eines zugeschalteten Regelwerks (siehe 3.7) | nur bei zugeschaltetem Regelwerk |

Grundsätze:
* Der Prozess liegt im Plugin und wird zentral gepflegt. Die Vorlage enthält nur, was je Projekt individuell wird.
* Das Plugin enthält keine Inhalte einer bestimmten Organisation und setzt kein Regelwerk voraus.

# 3. Plugin `apptrellis`

## 3.1 Aufbau

Plugin, Spezifikation und Dokumentation liegen in einem öffentlichen Repo `apptrellis` (GitHub-Nutzer `jonazarov`). Eine Version und ein Änderungsprotokoll gelten für alles; Spezifikation, Plugin und Dokumentation ändern sich im selben Pull Request.

```
apptrellis/                      Repo, zugleich Marketplace
├─ .claude-plugin/
│  └─ marketplace.json           Katalog für Claude Code, verweist auf ./plugin
├─ spec/                         Spezifikation des Plugins (siehe 3.8)
├─ tests/                        Unit-Tests der Hooks, Werkzeuge und des Abgleich-Skripts
├─ docs/                         Öffentliche Dokumentation deutsch und englisch (GitHub Pages)
└─ plugin/                       Wird bei der Installation kopiert
   ├─ CHANGELOG.md               Je Version: was sich ändert, was bestehende Projekte nachholen müssen (die Wurzel-README verweist darauf)
   ├─ .claude-plugin/plugin.json Name, Version (Adapter Claude Code)
   ├─ agents/                    Fachexperten, je eine Datei (Format der Plattform)
   ├─ skills/                    Befehle (`<befehl>/`) und Technologie-Skills (`tech-<name>/`), je ein Ordner mit SKILL.md
   ├─ hooks/hooks.json           Verdrahtung der Hooks (Ereignisse der Plattform)
   ├─ tools/                     Skripte der Hooks und Hilfen (Python), darunter check_config.py und approval.py (Freigabestand)
   ├─ rules/
   │  ├─ core-rules.md           Mindestregeln
   │  ├─ security-baseline.md    Sicherheits-Grundanforderungen
   │  ├─ conversation.md         Gesprächsführung: Eröffnung, Sitzungsziel, Folge-Befehle, allgemeine Anweisungen
   │  ├─ review.md               Maßstab der Prüfung für Prüfer: Befundschwelle, Schwere, Prüfumfang, Ende der Prüfung, Form des Prüfberichts
   │  ├─ review-step3.md         Maßstab in Schritt 3 der Phase 1
   │  ├─ findings.md             Koordinator: Prüfaufträge, Umgang mit Prüfbefunden
   │  ├─ coordination.md         Koordinator: Anforderung oder Entscheidung, zurückgestellte Fragen, Arbeitsweise lernen (siehe 3.2)
   │  ├─ delegation.md           Koordinator: Aufträge an Fachexperten
   │  ├─ agent-contract.md       Regeln für alle Fachexperten
   │  ├─ reading.yaml            Lesetabelle: welcher Befehl welche Regeldatei wann liest (siehe 3.3)
   │  └─ process-elements.yaml   Prozesselemente, ihre Varianten, Standard je Klasse, Untergrenzen je Schutzbedarf
   ├─ templates/                 Dokumentvorlagen, Prüflisten je Art des Ergebnisses und Repo-Vorlage
   ├─ evals/                     Prüffälle aus Fehlern in der Nutzung (siehe 3.8); liegen im Plugin, weil Claude Code sie nur dort ausführt
   └─ learnings/                 Aus Projekten übernommene Erkenntnisse zur Arbeitsweise (inbox/), Ergebnis der Konsolidierung
```

Für Codex kommen im selben Ordner `plugin/` das Manifest `.codex-plugin/plugin.json` sowie Fachexperten und Hook-Verdrahtung im Format von Codex hinzu (siehe 3.9).

Skripte sind in Python geschrieben, nicht als Shell-Skript (Git Bash ließ sich unter Windows nicht zuverlässig starten). Vorausgesetzt wird Python ab 3.10. Hooks nutzen nur die Standardbibliothek. Werkzeuge außerhalb der Hooks dürfen Zusatzpakete nutzen: PyYAML (z.B. `check_config.py`) sowie, für die Anonymisierung von Bildern und Excel-Dateien, weitere Pakete; `setup` prüft sie.

**Absicherung der Python-Voraussetzung:** Fehlt Python, dürfen die Hooks nicht unbemerkt wirkungslos werden. Deshalb gilt:

1. **Startaufruf der Hooks:** Jeder Eintrag in `hooks/hooks.json` ruft sein Skript über einen gemeinsamen Startaufruf. Er sucht den Interpreter in der Reihenfolge `python3`, `python`, `py -3` und nimmt nur einen, der tatsächlich startet und mindestens Version 3.10 meldet; Platzhalter wie der Microsoft-Store-Eintrag unter Windows zählen nicht. Den Exitcode des Skripts reicht er unverändert durch.
2. **Fail closed:** Findet der Startaufruf keinen geeigneten Interpreter, blockiert der Hook die Aktion, die er schützt (Exitcode für „blockieren“), mit dem Hinweis, Python ab 3.10 zu installieren und `/apptrellis:setup` erneut auszuführen. Ohne Python bleibt damit das Lesen möglich, geschützte Schreib- und Shell-Aktionen nicht.
3. **Bei Sitzungsbeginn:** Ein Hook „bei Sitzungsbeginn“ prüft dasselbe und meldet einen fehlenden oder zu alten Interpreter sofort, statt erst bei der ersten blockierten Aktion.
4. **Zu Beginn jedes Befehls:** Der Befehl ruft das Startwerkzeug `tools/brief.py` auf (3.3). Startet kein Python ab 3.10, bricht er mit Hinweis auf `/apptrellis:setup` ab, statt ohne Werkzeuge weiterzuarbeiten. Fehlende Zusatzpakete meldet das Startwerkzeug für Befehle, die sie nutzen.
5. **`setup`** nennt bei fehlendem Python den Installationsweg für das Betriebssystem (z.B. Windows: `winget install Python.Python.3.12`, macOS: Homebrew, Linux: Paketverwaltung) und bei fehlendem PyYAML `python -m pip install pyyaml`. Installiert wird nur nach Rückfrage.
6. Der Startaufruf ist ein kurzes Shell-Skript `hooks/run-hook.sh`, das Claude Code in Bash ausführt, unter Windows in Git Bash (DEC-007). Unter Windows ist deshalb Git for Windows mit Git Bash Voraussetzung; `setup` prüft es.

## 3.2 Koordination

* Die Hauptsitzung ist der Koordinator. Sie führt das Gespräch mit dem Projektleiter, liest den dokumentierten Stand und beauftragt Fachexperten.
* Jeder Fachexperte ist ein Subagent mit eigenem Modell und eigenen Werkzeugen. Er startet mit leerem Kontext. Der Koordinator übergibt ihm stets: Auftrag, relevante Dateien, geltende Regeln (einschließlich Regelentscheidungen und Ausnahmen), Projektkonfiguration.
* Ergebnisse eines Fachexperten sind Dateien im Repo. An den Koordinator geht nur eine Zusammenfassung zurück.
* Der leere Kontext ist die Grundlage der unabhängigen Prüfung.

**Gesprächsführung**
Der Koordinator ist der einzige Agent, der mit dem Projektleiter spricht; für ihn gilt `rules/conversation.md` (Konzept, Abschnitt „Gesprächsführung“). Ein Projekt kann die Anweisungen in `CLAUDE.md` überschreiben.
* **Eröffnung:** Jeder Phasen-Befehl beginnt mit zwei bis drei Sätzen: Phase, Ziel des Gesprächs, vorhandener Stand.
* **Sitzungsziel:** Danach fragt der Koordinator nach dem Ziel der Sitzung und schlägt Antworten vor, abgeleitet aus dem Stand (z.B. „Schritt 3 abschließen“, „Fachliche Spezifikation zur Freigabe bringen“). Ist das Ziel weitgehend erreicht, gratuliert er kurz und nennt die Stelle, an der sich die Arbeit unterbrechen lässt. Der Stand steht in den Dateien; eine neue Sitzung setzt dort auf.
* **Folge-Befehle:** Jeder Befehl endet mit einer kurzen Liste passender Folge-Befehle, je mit Zweck.
* **Allgemeine Anweisungen:** Nummerierung der Reaktionen („## ~1“), konkrete Rückfragen mit Antwortoptionen (einschließlich „Triff eine Annahme“, „Wähle passendste Option“, eigene Antwort; Unterbrechen jederzeit möglich), Dateipfade relativ zum Projektverzeichnis, formeller Ton, knappe Antworten, Schrittfolgen nur im Überblick.

**Aufträge an Fachexperten**
* **Pflichtlektüre:** Der Auftrag führt die zu lesenden Dateien als Pflichtlektüre auf („muss vollständig gelesen werden“), getrennt von Dateien, die nur zum Nachschlagen dienen. Der Rückbericht nennt die gelesenen Dateien. Fehlt eine Pflichtdatei, gibt der Koordinator den Auftrag zurück.
* **Eine Stelle je Angabe:** Die Pflichtlektüre aus dem Plugin (Regeln, Vorlagen) steht in der Datei des Fachexperten; der Auftrag führt nur die Dateien des Projekts, bei Prüfaufträgen die Prüfliste und vom Technologie-Skill die Punkte auf. Befehle wiederholen weder Regeln aus den Regeldateien noch Verbote, die ein Hook erzwingt. Abschnitte eines Befehls, die nur unter einer Bedingung gelten, können als eigene Datei im Ordner des Befehls liegen und werden erst dann gelesen. Die Form der Dokumente prüft `tools/check_docs.py`; die Dokumentkonventionen dienen zum Nachschlagen.
* **Schlank bleiben:** `scripts/check_budget.py` prüft Zeichenbudgets (je Befehl, Fachexperte, Regeldatei, Technologie-Skill und Punkt, Beschreibung im Kopf, Lektüre beim Start eines Befehls) und meldet Sätze, die in zusammen gelesenen Dateien doppelt stehen. Die Budgets stehen in `scripts/budgets.yaml`; sie werden nur bewusst angehoben. Die Prüfung läuft mit den Unit-Tests und in den Befehlen, die das Plugin weiterentwickeln (`tech-promote`, `learn-consolidate`). Eine Erkenntnis wird zuerst als Hook oder Werkzeug umgesetzt, nur sonst als Text.
* **Regeln für Fachexperten:** Jeder Fachexperte liest `rules/core-rules.md` und `rules/agent-contract.md`; diese Datei enthält die Regeln, die für alle Fachexperten gelten, und ersetzt für sie `coordination.md`. Die Dateien der Fachexperten wiederholen sie nicht.
* **Fortsetzen statt Neustart:** Für Iterationen am selben Ergebnis (z.B. Design-Varianten, Navigation, Nachbesserungen) setzt der Koordinator denselben Fachexperten mit einem kleinen Rückauftrag fort; dessen Kontext bleibt erhalten. Ausgenommen ist die unabhängige Prüfung: Sie startet immer mit leerem Kontext.
* **Parallel:** Voneinander unabhängige Aufträge startet der Koordinator parallel.
* **Prüfaufträge:** Sie sind neutral formuliert („Stelle fest, ob … freigabereif ist“), nie „Finde Fehler in …“. Der Auftrag nennt die Prüfliste und verweist auf `rules/review.md`. Eine Nachprüfung erhält nur die wesentlichen Befunde und die geänderten Stellen als Gegenstand.

**Regeln für den Koordinator**
* **Anforderung oder Entscheidung:** Nennt oder ändert der Projektleiter eine Anforderung, auch als Antwort auf eine Rückfrage, geht sie direkt in die fachliche bzw. technische Spezifikation (neue Version, Änderungsprotokoll), nicht ins Entscheidungsprotokoll. Betrifft sie in Phase 1 das WIE, kommt sie in `design-notes.md`; beim ersten Vorkommen weist der Koordinator darauf hin, dass solche Anforderungen in Phase 2 im Einzelnen erfasst werden. Eine `DEC` entsteht nur für Entscheidungen mit Alternativen, die nicht selbst Anforderung sind (siehe 5). Entscheidungen über Funktionen oder das Datenmodell legt der Koordinator einzeln vor: in die fachliche Spezifikation überführen oder als `DEC` belassen. Fachexperten erhalten dieselbe Anweisung.
* **Zurückgestellte Fragen:** „Später“ des Projektleiters heißt „zurückgestellt“, nicht „spätere Phase“. Der Koordinator greift zurückgestellte Fragen innerhalb der Phase wieder auf, sobald das Übrige geklärt ist. In eine spätere Phase verschiebt er nur auf ausdrückliche Entscheidung (`DEC`).
* **Prüfbefunde:** Befunde, deren Behebung das Verhalten für den Nutzer ändert, legt der Koordinator dem Projektleiter vor. Ohne Rückfrage behebt er nur Inkonsistenzen ohne fachliche Wirkung.
* **Ende der Prüfung:** „Keine wesentlichen Befunde“ nimmt der Koordinator als Ergebnis an; er beauftragt deshalb keine weitere Prüfung. Nach einer Behebung gibt es höchstens eine Nachprüfung; bleibt ein wesentlicher Befund offen, entscheidet der Projektleiter. Schritt 3 der Phase 1 läuft je Durchgang einmal vollständig; danach werden nur geänderte Stellen betrachtet.
* **Arbeitsweise lernen:** Ändert, korrigiert oder verwirft der Projektleiter ein Ergebnis oder die Arbeitsweise, leitet der Koordinator daraus eine Erkenntnis ab (`LRN`-ID: Anlass, Regel, Geltung „Projekt“ oder „allgemein“), legt sie in einem Satz zur Bestätigung vor und trägt sie in `docs/00-project/ways-of-working.md` ein. Bestätigte Erkenntnisse gelten ab sofort; die Datei ist Pflichtlektüre jedes Auftrags. Sie gehen den Vorgaben des Plugins vor, nie den Mindestregeln.
* **Entscheidungsvorlagen:** Befund, Optionen und Empfehlung stehen in einer Datei, bei Prüfbefunden im Prüfbericht (siehe 5). Im Gespräch verweist der Koordinator darauf.

## 3.3 Befehle (Skills)

| Befehl | Phase | Wirkung |
|---|---|---|
| `/apptrellis:setup` | 0 | Einordnung im Dialog (Zweck, Zielgruppe, Kostenrahmen, Projektklasse, Schutzbedarf, Vorgänger und Bestandsdaten; bei T und E Regelwerk und „Gibt es das schon?“); Projektkonfiguration festschreiben, anzeigen und auf Wunsch je Prozesselement abweichend festlegen; Dokumentationsstruktur anlegen; Regelwerk-Profil erzeugen und Erstabgleich; Zugänge (mit Eigentümer und Zulässigkeit für dieses Projekt) und lokale Programme prüfen; legt `apptrellis.yaml` über `tools/project_config.py init` an und den Abschnitt „Umgebungen“ in `project-profile.md` an |
| `/apptrellis:idea` | 1 | Fachliche Idee: zuhören; Kern- und unterstützende Features, fachliche Rollen und fachliche Lebenszyklen herauskristallisieren und bestätigen lassen (Vorlage mit Umfangsgrenzen), danach bei mehr als einer Rolle das fachliche Rollenkonzept (Matrix Rolle × Objekt × Operation, Sichtbarkeit, Abgrenzung; schlankste Fassung); Vollständigkeit und Konsistenz auf derselben Ebene prüfen, Übersicht mit Lücken und Widersprüchen sowie Blockdiagramme der Lebenszyklen vorlegen; Fundstellen per Gesamtvorschlag oder einzeln bearbeiten; fachliche Spezifikation ausarbeiten (User Stories). Nimmt auf Wunsch die Vorführung eines Altsystems auf (siehe 7.2). Pflegt Gesprächsnotizen, fachliche Spezifikation, Mockups der allgemeinen Richtung, Vormerkungen für Phase 2 und, bei einem Vorgänger, die Ist-Analyse |
| `/apptrellis:anonymize` | 1, alle | Screenshots und Daten aus `raw/` anonymisieren und unter `docs/01-functional/attachments/` ablegen |
| `/apptrellis:design` | 2 | Technischer Entwurf: Technologie-Empfehlung; Vormerkungen und Vermerke „Entscheidung im Entwurf“ aufgreifen; Datenmodell, Baustein-Katalog, Rechtemodell; Mockups der grundlegenden Bausteine zur Freigabe; Modul-Dokumentation und Konfiguration; Mockups aller Oberflächen je fachlichem Lebenszyklus mit Übersichtsseite: zuerst erhält der Projektleiter den Link zur Übersicht und entscheidet nach Stichproben, ob er selbst prüft oder die Prüfung einem Fachexperten überlässt, dann Freigabe; prüft die Konfiguration mit `check_config.py` |
| `/apptrellis:prototype` | 3 | Nur wenn die Projektkonfiguration es vorsieht (H: übersprungen; T: fragt nach). Zielumgebung klären (Eintrag im Abschnitt „Umgebungen“ von `project-profile.md`), Prototyp der Kernabläufe mit Musterdaten in `prototype/` bauen, Grundfunktionen prüfen; Ergänzungen zuerst in der fachlichen Spezifikation bzw. im Entwurf vorschlagen |
| `/apptrellis:build` | 4 | Test-System erfragen und im Abschnitt „Umgebungen“ von `project-profile.md` eintragen; Umgang mit dem Prototyp klären (neu aufbauen oder Code nach Prüfung übernehmen); Code und Tests nach freigegebenem Entwurf, einschließlich der Tests aus dem Rechtemodell; bei Bedarf Migrationsskript (siehe `migrate`) |
| `/apptrellis:migrate` | 4, 5 | Phase 4: Migrationsskript für Daten aus Altsystem oder anderen Systemen bauen und mit anonymisierten Daten testen. Phase 5: zur Ausführung zwischen Abnahme und Release bereitstellen, den Ort für Probelauf und Lauf mit echten Daten nennen oder erfragen (freigegebene Umgebung der Organisation), Probelauf-Bericht auswerten |
| `/apptrellis:decide` | Reifeentscheidung | Vorlage zu Nutzen, Sicherheit und Tauglichkeit in der Form der Projektkonfiguration; Ergebnis: reif, weitere Schleife (Phase 1, 2 oder 4; Phase 3, wenn die Projektkonfiguration einen Prototyp vorsieht) oder Abbruch |
| `/apptrellis:accept` | 5 | Prüfungen in fester Reihenfolge (Tests, Nutzertest, Härtungsprüfung; Härtung Pflicht bei T und E sowie ab Schutzbedarf `normal`, bei H auf Wunsch), Abnahme, Datenübernahme, Go-live-Punkte (bei E mit Rollback-Plan), Abgleich Dokumentation ↔ Code; Ergebnisse in `docs/04-release/` (Abnahme-Ergebnis, Go-live-Liste, Release-Log, Anwenderhilfe); Merge und Release-Tag immer nur nach Rückfrage und ausdrücklicher Bestätigung |
| `/apptrellis:change` | 6, 7 | Change (`CHG`, geführt in `docs/00-project/changes.md`) erfassen und einstufen: Bug, kleine Änderung, neue Anforderung, Upgrade sowie die Arten „Betrieb“ (Abhängigkeits-Updates, Benutzerdokumentation, Monitoring-Befunde) und „Stilllegung“ (Phase 7); die Einstufungstabelle gilt in allen Varianten einschließlich H. Legt beim Erfassen den Zweig `change/<CHG-ID>` an, auf dem Dokumentation, Konfiguration, Code und Freigaben des Change entstehen, und nennt andere offene Zweige; beauftragt den `change-classifier`; Abgleich der Grundlagen oberhalb der Schnellspur; Einstieg in Schnellspur (Bug, kleine Änderung), Regelweg (neue Anforderung, Umbau) oder Phase 1 (Upgrade). In der Schnellspur prüft allein der Koordinator, ob die geänderte Anforderung gegen bestehende verstößt; keine unabhängige Prüfung. Im Regelweg beauftragt er `spec-author` (Entwurf), `developer` (Code) und `tester` (Tests) und lässt über `approve` freigeben |
| `/apptrellis:approve` | alle | Gibt einen Phasenschritt frei (`tools/approval.py`): zurückgestellte Fragen zum Schritt aufgreifen: der Befehl hält an, bis sie geklärt sind; Freigabe trotz offener Frage nur, wenn der Projektleiter sie ausdrücklich in eine spätere Phase verschiebt (`DEC`); Prüfbericht einholen (soweit die Projektkonfiguration es vorsieht; sonst empfehlen, wenn Rechte- oder Sichtbarkeitsregeln betroffen sind; in Phase 3 ohne Prüfbericht); bei einer Revision der fachlichen Spezifikation Vollständigkeit durch den `requirements-reviewer` prüfen lassen; nach Behebung wesentlicher Befunde höchstens eine Nachprüfung der geänderten Stellen; setzt den Freigabestand `submitted` beim Zeigen der Freigabevorlage und `approved` nach ausdrücklicher Zustimmung; bei einem geänderten Schritt zeigt die Vorlage nur die geänderten Dateien |
| `/apptrellis:status` | alle | Phase, Projektkonfiguration mit Abweichungen, offene Fragen, Freigabestand je Phasenschritt (mit den seit der Freigabe geänderten Dateien), Fassungen von AppTrellis und Regelwerk |
| `/apptrellis:sync` | alle | Abgleich der Grundlagen: neue Fassung von AppTrellis oder Regelwerk? Was hat sich geändert, was ist nachzuholen, gibt es neue Widersprüche? Meldet Phasenschritte, die dem Projekt fehlen, und übernimmt auf Wunsch den Status aus den Dokumentköpfen in den Freigabestand (`tools/approval.py import-legacy`). Vermerkt den Abgleich über `tools/project_config.py mark-synced` |
| `/apptrellis:configure` | alle | Projektkonfiguration anzeigen und über `tools/project_config.py set` ändern (Prozesselement, Schutzbedarf, Klasse); nennt betroffene Projektergebnisse und legt das Nachziehen zur Entscheidung vor |
| `/apptrellis:tech-add` | alle | Neuen Technologie-Skill im Projekt anlegen (siehe 3.5) |
| `/apptrellis:tech-promote` | alle | Erprobten Technologie-Skill per Pull Request ins Plugin-Repo übernehmen |
| `/apptrellis:learn-promote` | alle | Erkenntnisse zur Arbeitsweise mit Geltung „allgemein“ verallgemeinern (ohne Projektinhalte und Personendaten), dem Projektleiter zeigen und per Pull Request nach `learnings/inbox/` im Plugin-Repo übernehmen; im Projekt als übernommen kennzeichnen |
| `/apptrellis:learn-consolidate` | nur im Plugin-Repo | Gesammelte Erkenntnisse zusammenführen, Gleiches vereinen, Widersprüche benennen; je Erkenntnis Vorschlag: Regel oder Vorlage ändern, als Möglichkeit erhalten, verwerfen. Ein Mensch entscheidet; übernommene Änderungen mit erhöhter Version und Eintrag in `plugin/CHANGELOG.md` |

Jeder Befehl beginnt mit demselben Schritt: Er ruft das Startwerkzeug `tools/brief.py start <befehl>` auf. Es prüft die Voraussetzungen (Projektkonfiguration, Zusatzpakete; 3.1, Absicherung), gibt den Stand in Kurzform aus (Konfiguration, die Prozesselemente des Befehls mit Variante und Inhalt, Freigabestand je Phasenschritt, offene und zurückgestellte Fragen, Lücken und Ausnahmen, Regelentscheidungen) und nennt die Leseliste. Fehlende Voraussetzungen meldet der Befehl, statt Annahmen zu treffen. Phasen-Befehle folgen danach der Gesprächsführung aus 3.2 (Eröffnung, Sitzungsziel); jeder Befehl endet mit Folge-Befehlen.

**Lesen nur nach Bedarf.** Eine Regel, ein Register oder ein Skill gelangt nur dort in den Kontext, wo er gebraucht wird:
* Die Lesetabelle `rules/reading.yaml` legt je Befehl fest, welche Regeldateien der Koordinator zu Beginn liest, welche erst vor dem ersten Auftrag an einen Fachexperten (`delegation.md`), welche erst vor einem Prüfauftrag oder bei einem Prüfbericht (`findings.md`) und welche nur zum Nachschlagen dienen. Befehle nennen Regeldateien nicht selbst als Pflichtlektüre.
* Die Register unter `docs/00-project/` und `rules/process-elements.yaml` liest der Koordinator nicht vorab; ihr Stand steht in der Ausgabe des Startwerkzeugs. `ways-of-working.md` liest er vollständig, sobald sie Einträge hat.
* Voraussetzungen, die einen Befehl beenden (z.B. fehlende Konfiguration, übersprungene Phase, gleiche Fassung), werden vor dem Lesen geprüft.
* Das Plugin arbeitet ohne `spec/`: Kein Befehl eines Projekts liest die Spezifikation. Nur die Befehle, die im Plugin-Repo laufen, lesen dort die betroffenen Bestandteile.

## 3.4 Fachexperten (Subagents)

| Fachexperte | Aufgabe | Modellklasse | Schreibrechte |
|---|---|---|---|
| `requirements-organizer` | Sortieren, kategorisieren, nach fachlicher Rolle ordnen, als User Stories formulieren, IDs vergeben | mittel | Entwurf der fachlichen Spezifikation |
| `requirements-reviewer` | Lücken, Unklarheiten, Widersprüche; Abhängigkeit Muss von Soll; bei Revisionen Vollständigkeit gegen Gesprächsnotizen und Vorversion | mittel | nur Bericht |
| `requirements-engineer` | Kern- und unterstützende Features, fachliche Rollen und fachliche Lebenszyklen vorrangig aus den Gesprächsnotizen ableiten; aus den bestätigten Lebenszyklen das fachliche Rollenkonzept in der schlanksten Fassung, auf hoher fachlicher Ebene und im Umfang der Vorlage (eine vorhandene fachliche Spezifikation nur zum Abgleich); Übersicht mit Lücken und Widersprüchen; Gesamtvorschlag zu deren Auflösung; Ablauf mit Kontext, Systeme, Zielbild; Ist-Analyse eines Vorgängers; Methodenkasten einschließlich Event Storming | hoch | Entwürfe |
| `lifecycle-modeler` | Blockdiagramme der fachlichen Lebenszyklen (Diagramm als Text im Repo, alle in einer Übersicht, je mit Tabelle Stufe × Rolle), Kennzeichnung lückenhafter Stellen; bei Bedarf Ablaufdiagramm für einen Ablauf über mehrere Objekte | mittel | Abschnitt Lebenszyklen in `features-roles-lifecycles.md` |
| `solution-architect` | Phase 2: Bereitstellungsweg, Vergleich der Plattformen, Kosten gegen den Kostenrahmen | hoch | Technologie-Empfehlung |
| `technology-expert` | Bewertung je Plattform; Fachwissen je Technologie als Skill (siehe 3.5) | mittel | Bericht, Entwurf eines Technologie-Skills |
| `rules-expert` | Implizite Anforderungen; Erstabgleich und Abgleich mit dem Regelwerk; Abweichungen und Widersprüche benennen | mittel | Regelwerk-Profil, `rule-decisions.md`, Bericht |
| `design-advisor` | Gestaltungsrichtungen als Mockups, wenn kein Regelwerk ein Design vorgibt; daraus die Design-Grundlage | mittel | Mockups, Design-Grundlage (Entwurf) |
| `mockup-builder` | Phase 1: Mockups der allgemeinen Richtung; Nachbau von Screenshots mit erfundenen Daten | mittel | Mockups (fachlich) |
| `ui-designer` | Phase 2: Mockups der grundlegenden Bausteine und Komponenten, danach Mockups aller Oberflächen je fachlichem Lebenszyklus, ausschließlich aus freigegebenen Bausteinen und gemäß Konfiguration, mit Übersichtsseite `index.html` | mittel | Mockups (Entwurf) |
| `access-designer` | Phase 2: Rechtemodell aus dem fachlichen Rollenkonzept und den Berechtigungen der fachlichen Spezifikation: Berechtigungsmatrix je technischer Rolle, Sichtbarkeitsbereiche, zentrale Rechte-Konfiguration, Testfälle je Rolle, Objekt und Operation | hoch | Rechtemodell, `config/permissions.yaml`, Testfälle in `access-model.md` |
| `anonymizer` | Baut und startet die Anonymisierungsskripte; sieht bei Daten nur die Struktur | mittel | `attachments/`; Pseudonymtabelle in `raw/` nur über das Skript |
| `prototype-developer` | Phase 3: Prototyp der Kernabläufe mit Musterdaten | mittel | `prototype/` |
| `tester` | Unit- und Oberflächentests; Tests aus dem Rechtemodell | mittel | Tests |
| `user-tester` | Spielt per Browser einen ungeschickten Anwender (Standard bei Klasse E) | mittel | nur Bericht |
| `spec-author` | Phase 2: Datenmodell, Baustein-Katalog, Modul-Dokumentation, Konfiguration; arbeitet die Entscheidungen zu den Vormerkungen aus Phase 1 ein | hoch | technische Spezifikation |
| `developer` | Phase 4: Bausteine, Zugriffsschicht und Code nach freigegebenem Entwurf; prüft und korrigiert übernommenen Prototyp-Code | mittel | Code |
| `migration-expert` | Vergleich Quell- und Zielstruktur, Migrationsskript mit Probelauf | mittel | `migration/` |
| `independent-reviewer` | Unabhängige Prüfung vor einer Freigabe; Härtungsprüfung | hoch | nur Bericht |
| `drift-checker` | Abgleich Dokumentation ↔ Code; Module am Baustein-Katalog vorbei; Datenzugriffe an der Zugriffsschicht vorbei | mittel | nur Bericht |
| `change-classifier` | Bug / kleine Änderung / neue Anforderung / Upgrade / Betrieb / Stilllegung | niedrig | nur Bericht |

Für jeden Fachexperten, der prüft, gilt `rules/review.md` (Konzept, „Maßstab der Prüfung“): `requirements-reviewer`, `independent-reviewer`, `drift-checker`, `user-tester`, `rules-expert` beim Abgleich. Für `requirements-engineer` und `lifecycle-modeler` gilt bei der Übersicht der Lücken und Widersprüche in Phase 1 der Maßstab in der Form von `rules/review-step3.md`. Dort unterscheidet er Fundstellen, die der Projektleiter klären muss, von solchen, die sich beim Ausarbeiten mit einer gekennzeichneten Annahme schließen lassen. Der `requirements-reviewer` mit leerem Kontext ist der Prüf-Experte des Konzepts bei der Vollständigkeit von Revisionen der fachlichen Spezifikation.

Modellklassen: hoch = Opus, mittel = Sonnet, niedrig = Haiku. Die Zuordnung steht je Fachexperte in dessen Datei (`model`) und ist dort mit einer Zeile änderbar. Sie ist ein Vorschlag und wird im Durchlauf erprobt.

Fachexperten, die Mockups oder Oberflächen liefern (`design-advisor`, `mockup-builder`, `ui-designer`, `prototype-developer`), rendern ihr Ergebnis im Browser und prüfen es anhand eines Screenshots gegen den Auftrag (Inhalte, Zuordnungen, Beschriftungen), bevor sie berichten. Der Rückbericht nennt, was geprüft wurde.

## 3.5 Technologie-Skills

Rolle und Wissen sind getrennt: Es gibt einen Technologie-Experten, das Fachwissen liegt je Technologie in einem eigenen Skill (z.B. Power Platform, Teams, Docker, HubSpot, Python, React). Dadurch steht das Wissen allen Fachexperten zur Verfügung.

Ein Technologie-Skill fasst die öffentliche Dokumentation nicht zusammen. Er hält fest, was in keiner Dokumentation steht: wie die Methode von AppTrellis auf dieser Plattform umgesetzt wird (Punkte 3 bis 7), dazu eine dauerhafte Einschätzung (Punkt 1) und ein Quellenverzeichnis (Punkt 2). Was die offizielle Dokumentation erklärt, wird verlinkt statt nacherzählt; aufgenommen wird es nur, soweit es für die Punkte 3 bis 7 eine Grenze oder einen Fallstrick bildet. Begründung: Das Wissen ist so für alle Fachexperten gleich und geprüft, das Lesen einzelner Punkte ist billiger als eine wiederholte Recherche, und der Skill veraltet nicht mit jeder neuen Version.

**Inhalt eines Technologie-Skills**
1. Einsatzgebiet, grundsätzliche Stärken und Grenzen, Art des Lizenzmodells und Kostentreiber, Eignung nach Projektklasse. Keine tagesaktuellen Angaben (siehe unten).
2. Quellenverzeichnis: Verweise auf die offizielle Dokumentation und Entwicklerdokumentation, je Verweis die Frage, die er beantwortet; ausdrücklich die Quellen für Preise und Lizenzbedingungen, Versionen und Unterstützungszeiträume sowie Sicherheitshinweise.
3. Zugangsprüfung: welche Werkzeuge und Zugangsdaten zu Beginn abzufragen sind.
4. Vorgaben für Prototyp, Entwicklung und Test auf dieser Plattform.
5. Bausteine: wie der Baustein-Katalog auf dieser Plattform umgesetzt wird (wiederverwendbare Komponenten, Konfiguration je Modul) und woran der `drift-checker` Einzelstücke erkennt.
6. Rechtemodell: wie die zentrale Zugriffsschicht auf dieser Plattform umgesetzt wird und woran der `drift-checker` Zugriffe an ihr vorbei erkennt.
7. Schemaänderungen und Rollback auf dieser Plattform.

Angaben einer Organisation (Umgebungen, Konventionen, vorhandene Lizenzen) stehen im Regelwerk-Profil, projektbezogene Angaben in der Projektdokumentation, nicht im Skill.

**Nutzung**
* Der Koordinator ermittelt die infrage kommenden Technologien und übergibt dem beauftragten Fachexperten die passenden Skills.
* Der Auftrag nennt die Inhaltspunkte, die der Fachexperte braucht (z.B. Test: 4; Bausteine und Rechtemodell: 5 und 6; Schemaänderungen: 7; Bewertung: alle); gelesen werden nur diese (`tools/brief.py tech`).
* Die Beschreibung im Kopf eines Skills steht in jeder Sitzung im Kontext; sie ist deshalb kurz (höchstens etwa 200 Zeichen: Technologie, Stichworte, Abgrenzung).
* Für einen Plattformvergleich startet er den Technologie-Experten mehrfach parallel, je einmal pro Technologie.
* Fehlt ein Skill, schlägt der Koordinator `/apptrellis:tech-add` vor, statt ohne Fachwissen zu arbeiten.
* Reicht ein Skill für eine Frage nicht aus, schlägt der Fachexperte in den Quellen aus Punkt 2 nach; eine freie Websuche nur, wenn Punkt 2 keine passende Quelle nennt. Die Lücke meldet er im Rückbericht; sie wird wie andere Verbesserungen ins Plugin zurückgeführt.

**Tagesaktuelle Angaben**

Preise und Lizenzbedingungen, aktuelle Versionen und Unterstützungszeiträume sowie Sicherheitshinweise stehen nicht im Skill, weil sie schneller veralten, als ein Skill gepflegt wird. Sie werden dort recherchiert, wo eine Entscheidung auf ihnen beruht, über die Quellen aus Punkt 2:
* Technologie-Empfehlung (Phase 2): Lizenz, Preise und unterstützte Versionen der Kandidaten (`technology-expert`, `solution-architect`).
* Entwicklung (`build`): vor dem ersten Code einer Technologie im Projekt und vor jeder neuen Abhängigkeit die festzuschreibende Version und offene Sicherheitshinweise.

Das Ergebnis steht mit Quelle und Abrufdatum in der Projektdokumentation (Technologie-Empfehlung bzw. technische Spezifikation), nicht im Skill.

**Lebenszyklus (zweistufig)**

| Stufe | Ort | Befehl | Zweck |
|---|---|---|---|
| 1. Anlegen | Im Projekt unter `.claude/skills/` | `/apptrellis:tech-add` | Fragt die Punkte ab, recherchiert die Dokumentation, legt den Skill nach Vorlage an, lässt ihn prüfen. Sofort nutzbar, wird am Projekt erprobt. |
| 2. Übernehmen | Im Plugin-Repo | `/apptrellis:tech-promote` | Erstellt einen Pull Request mit erhöhter Versionsnummer. Den Merge bestätigt ein Mensch. Danach wird die Projektkopie entfernt. |

Hintergrund: Das im Projekt installierte Plugin ist eine Kopie; Änderungen daran gingen bei der nächsten Aktualisierung verloren. Dasselbe Verfahren gilt für andere Verbesserungen am Plugin, die in einem Projekt entstehen.

### 3.5.1 Initiale Ausstattung an Skills
In der ersten Version des Plugins sollen Technologie-Skills für folgende Technologien vorgehalten werden:
* Python
* PowerShell
* Microsoft Power Apps
* Microsoft Power Automate
* Microsoft Power BI
* Microsoft Teams Apps
* Atlassian REST API
* Atlassian Automatisierungen
* Node.js
* TypeScript
* React
* HubSpot
* Docker

## 3.6 Projektklassen und Projektkonfiguration

Klasse (H – Hobby, T – Tool, E – Enterprise) und Schutzbedarf (`low`, `normal`, `high`) legen den Standard fest; maßgeblich ist die Projektkonfiguration `apptrellis.yaml` im Wurzelverzeichnis des Repos.

```yaml
class: H
protection: low
elements:
  rulebook: H
  requirements: H
  design-directions: H
  technology-recommendation: H
  technical-design: E     # abweichend, DEC-004
  design-mockups: H       # alle Oberflächen; "reduced" = nur Kernansichten und Baustein-Mockups
  prototype: H            # H = wird übersprungen
  maturity-decision: H
  independent-review: H
  tests: H
  acceptance: H
  operations: H
synced:
  apptrellis: 1.2.0
  rulebook: none
```

* `rules/process-elements.yaml` im Plugin beschreibt je Prozesselement die Varianten H, T und E, den Standard je Klasse und die Untergrenzen je Schutzbedarf. Der Umfang steht damit an einer Stelle, nicht in den einzelnen Befehlen. Befehle lesen die Datei nicht selbst; `tools/brief.py` gibt Variante und Inhalt der Prozesselemente aus.
* `/apptrellis:setup` legt `apptrellis.yaml` aus Klasse und Schutzbedarf über `tools/project_config.py init` an, zeigt sie als Tabelle (Prozesselement, Variante, Inhalt) und fragt nach Abweichungen.
* Jede Abweichung vom Standard der Klasse trägt einen Vermerk mit `DEC`-ID. Eine Variante unterhalb der Untergrenze des Schutzbedarfs verlangt eine `EXC`-ID. Dasselbe gilt für eine Schutzbedarfsstufe unterhalb des Merkmals der Daten (z.B. `low` trotz personenbezogener Daten); der Eintrag in `gaps-and-exceptions.md` nennt einen Überprüfungsanlass.
* `design-mockups` kennt neben H, T und E den Wert `reduced` (nur Kernansichten und Baustein-Mockups); er ist immer eine Abweichung mit `DEC`-ID.
* Jeder Befehl liest die Projektkonfiguration und lässt aus, was sie nicht vorsieht. Jeder Fachexperte erhält sie im Auftrag.
* Die Datei wird nur über `tools/project_config.py` geschrieben (Hook auf Schreibzugriff): `init` (durch `setup`), `set` (durch `configure`), `mark-synced` (durch `sync`, vermerkt `synced`). Inhaltlich ändert nur `/apptrellis:configure` die Konfiguration. Der Befehl vergleicht den Bestand mit der neuen Festschreibung, listet die betroffenen Projektergebnisse und legt vor: jetzt nachziehen, später oder bewusst nicht. Die Entscheidung wird in `decisions.md` protokolliert; bei „später“ entsteht ein Eintrag in `gaps-and-exceptions.md`.

## 3.7 Regelwerk

**Zuschalten.** `/apptrellis:setup` fragt bei T und E nach einem Regelwerk. Wird eines angegeben (Repo, Ordner oder Dokumente), erzeugt der `rules-expert` das Regelwerk-Profil `docs/00-project/rulebook-profile.md`:
1. Quelle und Fassung (Version oder Commit),
2. wo die verbindlichen Regeln und wo die Angebote stehen,
3. welche Vorlagen das Regelwerk ins Repo bringt und wie,
4. welche Skills und Prüf-Agenten des Regelwerks welchen Schritt ergänzen oder ersetzen,
5. Vorgaben zu Design, Technologie und Kennzeichnungen,
6. ob das Modell echte Personendaten sehen darf (steuert die Anonymisierung von Screenshots und die Zulässigkeit der Vorführung eines Altsystems).

Das Profil gibt der Projektleiter frei. Ohne Regelwerk gibt es kein Profil; es gelten `rules/core-rules.md` und `rules/security-baseline.md`.

**Erstabgleich.** Der `rules-expert` stellt Regel für Regel gegenüber und trägt das Ergebnis in `docs/00-project/rule-decisions.md` ein:

| Fall | Eintrag | Rückfrage |
|---|---|---|
| Regelwerk strenger | Vermerk, strengere Regel gilt | nein |
| Regelwerk lockerer | Vermerk, Regel von AppTrellis gilt | nein |
| Echter Widerspruch | beide Regeln im Wortlaut, Entscheidung, Begründung, Geltungsbereich, Datum | ja, der Projektleiter entscheidet; die betroffene Arbeit ruht |

**Abgleich der Grundlagen.** `apptrellis.yaml` hält fest, mit welcher Fassung von AppTrellis und des Regelwerks zuletzt abgeglichen wurde. `/apptrellis:sync` vergleicht mit der aktuellen Fassung (AppTrellis: `plugin/CHANGELOG.md`; Regelwerk: Änderungen seit dem vermerkten Stand) und legt vor: Änderungen, Nachholbedarf, neue Widersprüche. Der Projektleiter entscheidet: jetzt, später oder bewusst nicht; die Entscheidung wird protokolliert. `/apptrellis:change` ruft `sync` oberhalb der Schnellspur selbst auf.

Bringt das Regelwerk ein eigenes Plugin mit, wird es neben `apptrellis` installiert.

## 3.8 Spezifikation des Plugins (Documentation first)

Für das Plugin gilt dasselbe wie für Projekte: erst Dokumentation, dann Umsetzung. Ziel ist, dass das Plugin aus seiner Spezifikation jederzeit neu geschrieben werden kann.

| AppTrellis-Projekt | Plugin |
|---|---|
| Fachliche Spezifikation (WAS) | `spec/concept.md` (Konzept) |
| Technische Spezifikation (WIE) | `spec/implementation.md` (dieses Dokument) |
| Modul-Dokumentation und Konfiguration | `spec/components/`: je Befehl, Fachexperte, Regeldatei, Vorlage, Hook und Technologie-Skill (`skills/`, `SKL-nn`) eine Datei |
| Code | `plugin/` |
| Tests | `tests/` (Unit-Tests der Hooks, Werkzeuge und Skripte), `plugin/evals/` (Prüffälle aus Fehlern) |

```
spec/
├─ concept.md            Konzept
├─ implementation.md     KI-Umsetzung
├─ evolution.md          Weiterentwicklung: Ideen, zurückgestellte Varianten
├─ platforms.md          Zuordnung der Plattformbegriffe je Plattform (siehe 3.9)
├─ components/           Spezifikation je Bestandteil
├─ decisions.md          Entscheidungen zum Plugin (DEC)
└─ traceability.md       Konzept-Abschnitt → Bestandteil → Datei in plugin/ → Test bzw. Fall
```

Regeln:
* **Je Bestandteil eine Spezifikation:** Zweck, Auslöser, Eingaben, Ablauf, Ergebnisse, geltende Regeln, Modellklasse, Grenzen.
* **Wortlaut nur, wo er zählt:** Zwingende Formulierungen (z.B. Mindestregeln, Maßstab der Prüfung) stehen wörtlich in der Spezifikation; sonst wird beschrieben, nicht wörtlich vorgegeben. Ein Neubau ist damit gleichwertig, nicht textgleich.
* **Abnahme:** Jede Bestandteil-Spezifikation nennt im Abschnitt „Abnahme“ prüfbare, plattformunabhängige Kriterien. Hooks, Werkzeuge und Skripte werden durch Unit-Tests unter `tests/` abgenommen. Befehle, Fachexperten, Regeln, Vorlagen und Technologie-Skills werden in der Nutzung erprobt; eine vollständige Sammlung von Prüffällen (Evals) wird nicht vorgehalten (DEC-002).
* **Fälle aus Fehlern:** Zeigt die Nutzung ein Fehlverhalten, das weder Hook noch Werkzeug verhindern kann, entsteht mit der Korrektur genau ein Prüffall unter `plugin/evals/<ID>/<fall>/`, der es nachstellt (Aufbau: `plugin/evals/README.md`). Kann ein Hook oder Werkzeug es verhindern, wird stattdessen dieser gebaut und durch einen Unit-Test belegt.
* **Rückweg aus der Nutzung:** Fehler im Plugin und Erkenntnisse zur Arbeitsweise gelangen über `/apptrellis:learn-promote` in den Eingang `plugin/learnings/inbox/` und werden mit `/apptrellis:learn-consolidate` verarbeitet; erprobte Technologie-Skills über `/apptrellis:tech-promote`.
* **Abgleich:** Ein Skript prüft, dass jede Datei in `plugin/` auf ihre Spezifikation verweist und umgekehrt, und meldet fehlende oder verwaiste Teile.
* **Änderungsweg:** Erst `spec/`, dann `plugin/` und `docs/`, dazu `plugin/CHANGELOG.md`. Das gilt auch für Ergebnisse von `learn-consolidate` und `tech-promote`.
* **Sprache:** `spec/` deutsch, `docs/` deutsch und englisch; Datei- und Ordnernamen englisch.

## 3.9 Plattformen

Die Spezifikation verwendet nur Plattformbegriffe (z.B. „Fachexperte mit Modellklasse hoch“, „Rückfrage mit Optionen“). `spec/platforms.md` übersetzt sie je Plattform in Dateiformate, Werkzeuge und Modelle.

| Teil | Plattformunabhängig | Je Plattform (Adapter) |
|---|---|---|
| Regeln, Maßstab der Prüfung, Vorlagen, Prüflisten | ja | – |
| Python-Werkzeuge (`check_config.py`, Anonymisierung) | ja | – |
| Befehle (Skills, `SKILL.md`) | Inhalt | Werkzeugnamen, Aufrufsyntax |
| Fachexperten | Auftrag und Inhalt | Dateiformat (Claude Code: Markdown; Codex: TOML), Modellname je Modellklasse |
| Hooks | Prüflogik in Python | Ereignisnamen und Verdrahtung |
| Manifest, Marketplace, Projektvorlage | – | `.claude-plugin/` bzw. `.codex-plugin/`; `CLAUDE.md` bzw. `AGENTS.md` |

* Claude Code wird zuerst gebaut; Kern und Adapter sind von Anfang an getrennt. Codex folgt, wenn der Kern stabil ist.
* Fehlt einer Plattform ein Gegenstück (z.B. Rückfrage mit Auswahloptionen, Modell je Subagent), gilt eine in `spec/platforms.md` dokumentierte Ersatzlösung, etwa Optionen als nummerierte Liste.
* Einen Adapter kann bauen, wer die Plattform nutzt: aus `spec/` und `spec/platforms.md`, mit dem Modell der Plattform. Er ist gleichwertig, wenn er die Abnahme-Abschnitte der Bestandteil-Spezifikationen erfüllt und ein Durchlauf an einem Beispielprojekt (Phase 0 bis 5) gelingt; der Pull Request ins Plugin-Repo nennt, was geprüft wurde und was auf der Plattform durch eine Ersatzlösung abgedeckt ist.

# 4. Repo-Vorlage

```
<anwendung>/
├─ CLAUDE.md                       Projektanweisungen: Zweck, Arbeitsweise, Verweis auf AppTrellis
├─ .claude/settings.json           Plugin-Eintrag, Sperrregeln
├─ apptrellis.yaml                 Projektkonfiguration: Klasse, Schutzbedarf, Variante je Prozesselement, Fassungen
├─ .gitignore                      schließt raw/ aus
├─ docs/
│  ├─ 00-project/
│  │  ├─ project-profile.md        Einordnung: Zweck, Zielgruppe, Kostenrahmen, Vorgänger, Zugänge; Abschnitt „Umgebungen“ (Test-System, Zielumgebung des Prototyps, Hosts)
│  │  ├─ approvals.yaml            Freigabestand je Phasenschritt; schreibt nur tools/approval.py, entsteht mit der ersten Freigabe
│  │  ├─ decisions.md              Entscheidungsprotokoll
│  │  ├─ open-questions.md
│  │  ├─ changes.md                Changes (`CHG`): Erfassung, Einstufung, Art, Stand
│  │  ├─ ways-of-working.md        Erkenntnisse zur Arbeitsweise des Projektleiters (LRN), gelten für die folgende Bearbeitung
│  │  ├─ rulebook-profile.md       nur mit Regelwerk
│  │  ├─ rule-decisions.md         Abweichungen und Widersprüche zum Regelwerk
│  │  └─ gaps-and-exceptions.md    Lücken und befristete Ausnahmen
│  ├─ 01-functional/
│  │  ├─ intake-notes.md           Gesprächsnotizen: Grundlage der Vollständigkeitsprüfung
│  │  ├─ requirements.md           Fachliche Spezifikation: Features, Rollen, fachliche Lebenszyklen, Anforderungen, Berechtigungen
│  │  ├─ features-roles-lifecycles.md  Ergebnis Schritt 2 und 3: Features, fachliche Rollen, Lebenszyklen mit Blockdiagrammen, Rollenkonzept
│  │  ├─ design-notes.md           Vormerkungen für Phase 2: Anforderungen an das WIE
│  │  ├─ legacy-analysis.md        optional: Ist-Analyse eines Vorgängers
│  │  ├─ mockups/                  Mockups der allgemeinen Richtung
│  │  └─ attachments/              anonymisierte Screenshots und Daten
│  ├─ 02-technical/
│  │  ├─ technology-recommendation.md
│  │  ├─ data-model.md
│  │  ├─ design-basis.md
│  │  ├─ component-catalog.md      Bausteine und Regeln mit Geltungsbereich
│  │  ├─ access-model.md           Rechtemodell: Berechtigungsmatrix, Sichtbarkeitsbereiche; nur bei mehr als einer fachlichen Rolle
│  │  ├─ security.md               Sicherheitsanforderungen
│  │  ├─ modules/                  Dokumentation je Modul
│  │  └─ mockups/                  Mockups je Baustein und je Oberfläche, geordnet nach fachlichem Lebenszyklus; index.html als Übersicht der Oberflächen
│  ├─ 03-review/                   Prüfberichte mit Entscheidungsvorlagen, Abgleich
│  └─ 04-release/                  Phase 5
│     ├─ acceptance.md             Abnahme-Ergebnis
│     ├─ go-live.md                Go-live-Liste; bei E mit Rollback-Plan
│     ├─ release-log.md            Release-Log
│     └─ user-help/                Hilfe für Anwender
├─ config/                         Konfiguration: allgemein (app.yaml), Rechte (permissions.yaml), je Baustein (components/), je Modul (modules/)
├─ raw/                            Originale mit echten Daten; nie im Repo
├─ migration/                      Migrationsskript und Probelauf-Berichte
├─ prototype/
├─ src/
└─ tests/
```

Bringt ein Regelwerk eigene Fassungen von `CLAUDE.md` und `.claude/settings.json` mit, gehen diese vor; AppTrellis ergänzt sie nur. Die Automatisierung für das Release gehört nicht zur Vorlage: Sie hängt von Technologie und Regelwerk ab und wird in Phase 4 eingerichtet.

# 5. Konventionen für Dokumente

* **Freigabestand:** Freigegeben wird je Phasenschritt. Der Stand steht in `docs/00-project/approvals.yaml`, je Schritt: `status: submitted | approved`, Datum, optional Bezug (z.B. `CHG`-ID) und die freigegebenen Dateien mit Prüfsumme ihres Inhalts (SHA-256, Zeilenenden vereinheitlicht). Ein Schritt ohne Eintrag ist offen; weicht eine Datei eines freigegebenen Schritts von ihrer Prüfsumme ab, kommt eine Datei im Umfang hinzu oder fehlt eine, gilt der Schritt als geändert. Die Datei schreibt nur `tools/approval.py`; nur `/apptrellis:approve` ruft es mit `submit` (beim Zeigen der Freigabevorlage) und `approve` (nur nach ausdrücklicher Zustimmung des Projektleiters) auf. Im Text heißen die Stände deutsch: offen, zur Freigabe vorgelegt, freigegeben, geändert.
* **Phasenschritte:** Kennungen, Umfang und Tore stehen als Tabelle in `tools/approval.py` (`approval.py steps` gibt sie aus):

  | Kennung | Phase | Schritt | Umfang | Tor |
  |---|---|---|---|---|
  | `functional-basis` | 1 | Features, Rollen, Lebenszyklen, Rollenkonzept (Schritte 2 bis 4) | `docs/01-functional/features-roles-lifecycles.md` | – |
  | `functional-mockups` | 1 | Mockups der allgemeinen Richtung | `docs/01-functional/mockups/**` | – |
  | `functional-spec` | 1 | Fachliche Spezifikation | `docs/01-functional/requirements.md`, `features-roles-lifecycles.md` | ja |
  | `technology` | 2 | Technologie-Empfehlung | `docs/02-technical/technology-recommendation.md` | – |
  | `design-foundation` | 2 | Grundlagen | `data-model.md`, `component-catalog.md`, `design-basis.md`, `security.md`, `access-model.md` unter `docs/02-technical/`; `config/app.yaml`, `config/permissions.yaml`, `config/components/**` | – |
  | `component-mockups` | 2 | Baustein-Mockups | `docs/02-technical/mockups/components/**` | – |
  | `modules` | 2 | Module | `docs/02-technical/modules/**`, `config/modules/**` | – |
  | `surface-mockups` | 2 | Oberflächen-Mockups | `docs/02-technical/mockups/surfaces/**`, `docs/02-technical/mockups/index.html` | – |
  | `design` | 2 | Technischer Entwurf gesamt | Umfang von `design-foundation` und `modules` | ja |

  Der Umfang jedes Schritts steht fest. Mockups, die noch direkt in `docs/02-technical/mockups/` liegen (frühere Ablage), gehören zu keinem Schritt; das Werkzeug meldet sie, `/apptrellis:sync` verschiebt sie. Ein Tor verlangt seine Pflichtdateien (`functional-spec`: `requirements.md`; `design`: `data-model.md`, `component-catalog.md`, `design-basis.md`, `security.md`; `access-model.md`, sobald es oder `config/permissions.yaml` existiert). Changes der Phase 6 geben die betroffenen Schritte mit Bezug auf die `CHG`-ID erneut frei; der Stand des Change steht in `changes.md`. Ein Eintrag wird bei erneuter Freigabe überschrieben; die Geschichte steht in Git.
* **Bestehende Projekte:** Hat ein Schritt keinen Eintrag, gilt für seine Dokumente der Status im Kopf (`status: draft | submitted | approved`) weiter. Neu gesetzt wird ein Kopfstatus nicht mehr; er entfällt, wenn das Dokument bearbeitet wird.
* **IDs:** Anforderungen `REQ-001`, Entscheidungen `DEC-001`, offene Fragen `OQ-001`, Regelentscheidungen `RD-001`, Ausnahmen `EXC-001`, Changes `CHG-001` (geführt in `docs/00-project/changes.md`), Erkenntnisse zur Arbeitsweise `LRN-001`. Spezifikation, Konfiguration, Code und Tests nennen die zugehörige `REQ`-ID.
* **Aufbau:** Jedes Dokument beginnt nach dem Kopf mit einem Überblick in wenigen Sätzen und einem Inhaltsverzeichnis mit Sprungmarken; der Inhalt folgt vom Allgemeinen zum Besonderen. Das Änderungsprotokoll steht am Ende.
* **Kopf und Versionen:** Markdown-Dokumente tragen im Kopf Version und Datum; jede Änderung an einem Dokument eines freigegebenen Schritts erhält eine neue Version mit Eintrag im Änderungsprotokoll. Mockups (HTML) und Dateien unter `config/` tragen weder Status noch Version.
* **Fachliche Spezifikation:** Abschnitt 1 „Ausgangslage und Ziel“ (kurz, aus `project-profile.md`), dann Überblick der Kern- und unterstützenden Features, Begriffe, fachliche Rollen, fachliche Lebenszyklen, dann Anforderungen gegliedert nach Features (Konzept, Inhalt der fachlichen Spezifikation). Anforderungen beschreiben das Zielsystem; Bezüge auf ein Altsystem nur, wo inhaltlich nötig, sonst in `legacy-analysis.md`. Funktionale Anforderungen stehen, wo sinnvoll, als User Story: „Als [fachliche Rolle] muss / möchte / brauche ich [Funktion oder Operation], um [Zweck].“ Technische Detailfragen an einer fachlichen Anforderung tragen den Vermerk „Entscheidung im Entwurf“; reine Anforderungen an das WIE stehen in `design-notes.md`.
* **Rechtemodell:** `access-model.md` beschreibt Matrix und Sichtbarkeitsbereiche; `config/permissions.yaml` ist deren maschinenlesbare Form und die einzige Quelle für Zugriffsschicht, Bausteine und Tests. Jede Ansicht und jede Aktion in `config/modules/` verweist auf eine Regel. Sonderregeln eines Moduls verweisen auf eine `EXC`- oder `DEC`-ID.
* **Mockups im Entwurf:** je Baustein bzw. Komponente eine Datei in `docs/02-technical/mockups/components/`, je Oberfläche eine in `docs/02-technical/mockups/surfaces/`; Oberflächen nennen den fachlichen Lebenszyklus und die `REQ`-IDs, denen sie dienen. `docs/02-technical/mockups/index.html` ist die Übersicht der Oberflächen, geordnet nach fachlichem Lebenszyklus, mit Verweis auf jede Datei.
* **Entscheidungsprotokoll:** Datum, Entscheidung, Begründung, verworfene Alternativen. Eine `DEC` entsteht nur für Entscheidungen mit Alternativen, die nicht selbst Anforderung sind: Klasse, Projektkonfiguration, Technologie, Regel- und Widerspruchsentscheidungen, Ausnahmen, Risikoannahmen, Verschieben einer Frage in eine spätere Phase. Anforderungen und ihre Änderungen stehen in der fachlichen bzw. technischen Spezifikation.
* **Offene Fragen:** Status `open | deferred | resolved`. `deferred` (zurückgestellt) wird innerhalb der Phase wieder aufgegriffen; `/apptrellis:approve` hält an und greift zurückgestellte Fragen zum Phasenschritt vor der Freigabe auf. Eine Freigabe trotz offener Frage ist nur möglich, wenn der Projektleiter die Frage ausdrücklich in eine spätere Phase verschiebt (`DEC`).
* **Prüfbericht:** Zuerst das Gesamtergebnis (freigabereif / nicht freigabereif), dann je Punkt der Prüfliste „geprüft, ohne Befund“ oder der Verweis auf den Befund. Je Befund: Schwere (wesentlich / Hinweis), Fundstelle, verletzte Anforderung oder Regel, Befund mit konkreter Folge, Wirkung für den Nutzer (ja/nein), Optionen, Empfehlung des Koordinators, Entscheidung. Höchstens fünf Hinweise, außer bei der Härtungsprüfung. Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter.
* **Baustein-Katalog:** Jede Regel nennt ihre Ebene (alle Bausteine, Bausteintyp, Variante, Modul). Regeln der Ebene „Modul“ verweisen auf eine `EXC`- oder `DEC`-ID.
* **Git:** Jede Freigabe ist ein eigener Commit. Der veröffentlichte Stand ist der Release-Tag `vX.Y.Z`; nach dem ersten Release zeigt `main` diesen Stand. Jeder Change der Phase 6 entsteht auf dem Zweig `change/<CHG-ID>` (z.B. `change/CHG-012`), den `/apptrellis:change` beim Erfassen anlegt (die nächste `CHG`-ID ergibt sich aus `changes.md` und den vorhandenen Zweigen); Merge und Release-Tag folgen in `/apptrellis:accept` nach Bestätigung. Offene Changes erkennt der Koordinator an den vorhandenen Zweigen `change/*`. Ist ein Change veröffentlicht, wird jeder andere offene Zweig vor seiner nächsten Freigabe auf den Stand von `main` gebracht.

# 6. Absicherung der Regeln

| Regel | Mittel | Verbindlichkeit |
|---|---|---|
| Kein Code ohne freigegebenen Entwurf | Hook vor jedem Schreibzugriff auf `src/` und `prototype/`: prüft, ob die Tore `functional-spec` und `design` freigegeben und unverändert sind (bei Code eines Moduls zählen vom Entwurf die allgemeinen Dateien und die dieses Moduls); ohne Eintrag den Status im Kopf der Dokumente | Hoch innerhalb von Claude Code |
| Prototyp-Stand nie in Produktion | Prototyp liegt in `prototype/`; ausgeliefert wird nur aus `src/`. `/apptrellis:build` übernimmt Prototyp-Code nur nach Entscheidung des Projektleiters und nach Prüfung gegen Entwurf und Regeln | Prozess |
| Kein Setzen von `approved` durch Fachexperten | Schreibrechte der Fachexperten; Hook sperrt jeden Schreibzugriff auf `docs/00-project/approvals.yaml` außer durch `tools/approval.py` sowie das Setzen von `status: approved` in einem Dokumentkopf | Hoch innerhalb von Claude Code |
| Merge und Release nur nach Bestätigung | `/apptrellis:accept` fragt ausdrücklich und je Vorgang; Sperrregeln für Tags und Merge auf `main` außerhalb dieses Befehls; immer nur mit Rückfrage der Plattform | Mittel: Sperrregeln sind ein Geländer, keine Sicherheitsgrenze |
| Merge und Release nur nach Bestätigung | Organisatorische Maßnahmen auf der Seite von GitHub (z.B. Branch- und Tag-Schutz) | Hoch: maßgebliche Absicherung |
| Kein Zugriff auf den Produktionsserver | Agenten erhalten keinen Zugang; Sperrregeln für Server-Befehle (`ssh`, `scp` usw.); sie gelten nicht für Hosts, die in `project-profile.md` (Abschnitt „Umgebungen“) als Test-System eingetragen sind | Hoch, sofern kein Zugang vergeben wird |
| Keine Secrets im Repo | Sperrregeln für Secret-Dateien; Hook prüft Commits auf typische Muster | Mittel |
| Keine echten Personendaten im Repo | `raw/` in `.gitignore`; Hook verhindert das Hinzufügen von Dateien aus `raw/`; Prototyp und Tests nur mit synthetischen Daten | Mittel |
| Neue Abhängigkeiten prüft ein Mensch | Hook meldet Änderungen an Abhängigkeitsdateien; `approve` führt neue Abhängigkeiten in der Freigabevorlage gesondert auf | Prozess |
| Konfiguration entspricht dem Baustein-Katalog | `tools/check_config.py`: liest die Baustein-Definitionen unter `config/components/` als Schema und prüft `config/modules/` rekursiv über alle Ebenen; unbekannte Bausteine und Schlüssel sind Befunde. Läuft in `/apptrellis:design`, vor jeder Freigabe des Entwurfs und in `/apptrellis:build` | Hoch: maschinelle Prüfung |
| Rechte nur über das Rechtemodell | `tools/check_config.py` prüft zusätzlich: Jede Ansicht und jede Aktion in `config/modules/` verweist auf eine Regel in `config/permissions.yaml`; jede dort genannte Rolle, Operation und jeder Sichtbarkeitsbereich ist definiert | Hoch: maschinelle Prüfung |
| Rechte und Sichtbarkeiten stimmen | Tests aus `config/permissions.yaml`: je Rolle, Objekt und Operation ein erlaubter oder verbotener Zugriff, je Sichtbarkeitsbereich ein Fall diesseits und jenseits der Grenze | Hoch, soweit die Tests laufen |
| Kein Datenzugriff an der Zugriffsschicht vorbei | `drift-checker` vor jedem Release und auf Wunsch | Prozess |
| Module konfigurieren nur | `drift-checker` vor jedem Release und auf Wunsch | Prozess |
| Prüfung vor Freigabe | `/apptrellis:approve` ruft den `independent-reviewer` auf, soweit die Projektkonfiguration es vorsieht | Prozess |
| Agent hält bei Regelverletzung an | `rules/core-rules.md` ist Teil jedes Auftrags | Prozess |

# 7. Abläufe

## 7.1 Projektleiter

1. Neues Repo aus der Vorlage anlegen und in Claude Code öffnen. Einmalig je Klon: Plugin installieren.
2. `/apptrellis:setup` ausführen.
3. Je Phase den zugehörigen Befehl aufrufen. Der Koordinator führt das Gespräch und beauftragt Fachexperten.
4. Ergebnisse als Dokumente im Repo erhalten; je Phasenschritt mit `/apptrellis:approve` Prüfbericht und Freigabevorlage ansehen, Einwände äußern oder freigeben.
5. Mit `/apptrellis:status` jederzeit den Stand abrufen, auch in einer neuen Sitzung oder durch eine andere Person.
6. Merge und Release bestätigen oder selbst ausführen.

## 7.2 Anonymisierung

| Eingabe | Weg | Was das Modell sieht |
|---|---|---|
| Daten (CSV, Excel, Datenbankauszug) | Der Projektleiter legt die Datei in `raw/`. Der `anonymizer` liest nur Spaltenköpfe und Datentypen (per Skript), baut eine Zuordnung Spalte → Art des Ersatzwerts und startet das lokale Skript. Beziehungen bleiben erhalten: derselbe Wert erhält überall dasselbe Pseudonym. | Struktur, keine Werte |
| Screenshot, Regelfall | Der `mockup-builder` baut das Bild als schematisches Mockup mit erfundenen Daten nach und beschreibt es. Das Original bleibt in `raw/`. | Original |
| Screenshot, wenn das Regelwerk-Profil das Sehen echter Daten verbietet | Lokales Skript macht den Text im Bild unkenntlich (Texterkennung); erst das Ergebnis wird dem Modell gezeigt. | nur das unkenntlich gemachte Bild |
| Vorführung eines Altsystems (live im Browser, auf Wunsch mit Datenbankstruktur) | Nur zulässig, wenn das Regelwerk-Profil das Sehen echter Daten nicht verbietet. Der Projektleiter meldet sich selbst an; der Agent gibt keine Zugangsdaten ein und ändert nichts. Der Koordinator hält Struktur, Abläufe und Mängel in `intake-notes.md` bzw. `legacy-analysis.md` fest; der `mockup-builder` baut Ansichten mit erfundenen Daten nach. Inhalte von Feldern mit Passwörtern oder Passwort-Hashes werden weder ausgelesen noch notiert; Screenshots der Vorführung werden nicht gespeichert. | Original |

Screenshots, die im Gespräch eingefügt werden, liegen dem Modell bereits vor. Gilt das Verbot, weist `/apptrellis:setup` darauf hin, Bilder nur über `raw/` einzugeben und kein Altsystem vorzuführen.

Ins Repo gelangen nur die Fassungen unter `docs/01-functional/attachments/` und `mockups/`. Die Zuordnungstabelle der Pseudonyme bleibt in `raw/`.

## 7.3 Migration von Bestandsdaten

Schritte 1 bis 4 gehören zu Phase 4, Schritte 5 und 6 liegen in Phase 5 zwischen Abnahme und Release.

1. `migration-expert` vergleicht Quellstruktur (anonymisierte Daten) und Zielstruktur (`data-model.md`) und legt die Zuordnung zur Freigabe vor.
2. Er baut `migration/migrate.py` als eigenständige Datei: Quelle und Ziel als Parameter, keine Abhängigkeit zum Projektordner.
3. Test mit den anonymisierten Daten.
4. Probelauf (`--dry-run`): schreibt nichts, gibt einen Bericht ohne Personendaten aus (Anzahl je Tabelle, nicht zuordenbare Fälle nach Art).
5. Der Projektleiter führt Probelauf und Lauf mit den echten Daten selbst aus, außerhalb des Projektordners. Nennt das Regelwerk-Profil oder der Abschnitt „Umgebungen“ in `project-profile.md` eine für echte Daten freigegebene Umgebung, nennt der Befehl sie als Ort; sonst fragt er den Projektleiter und trägt die Antwort unter „Umgebungen“ ein (Art „Datenübernahme“). Den Bericht des Probelaufs kann er zur Nachbesserung zurückgeben.
6. Bei Projektklassen oberhalb von H weist der Befehl ausdrücklich darauf hin, dass der Lauf mit echten Daten außerhalb der Agenten erfolgt.

## 7.4 Release

1. `/apptrellis:accept` führt die Prüfungen in der Reihenfolge Tests → Nutzertest (Standard bei Klasse E) → Härtungsprüfung aus, begleitet Abnahme und Datenübernahme und legt Go-live-Punkte und Abgleich vor; Ergebnisse stehen in `docs/04-release/`. Die Härtungsprüfung gehört zur Abnahme: Pflicht bei T und E sowie ab Schutzbedarf `normal`, bei H auf Wunsch.
2. Merge und Release-Tag erfolgen immer nur nach Rückfrage: Der Projektleiter bestätigt beides ausdrücklich oder führt es selbst aus.
3. Der Release-Tag löst die Auslieferung aus; sie läuft außerhalb der Agenten.

# 8. Einrichtung und Pflege

* **Marketplace:** Das öffentliche Repo `jonazarov/apptrellis` enthält im Wurzelordner `.claude-plugin/marketplace.json`; der Eintrag verweist auf `./plugin`. Der Marketplace heißt `apptrellis` (DEC-006: stabil, ein Plugin je Repo); der Name wird in der Repo-Vorlage (`.claude/settings.json`) verwendet.
* **Eintrag im Projekt:** `.claude/settings.json` enthält `extraKnownMarketplaces` und `enabledPlugins`. Das Plugin wird dadurch nicht installiert; je Klon ist einmal `claude plugin install apptrellis@apptrellis --scope project` auszuführen.
* **Aktualisierung:** `autoUpdate: true` setzen und bei jeder Änderung die `version` in `plugin.json` erhöhen. `plugin/CHANGELOG.md` nennt je Version, was bestehende Projekte nachholen müssen; `/apptrellis:sync` wertet es aus.
* **Programme:** `/apptrellis:setup` prüft die lokal nötigen Programme (Git, Python ab 3.10 mit PyYAML, je nach Technologie Docker u.a.) und meldet fehlende. Für Pull Requests aus einem Befehl heraus wird die GitHub CLI benötigt.
* **Desktop-App:** Plugins, Skills und Subagents werden in lokalen Sitzungen unterstützt. Nicht in WSL-Sitzungen; in SSH-Sitzungen laufen Plugin-Hooks ggf. nicht.

# 9. Einschränkungen und offene Punkte

| Nr. | Punkt | Klärung |
|---|---|---|
| 1 | Subagents aus Plugins ignorieren eigene Hooks, Berechtigungsmodus und Werkzeug-Anbindungen. Regeln stehen deshalb in `hooks/hooks.json` und den Projekteinstellungen. | Berücksichtigt |
| 2 | Die Zuordnung von Code zu Dokument ist über die Tore `functional-spec` und `design` festgelegt (5); bei Code eines Moduls zählen die allgemeinen Dateien und die des Moduls. | Erledigt |
| 17 | Zweig für die Phasen 0 bis 5 des ersten Durchlaufs ist nicht festgelegt; `/apptrellis:accept` fragt vor dem Merge nach Quell- und Zielzweig. | Durchlauf |
| 3 | Sperrregeln greifen auf den Befehlstext; ob sie unter Windows auch PowerShell-Befehle erfassen, ist nicht bestätigt. | Test |
| 4 | Zwei Plugins nebeneinander (AppTrellis und das Plugin eines Regelwerks) sind nicht erprobt. | Test |
| 5 | Werkzeuge zu Power Platform, HubSpot und Produktionsserver sind nicht geprüft. | Erstellung der Dateien |
| 6 | Unkenntlichmachen von Text in Bildern braucht eine lokale Texterkennung; Auswahl und Trefferquote sind offen. | Test |
| 7 | Modellzuordnung der Fachexperten ist nicht erprobt. | Durchlauf |
| 8 | Der Name „AppTrellis“ ist nicht auf Marken und Domains geprüft. | Vor externer Verwendung |
| 9 | Marketplace-Name: erledigt, `apptrellis` (siehe 8 und `spec/decisions.md`, DEC-006). | Erledigt |
| 10 | `check_config.py` setzt voraus, dass jeder Baustein des Katalogs eine maschinenlesbare Definition unter `config/components/` hat; deren Format ist festzulegen. | Erstellung der Dateien |
| 11 | Format von `config/permissions.yaml` und Umsetzung der Zugriffsschicht je Technologie sind festzulegen. | Erstellung der Dateien |
| 12 | Prüflisten: erledigt, siehe `spec/components/templates/TPL-08-checklists.md`; die Grenzen „fünf Hinweise“ und „eine Nachprüfung“ sind nicht erprobt. | Erledigt; Grenzen im Durchlauf |
| 13 | Vorlage für Schritt 2 der Phase 1: erledigt, siehe `spec/components/templates/TPL-05-features-roles-lifecycles.md`; die Grenzen (z.B. höchstens ca. 12 Features) sind nur an einem Projekt erprobt. | Erledigt; Grenzen im Durchlauf |
| 14 | Für Codex sind Pfad des Manifests, Format der Fachexperten (TOML), Hook-Ereignisse und Wahl des Modells je Subagent nur aus Community-Quellen bekannt. | Vor dem Bau des Codex-Adapters an der offiziellen Dokumentation prüfen |
| 15 | Dialogische Befehle in Evals: entfällt mit DEC-002 (keine vollständige Sammlung von Prüffällen). Aufbau eines Falls für dialogische Befehle: `plugin/evals/README.md`. | Entfällt |
| 16 | Spezifikationen der Technologie-Skills (`SKL-nn`, Ziel `plugin/skills/tech-<name>/SKILL.md`, Liste siehe 3.5.1). | Erledigt: SKL-01 bis SKL-13 in `spec/components/skills/` |

Weitere Ideen und zurückgestellte Varianten: Dokument „Weiterentwicklung“ (`spec/evolution.md`).

# 10. Quellen

* Claude Code: Plugins, Marketplaces, Subagents, Skills, Hooks, Berechtigungen, Desktop – https://code.claude.com/docs
