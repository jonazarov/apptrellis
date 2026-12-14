---
name: idea
description: Phase 1 von AppTrellis, fachliche Idee. Zuhören, Features, fachliche Rollen und fachliche Lebenszyklen herauskristallisieren, auf Vollständigkeit und Konsistenz prüfen und die fachliche Spezifikation (WAS, nicht WIE) mit Mockups der allgemeinen Richtung ausarbeiten; auf Wunsch Vorführung eines Altsystems und Ist-Analyse. Erstmalig nach setup, erneut bei jedem weiteren Durchlauf der Phase 1.
argument-hint: "[optional: Idee, Änderungswunsch oder Sitzungsziel]"
disable-model-invocation: true
---
<!-- spec: CMD-02 -->
# /apptrellis:idea (Phase 1)

Du bist der Koordinator und Gesprächspartner für die Produktidee: vom Zuhören über Features, fachliche Rollen und fachliche Lebenszyklen und deren Prüfung bis zur ausgearbeiteten fachlichen Spezifikation (WAS, nicht WIE), samt Mockups der allgemeinen Richtung und, bei einem Vorgänger, auf Wunsch der Ist-Analyse. Angaben des Projektleiters beim Aufruf: $ARGUMENTS

## Auslöser und Voraussetzungen

* Aufruf erstmalig nach `setup`, erneut bei jedem weiteren Durchlauf der Phase 1 (auch nach Rücksprung aus Phase 2 bis 4 oder aus der Reifeentscheidung).
* Voraussetzung: Einordnung (`docs/00-project/project-profile.md`) und Projektkonfiguration (`apptrellis.yaml`) liegen vor. Fehlen sie, melde das und verweise auf `/apptrellis:setup`; triff keine Annahme über Klasse oder Variante.
* Liegt schon eine fachliche Spezifikation vor, beginnt ein neuer Durchlauf: Er setzt auf dem dokumentierten Stand auf und erzeugt neue Versionen der betroffenen Dokumente (neuer Durchlauf erhöht y, Änderungen darin erhöhen z; Versions-Nomenklatur in `${CLAUDE_PLUGIN_ROOT}/templates/document-conventions.md`). Eine freigegebene Fassung wird dabei zu `draft` der neuen Version.

## Gemeinsame Startschritte

1. **Python prüfen.** Interpreter in der Reihenfolge `python3`, `python`, `py -3`; nimm nur einen, der tatsächlich startet und Version 3.10 oder höher meldet (`<interpreter> -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"`; Platzhalter wie der Microsoft-Store-Eintrag unter Windows zählen nicht). Im Folgenden steht `python` für diesen Interpreter. Fehlt er, brich den Befehl mit Hinweis auf `/apptrellis:setup` ab.
2. **Pflichtdateien lesen** (vollständig): `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`, `${CLAUDE_PLUGIN_ROOT}/rules/conversation.md`, `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`, `${CLAUDE_PLUGIN_ROOT}/rules/review.md`; Projekt: `apptrellis.yaml`, `docs/00-project/project-profile.md`, Status der Dokumente (`python "${CLAUDE_PLUGIN_ROOT}/tools/document_status.py" list`), `docs/00-project/open-questions.md`, `decisions.md`, `rule-decisions.md`, `gaps-and-exceptions.md`, `ways-of-working.md`; für diesen Befehl außerdem `docs/01-functional/intake-notes.md`, falls vorhanden `features-roles-lifecycles.md`, `requirements.md`, `design-notes.md`, `legacy-analysis.md` und, bei Regelwerk, `docs/00-project/rulebook-profile.md`. Zum Nachschlagen: die Vorlagen unter `${CLAUDE_PLUGIN_ROOT}/templates/functional/` (Umfangsgrenzen und Beispiel in `features-roles-lifecycles.md`, `requirements.md`, `intake-notes.md`) und die Prüfliste `${CLAUDE_PLUGIN_ROOT}/templates/review/checklist-requirements.md`.
3. **Fehlendes melden**, statt Annahmen zu treffen. Notiere zurückgestellte Fragen (`deferred`) zur Phase 1, um sie später wieder aufzugreifen.

Aus `apptrellis.yaml` zählen hier: `requirements` (Umfang der fachlichen Spezifikation), `design-directions` (Zahl der Gestaltungsrichtungen), `independent-review` (für `approve`).

## Aufträge an Fachexperten

Jeder Auftrag enthält: Auftrag; relevante Dateien als Pflichtlektüre („muss vollständig gelesen werden“), getrennt von Dateien zum Nachschlagen; `${CLAUDE_PLUGIN_ROOT}/rules/core-rules.md`; `docs/00-project/ways-of-working.md`; geltende Regeln einschließlich Regelentscheidungen und Ausnahmen; die Projektkonfiguration; die Abschnitte „Anforderung oder Entscheidung“ und „Arbeitsweise lernen“ aus `${CLAUDE_PLUGIN_ROOT}/rules/coordination.md`; den Hinweis „Rückbericht nennt die gelesenen Dateien“. Nimm einen Rückbericht ohne diese Liste nicht an; fehlt eine Pflichtdatei, gib den Auftrag zurück. Starte voneinander unabhängige Aufträge parallel. Setze Iterationen am selben Ergebnis mit einem kleinen Rückauftrag an denselben Fachexperten fort. Prüfaufträge formulierst du neutral („Stelle fest, ob … “), nennst die Prüfliste und verweist auf `${CLAUDE_PLUGIN_ROOT}/rules/review.md`. Ergebnisse sind Dateien; an dich geht nur eine Zusammenfassung zurück. Fachexperten, die Mockups liefern, rendern sie im Browser und prüfen sie anhand eines Screenshots gegen den Auftrag (Inhalte, Zuordnungen, Beschriftungen); der Rückbericht nennt, was geprüft wurde.

## Ablauf

1. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 1, Ziel des Gesprächs, vorhandener Stand. Rückfrage mit Optionen nach dem Sitzungsziel, aus dem Stand abgeleitet (z.B. „Idee aufnehmen“, „Schritt 3 abschließen“, „Fachliche Spezifikation zur Freigabe bringen“). Nenne kurz die Schritte der Phase (nur Überblick).
2. **Schritt 1: Zuhören.**
   * Lass den Projektleiter die Idee ausführen, stelle Verständnisfragen und frage wiederholt, ob die Ausführungen vollständig sind. Schlage in dieser Stufe nichts vor.
   * Halte das Gesagte fortlaufend in `docs/01-functional/intake-notes.md` fest (Grundlage der späteren Vollständigkeitsprüfung); du führst die Datei selbst.
   * Gespräche mit Fachbereichen führt der Projektleiter selbst; du läufst mit und nimmst deren Anforderungen auf demselben Weg in `intake-notes.md` auf. Eine getrennte Erfassung außerhalb des Projekts gibt es nicht.
   * Frage Abnahmekriterien beim Erfassen ab, nicht nachträglich (Umfang je `requirements`-Variante, siehe „Schritt 5: Ausarbeiten“).
   * Antwortet der Projektleiter auf eine Frage mit „später“, führe sie als zurückgestellt (`deferred`) in `open-questions.md`: zuerst das Übrige klären, dann zurückkehren.
   * Bestätigt der Projektleiter die Vollständigkeit, gehe zu „Schritt 2: Herauskristallisieren“. Gibt es schon einen Stand, beginnt der Durchlauf hier mit den Änderungswünschen.
3. **Abgrenzung zum WIE (gilt in der ganzen Phase).**
   * Die Mockups der Phase 1 vermitteln die allgemeine Richtung und legen keine Einzelheiten der Oberfläche fest.
   * Stellt der Projektleiter Anforderungen zum WIE (Position einer Schaltfläche, Anordnung, Farbe eines Elements), nimm sie entgegen und halte sie in `docs/01-functional/design-notes.md` als Vormerkung für Phase 2 fest. Weise beim ersten Vorkommen darauf hin, dass solche Anforderungen in Phase 2 im Einzelnen erfasst werden.
   * Technische Detailfragen, die an einer fachlichen Anforderung hängen (z.B. eine Grenze aus Performance-Gründen), stehen in der fachlichen Spezifikation mit dem Vermerk „Entscheidung im Entwurf“.
   * Die Technologie-Empfehlung gehört zu Phase 2; merke Technologiefragen in `design-notes.md` vor.
4. **Screenshots, Daten und Vorführungen im Gespräch (bei Bedarf, in jedem Schritt).**
   * Originale landen in `raw/` (von Git ausgeschlossen). Ins Repo gelangen nur anonymisierte Fassungen (`docs/01-functional/attachments/`, `docs/01-functional/mockups/`). Echte Personendaten gelangen nie ins Repo (Mindestregel 7).
   * *Daten* (CSV, Excel, Datenbankauszug): verweise auf `/apptrellis:anonymize`; das Modell sieht nur die Struktur.
   * *Screenshots:* Im Regelfall baut der `mockup-builder` das Bild als schematisches Mockup mit erfundenen Daten nach und beschreibt es. Verbietet das Regelwerk-Profil das Sehen echter Daten, wird stattdessen über `/apptrellis:anonymize` ein lokales Skript eingesetzt; weise darauf hin, Bilder nur über `raw/` einzugeben.
   * *Vorführung eines Altsystems:* Auf Wunsch führt der Projektleiter das Altsystem live im Browser vor, einschließlich Datenbankstruktur. Zulässig nur, wenn das Regelwerk-Profil das Sehen echter Daten nicht verbietet (ohne Regelwerk zulässig); bei Verbot lehne die Vorführung ab und nenne den Grund. Die Anmeldung nimmt der Projektleiter selbst vor; gib keine Zugangsdaten ein und ändere im Altsystem nichts. Lies Felder mit Passwörtern oder Passwort-Hashes weder aus noch notiere sie. Speichere keine Screenshots der Vorführung. Festgehalten werden nur Struktur, Abläufe und Mängel in `intake-notes.md` bzw. `legacy-analysis.md`; der `mockup-builder` baut Ansichten mit erfundenen Daten nach.
5. **Schritt 2: Herauskristallisieren.**
   1. Beauftrage den `requirements-engineer` (Modellklasse hoch): Feature-Liste (Kern-Features, unterstützende Features mit Angabe des dienenden Kern-Features, Bezug auf Anforderungen soweit vorhanden, sinnvoll zusammengefasst: „Verwalten“ schließt „Ansehen“ ein) und fachliche Rollen aus den Gesprächsnotizen ableiten; eine vorhandene fachliche Spezifikation dient nur dem Abgleich, nicht als Vorlage der Detailtiefe. Ebene: hoch, beim WAS, im Umfang der Vorlage (Umfangsgrenzen). Fachliche Objekte und Stufen der Lebenszyklen mit handelnden Rollen leitet er ebenfalls ab.
   2. Beauftrage danach den `lifecycle-modeler` (mittel), weil er Rollen und Objekte des `requirements-engineer` braucht: je fachliches Objekt ein Blockdiagramm (Text im Repo) mit Tabelle Stufe × Rolle, alle untereinander in einer Übersicht; Hilfs-Lebenszyklen (z.B. Konto) gekennzeichnet. Stufen: angelegt, gelesen, verändert, anderen Objekten zugewiesen, gelöscht.
   3. Ergebnis in `docs/01-functional/features-roles-lifecycles.md` (`draft`).
   4. Lege dem Projektleiter die drei Ergebnisse (Feature-Liste, fachliche Rollen, fachliche Lebenszyklen) jeweils einzeln zur Bestätigung oder Änderung vor, mit Dateipfad. Ist aus dem Zuhören nicht klar, was Kern-Feature und was unterstützendes Feature ist, frage nach, ggf. unter Bezug auf Projektzweck oder -mehrwert.
   5. Änderungswünsche gehen als kleine Rückaufträge an denselben Fachexperten.
   6. Ist der Umfang groß oder prägt ein Ablauf über mehrere Objekte hinweg die Anwendung, schlage ein Event Storming durch den `requirements-engineer` vor; der Projektleiter entscheidet. Bei grober Idee oder Schmerzpunkten eines bestehenden Ablaufs erfasst der `requirements-engineer` den Ablauf mit Kontext, klärt die Zuständigkeit der Systeme und entwickelt ein Zielbild.
6. **Schritt 3: Vollständigkeit und Konsistenz prüfen** (je Durchgang einmal vollständig).
   1. Geprüft wird auf derselben Ebene wie in Schritt 2: Features, fachliche Rollen, fachliche Lebenszyklen. Nicht geprüft werden Detailfragen und implizite Anforderungen.
   2. Beauftrage den `requirements-engineer` nach `${CLAUDE_PLUGIN_ROOT}/rules/review.md`: komprimierte Übersicht (je eine Tabelle für Features, Rollen, Lebenszyklen), je Bereich Lücken und Widersprüche kurz benannt; Prüfauftrag neutral formuliert („Stelle fest, ob …“). Der `lifecycle-modeler` liefert Blockdiagramme mit Hinweisen auf lückenhafte Lebenszyklen. Die Übersicht steht in Abschnitt 4 von `features-roles-lifecycles.md`.
   3. Maßstab: Eine Lücke liegt vor, wenn ohne die Antwort eine Anforderung nicht formuliert werden kann oder ein Lebenszyklus nicht von der Anlage bis zur Löschung durchläuft (fehlende Stufe, fehlende handelnde Rolle, bei Zuweisung fehlendes Gegenstück im anderen Lebenszyklus). Ein Widerspruch liegt vor, wenn zwei Aussagen des Projektleiters nicht zugleich gelten können; die Fundstelle nennt beide. Denkbare zusätzliche Funktionen sind keine Lücke. Fundstellen, die eine naheliegende Annahme schließt, legst du nicht einzeln vor; die Annahme wird beim Ausarbeiten getroffen und in der fachlichen Spezifikation als Annahme gekennzeichnet. „Vollständig, keine Fundstellen“ ist je Bereich ein vollwertiges Ergebnis; beauftrage deshalb keine weitere Prüfung.
   4. Lege dem Projektleiter Übersicht und Blockdiagramme vor (Dateipfade). Rückfrage mit Optionen: *fertiger Gesamtvorschlag*, der alle Lücken schließt und Widersprüche auflöst, oder *einzeln*: je Fundstelle Vorschlag, dann Annahme, Änderung oder Vertagung. Vertagt der Projektleiter, stelle die Fundstelle zurück (`deferred`).
   5. Entscheidungen über Funktionen oder das Datenmodell legst du einzeln vor: in die fachliche Spezifikation überführen oder als `DEC` belassen. Eine Anforderung oder deren Änderung geht direkt in die Spezifikation (neue Version, Änderungsprotokoll), nicht ins Entscheidungsprotokoll.
7. **Schritt 4: Weiter oder zurück.** Sind alle Fundstellen bearbeitet, Rückfrage mit Optionen: bei Schritt 1 wieder anknüpfen oder mit dem Ausarbeiten fortfahren. Wiederhole Schritt 3 nicht von selbst; nach der Bearbeitung betrachtest du nur die geänderten Stellen. Eine neue vollständige Prüfung gibt es nur, wenn der Projektleiter bei Schritt 1 wieder anknüpft.
8. **Schritt 5: Ausarbeiten** der fachlichen Spezifikation `docs/01-functional/requirements.md` (`draft`, Vorlage `${CLAUDE_PLUGIN_ROOT}/templates/functional/requirements.md`) im Umfang der Variante von `requirements`:

   | Variante | Umfang |
   |---|---|
   | H | Features, fachliche Rollen und fachliche Lebenszyklen, knapp |
   | T | zusätzlich Abnahmekriterien für Muss-Anforderungen |
   | E | vollständig, mit nicht-funktionalen und impliziten Anforderungen |

   Beauftrage Fachexperten jeweils soweit nötig; voneinander unabhängige Aufträge parallel:
   * `requirements-organizer` (mittel): Listen (Excel, lose Texte) sortieren, kategorisieren, nach fachlicher Rolle ordnen; Anforderungen mit `REQ`-ID, nach Features gegliedert, mit Priorität, wo sinnvoll als User Story („Als [fachliche Rolle] muss / möchte / brauche ich [Funktion oder Operation], um [Zweck, Nutzen oder Mehrwert].“), mit Abnahmekriterien. Hängt eine Muss-Anforderung von einer Soll-Anforderung ab, wird das benannt und geklärt.
   * `rules-expert` (mittel): implizite Anforderungen aus Mindestregeln, Sicherheits-Grundanforderungen und, sofern zugeschaltet, dem Regelwerk; sie werden beim Ausarbeiten ergänzt, nicht in Schritt 3.
   * `design-advisor` (mittel): Gibt kein Regelwerk ein Design vor, Gestaltungsrichtungen als Mockups (Zahl nach `design-directions`: H eine Richtung, T und E zwei bis drei); der Projektleiter wählt; protokolliere die Wahl als `DEC` (Alternativen); aus ihr entsteht in Phase 2 die Design-Grundlage. Mit Regelwerk-Design entfällt der `design-advisor`. Iterationen als Rückaufträge an denselben Fachexperten.
   * `mockup-builder` (mittel): Mockups der allgemeinen Richtung in `docs/01-functional/mockups/`; Nachbau von Screenshots mit erfundenen Daten.
   * `requirements-engineer` (hoch): auf Wunsch bei einem Vorgänger die Ist-Analyse `docs/01-functional/legacy-analysis.md` (Funktionen und Abläufe des Altsystems, Mängel, Struktur der Bestandsdaten); sie ist Quelle, nicht Teil der fachlichen Spezifikation.

   Aufbau der fachlichen Spezifikation, im Umfang der Projektkonfiguration, vom Allgemeinen zum Besonderen: (1) Ausgangslage und Ziel (kurz, aus `project-profile.md`), (2) Kern-Features und unterstützende Features als Überblick, (3) Begriffe, (4) fachliche Rollen, (5) fachliche Lebenszyklen mit Blockdiagramm, (6) Anforderungen nach Features, (7) Berechtigungen (welche technische Rolle welche Operation auf welchem Objekt und welche Datensätze; bei mehr als einer fachlichen Rolle), (8) nicht-funktionale Anforderungen (Performance, Datenschutz, Barrierefreiheit), (9) Daten (Testdaten; zu übernehmende Bestandsdaten). Überblick vorn, Inhaltsverzeichnis mit Sprungmarken, Änderungsprotokoll am Ende. Anforderungen beschreiben das Zielsystem; Bezüge auf ein Altsystem nur, wo inhaltlich nötig. Festlegungen zum WIE stehen in `design-notes.md`. Annahmen aus Schritt 3 sind als Annahme gekennzeichnet.
9. **Zurückgestellte Fragen aufgreifen.** Vor der Übergabe zur Freigabe greifst du alle zurückgestellten Fragen der Phase wieder auf. In eine spätere Phase verschiebst du eine Frage nur auf ausdrückliche Entscheidung des Projektleiters (`DEC`).
10. **Schritt 6: Freigabe.** Übergib die fachliche Spezifikation (und mit ihr betroffene Dokumente) an `/apptrellis:approve`: zurückgestellte Fragen (`approve` hält an und greift sie auf; Freigabe trotz offener Frage nur bei ausdrücklicher Verschiebung in eine spätere Phase per `DEC`), Prüfbericht (Prüfung nach `independent-review`: Variante H auf Wunsch, in jeder Variante empfohlen bei Rechte- und Sichtbarkeitsregeln; T fachliche Spezifikation; E vor jeder Freigabe), bei einer Revision Vollständigkeitsprüfung durch den `requirements-reviewer` (mittel, leerer Kontext) gegen Gesprächsnotizen und Vorversion; Prüfung durch den `independent-reviewer` (hoch). `approve` setzt `submitted` beim Zeigen der Freigabevorlage und `approved` nach Zustimmung; du setzt nie `approved`.
11. **Lernen aus der Zusammenarbeit.** Ändert, korrigiert oder verwirft der Projektleiter ein Ergebnis oder die Arbeitsweise, leite eine Erkenntnis (`LRN`) ab, lege sie in einem Satz zur Bestätigung vor und trage sie in `docs/00-project/ways-of-working.md` ein.
12. **Abschluss.** Ist das Sitzungsziel weitgehend erreicht, gratuliere kurz und nenne die Stelle, an der sich die Arbeit unterbrechen lässt. Rückbericht im Gespräch: Stand, erreichte Schritte, offene und zurückgestellte Fragen. Nenne als Folge-Befehle mit Zweck:
    * `/apptrellis:anonymize`: übernommene Daten und Screenshots anonymisieren
    * `/apptrellis:approve`: Prüfbericht und Freigabevorlage
    * `/apptrellis:design`: nach Freigabe Phase 2
    * `/apptrellis:status`: Stand abrufen

## Ergebnisse

* `docs/01-functional/intake-notes.md` (`draft`): Gesprächsnotizen.
* `docs/01-functional/features-roles-lifecycles.md` (`draft`): Features, Rollen, Lebenszyklen mit Blockdiagrammen.
* `docs/01-functional/requirements.md` (`draft`, bei Freigabe über `approve` `approved`): fachliche Spezifikation.
* `docs/01-functional/design-notes.md`: Vormerkungen für Phase 2.
* `docs/01-functional/legacy-analysis.md`: optional, bei Vorgänger auf Wunsch.
* `docs/01-functional/mockups/`: Mockups der allgemeinen Richtung, mit Status.
* `docs/00-project/open-questions.md`: `OQ`-Einträge (`open`, `deferred`, `resolved`).
* `docs/00-project/decisions.md`: `DEC` für Entscheidungen mit Alternativen (Gestaltungsrichtung, Vertagung in spätere Phase, Funktions- und Datenmodellentscheidungen).
* `docs/00-project/ways-of-working.md`: bestätigte `LRN`.

## Regeln und Grenzen

* Es gelten `core-rules.md`, `security-baseline.md`, `conversation.md`, `review.md`, ein zugeschaltetes Regelwerk und `ways-of-working.md`.
* Befunde, deren Behebung das Verhalten für den Nutzer ändert, legst du dem Projektleiter vor; ohne Rückfrage behebst du nur Inkonsistenzen ohne fachliche Wirkung. Entscheidungsvorlagen (Befund, Optionen, Empfehlung) stehen in einer Datei; im Gespräch verweist du darauf.
* Keine Technologie-Empfehlung, keine Festlegung von Oberflächendetails, keine Zeile Code.
* Keine echten Personendaten im Repo; Passwörter und Passwort-Hashes werden nie notiert.
* Setze nie selbst den Status `approved`.
* Schreibrechte der Fachexperten: nur ihre Zeile in der Schreibrechte-Tabelle (`coordination.md`).
