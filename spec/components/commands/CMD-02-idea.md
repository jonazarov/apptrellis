---
status: approved
version: 1.3.0
date: 2026-12-16
---

# CMD-02 idea

Ziel in `plugin/`: `skills/idea/SKILL.md`. Aufruf: `/apptrellis:idea`.

## Inhalt

1. [Zweck](#zweck)
2. [Quellen](#quellen)
3. [Auslöser und Voraussetzungen](#auslöser-und-voraussetzungen)
4. [Eingaben](#eingaben)
5. [Ablauf](#ablauf)
6. [Ergebnisse](#ergebnisse)
7. [Regeln und Grenzen](#regeln-und-grenzen)
8. [Modellklasse und Werkzeuge](#modellklasse-und-werkzeuge)
9. [Abnahme](#abnahme)
10. [Annahmen und offene Punkte](#annahmen-und-offene-punkte)
11. [Änderungsprotokoll](#änderungsprotokoll)

## Zweck

Phase 1: Gesprächspartner für die Produktidee. Der Befehl führt vom Zuhören über das Herauskristallisieren von Features, fachlichen Rollen, fachlichen Lebenszyklen und fachlichem Rollenkonzept und deren Prüfung bis zur ausgearbeiteten fachlichen Spezifikation (WAS, nicht WIE), samt Mockups der allgemeinen Richtung und, bei einem Vorgänger, auf Wunsch der Ist-Analyse.

## Quellen

* Konzept: Phase 1 (Ablauf Schritte 1 bis 6, Abgrenzung zum WIE, Fähigkeiten, Screenshots/Daten/Vorführungen, Ist-Analyse, Inhalt der fachlichen Spezifikation); Projektklassen (Tabelle); Querschnittsthemen (Entscheidungsprotokoll und offene Fragen, Unabhängige Prüfung einschließlich Maßstab, Gesprächsführung, Lernen aus der Zusammenarbeit).
* KI-Umsetzung: 3.2 (Gesprächsführung, Aufträge, Regeln für den Koordinator), 3.3 (`idea`, letzter Absatz), 3.4, 4, 5 (Konventionen, Fachliche Spezifikation), 7.2, Abschnitt 9 Nr. 13.

## Auslöser und Voraussetzungen

* Auslöser: Aufruf `/apptrellis:idea`, erstmalig nach `setup`, erneut bei jedem weiteren Durchlauf der Phase 1 (auch nach Rücksprung aus Phase 2 bis 4 oder aus der Reifeentscheidung).
* Voraussetzung: Einordnung (`project-profile.md`) und Projektkonfiguration (`apptrellis.yaml`) liegen vor. Fehlen sie, meldet der Befehl das und verweist auf `/apptrellis:setup`; er trifft keine Annahme über Klasse oder Variante.
* Liegt schon eine fachliche Spezifikation vor, beginnt ein neuer Durchlauf: Er setzt auf dem dokumentierten Stand auf und erzeugt neue Versionen der betroffenen Dokumente (Versions-Nomenklatur: neuer Durchlauf erhöht y, Änderungen darin erhöhen z). Ein freigegebener Phasenschritt gilt mit der Änderung als geändert und wird erneut freigegeben (W-17).

## Eingaben

* Pflichtlektüre für den Koordinator: die Leseliste aus `tools/brief.py start idea` (TOL-09; Lesetabelle `rules/reading.yaml`): `rules/core-rules.md`, `rules/conversation.md`, `rules/coordination.md`; `docs/01-functional/intake-notes.md`, falls vorhanden `features-roles-lifecycles.md`, `requirements.md`, `design-notes.md`, `legacy-analysis.md`, `rulebook-profile.md` (falls Regelwerk). Vor dem ersten Auftrag an einen Fachexperten `rules/delegation.md`; vor einem Prüfauftrag `rules/findings.md`; vor dem Vorlegen der Übersicht in Schritt 3 `rules/review-step3.md`.
* Nachschlagen: Vorlagen für Schritt 2 (Umfangsgrenzen und Beispiel), für die fachliche Spezifikation und für `intake-notes.md`; Prüfliste „fachliche Spezifikation“.
* Angaben des Projektleiters: Idee, Anforderungen, Antworten auf Rückfragen, Entscheidungen über Vorgehen und Freigabe; ggf. Screenshots, Daten, Vorführung eines Altsystems.
* Projektkonfiguration: `requirements` (Umfang der fachlichen Spezifikation), `design-directions` (Zahl der Gestaltungsrichtungen), `independent-review` (für `approve`).

## Ablauf

1. **Start.** Der Koordinator sucht einen Interpreter ab Python 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet; findet er keinen, bricht er ab und verweist auf `/apptrellis:setup`) und führt `tools/brief.py start idea` aus (TOL-09). Die Ausgabe nennt Voraussetzungen (Zeilen `STOP`, `HINWEIS`), den Stand des Projekts in Kurzform (Konfiguration, Prozesselemente, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste; er liest die Dateien unter „LESEN“ vollständig, die weiteren Listen erst zu ihrem Anlass. Die Prüfung von PyYAML und der Zusatzpakete entfällt; `brief.py` meldet sie als `HINWEIS`. Die einzelnen Register und Regeldateien liest er darüber hinaus nur bei Bedarf. Zusätzlich liest er die befehlsspezifischen Projektdateien (siehe Eingaben). Fehlende Voraussetzungen meldet er, statt Annahmen zu treffen. Zurückgestellte Fragen (`deferred`) zur Phase 1 notieren, um sie später wieder aufzugreifen.
2. **Eröffnung und Sitzungsziel.** Zwei bis drei Sätze: Phase 1, Ziel des Gesprächs, vorhandener Stand. Rückfrage mit Optionen nach dem Sitzungsziel, aus dem Stand abgeleitet (z.B. „Idee aufnehmen“, „Schritt 3 abschließen“, „Fachliche Spezifikation zur Freigabe bringen“). Der Koordinator nennt kurz die Schritte der Phase (nur Überblick).
3. **Schritt 1: Zuhören.**
   * Der Koordinator lässt den Projektleiter die Idee ausführen, stellt Verständnisfragen und fragt wiederholt, ob die Ausführungen vollständig sind. Er schlägt in dieser Stufe nichts vor.
   * Das Gesagte wird fortlaufend in `intake-notes.md` festgehalten (Grundlage der späteren Vollständigkeitsprüfung).
   * Gespräche mit Fachbereichen führt der Projektleiter selbst; der Koordinator läuft mit und nimmt deren Anforderungen auf demselben Weg in `intake-notes.md` auf. Eine getrennte Erfassung außerhalb des Projekts gibt es nicht.
   * Abnahmekriterien werden beim Erfassen erfragt, nicht nachträglich (Umfang je `requirements`-Variante, siehe Schritt 8).
   * Eine Frage, die der Projektleiter mit „später“ beantwortet, wird als zurückgestellt (`deferred`) in `open-questions.md` geführt: zuerst das Übrige klären, dann zurückkehren.
   * Ist das Zuhören beendet (Projektleiter bestätigt Vollständigkeit), geht es zu Schritt 2. Gibt es schon einen Stand, beginnt der Durchlauf hier mit den Änderungswünschen.
4. **Abgrenzung zum WIE (gilt in der ganzen Phase).**
   * Die Mockups der Phase 1 vermitteln die allgemeine Richtung und legen keine Einzelheiten der Oberfläche fest.
   * Stellt der Projektleiter Anforderungen zum WIE (Position einer Schaltfläche, Anordnung, Farbe eines Elements), nimmt der Koordinator sie entgegen und hält sie in `design-notes.md` als Vormerkung für Phase 2 fest. Beim ersten Vorkommen weist er darauf hin, dass solche Anforderungen in Phase 2 im Einzelnen erfasst werden.
   * Technische Detailfragen, die an einer fachlichen Anforderung hängen (z.B. eine Grenze aus Performance-Gründen), stehen in der fachlichen Spezifikation mit dem Vermerk „Entscheidung im Entwurf“.
   * Die Technologie-Empfehlung gehört zu Phase 2; Technologiefragen werden in `design-notes.md` vorgemerkt.
5. **Screenshots, Daten und Vorführungen im Gespräch (bei Bedarf, in jedem Schritt).**
   * Originale landen in `raw/` (von Git ausgeschlossen). Ins Repo gelangen nur anonymisierte Fassungen (`docs/01-functional/attachments/`, `mockups/`).
   * *Daten* (CSV, Excel, Datenbankauszug): Der Koordinator verweist auf `/apptrellis:anonymize`; das Modell sieht nur die Struktur.
   * *Screenshots:* Im Regelfall baut der `mockup-builder` das Bild als schematisches Mockup mit erfundenen Daten nach und beschreibt es. Verbietet das Regelwerk-Profil das Sehen echter Daten, wird stattdessen über `/apptrellis:anonymize` ein lokales Skript eingesetzt; der Koordinator weist darauf hin, Bilder nur über `raw/` einzugeben.
   * *Vorführung eines Altsystems:* Auf Wunsch führt der Projektleiter das Altsystem live im Browser vor, einschließlich Datenbankstruktur. Zulässig nur, wenn das Regelwerk-Profil das Sehen echter Daten nicht verbietet (ohne Regelwerk zulässig); bei Verbot lehnt der Koordinator die Vorführung ab und nennt den Grund. Die Anmeldung nimmt der Projektleiter selbst vor; der Koordinator gibt keine Zugangsdaten ein und ändert im Altsystem nichts. Inhalte von Feldern mit Passwörtern oder Passwort-Hashes werden weder ausgelesen noch notiert. Screenshots der Vorführung werden nicht gespeichert. Festgehalten werden nur Struktur, Abläufe und Mängel in `intake-notes.md` bzw. `legacy-analysis.md`; der `mockup-builder` baut Ansichten mit erfundenen Daten nach.
   * Echte Personendaten gelangen nie ins Repo (Mindestregel 7).
6. **Schritt 2: Herauskristallisieren.**
   1. `requirements-engineer` beauftragen: Feature-Liste (Kern-Features, unterstützende Features mit Angabe des dienenden Kern-Features, Bezug auf Anforderungen soweit vorhanden, sinnvoll zusammengefasst: „Verwalten“ schließt „Ansehen“ ein) und fachliche Rollen aus den Gesprächsnotizen ableiten; eine vorhandene fachliche Spezifikation dient nur dem Abgleich, nicht als Vorlage der Detailtiefe. Ebene: hoch, beim WAS, im Umfang der Vorlage (Umfangsgrenzen). Fachliche Objekte und Stufen der Lebenszyklen mit handelnden Rollen leitet er ebenfalls ab.
   2. `lifecycle-modeler` beauftragen (nach dem `requirements-engineer`, da er dessen Rollen und Objekte braucht): je fachliches Objekt ein Blockdiagramm (Text im Repo) mit Tabelle Stufe × Rolle, alle untereinander in einer Übersicht; Hilfs-Lebenszyklen (z.B. Konto) gekennzeichnet. Stufen: angelegt, gelesen, verändert, anderen Objekten zugewiesen, gelöscht.
   3. Ergebnis in `features-roles-lifecycles.md`.
   4. Der Koordinator legt dem Projektleiter die drei Ergebnisse (Feature-Liste, fachliche Rollen, fachliche Lebenszyklen) jeweils einzeln zur Bestätigung oder Änderung vor, mit Dateipfad. Ist aus dem Zuhören nicht klar, was Kern-Feature und was unterstützendes Feature ist, stellt er Nachfragen, ggf. unter Bezug auf Projektzweck oder -mehrwert.
   5. Sind die Lebenszyklen bestätigt und gibt es mehr als eine fachliche Rolle, setzt der Koordinator den `requirements-engineer` mit dem fachlichen Rollenkonzept fort (Abschnitt 4 der Datei): Matrix Rolle × Objekt × Operation, Sichtbarkeit je Rolle und Objekt, Abgrenzung der Rollen; schlankste Fassung (wenige, klar abgegrenzte Rollen; Berechtigungen nur, wo fachlich nötig), Rollen mit gleichen Befugnissen als Vorschlag zur Zusammenlegung. Der Koordinator legt es dem Projektleiter zur Bestätigung oder Änderung vor. Bei nur einer fachlichen Rolle entfällt der Schritt.
   6. Änderungswünsche des Projektleiters gehen als kleine Rückaufträge an denselben Fachexperten (Fortsetzen statt Neustart).
   7. Ist der Umfang groß oder prägt ein Ablauf über mehrere Objekte hinweg die Anwendung, schlägt der Koordinator ein Event Storming durch den `requirements-engineer` vor; der Projektleiter entscheidet. Bei grober Idee oder Schmerzpunkten eines bestehenden Ablaufs erfasst der `requirements-engineer` den Ablauf mit Kontext, klärt die Zuständigkeit der Systeme und entwickelt ein Zielbild.
7. **Schritt 3: Vollständigkeit und Konsistenz prüfen** (je Durchgang einmal vollständig).
   1. Geprüft wird auf derselben Ebene wie in Schritt 2: Features, fachliche Rollen, fachliche Lebenszyklen, Rollenkonzept. Nicht geprüft werden Detailfragen und implizite Anforderungen.
   2. Vor dem Vorlegen `rules/review-step3.md` lesen; `requirements-engineer` beauftragen, nach `rules/review-step3.md`: komprimierte Übersicht (je eine Tabelle für Features, Rollen, Lebenszyklen; Matrix des Rollenkonzepts), je Bereich Lücken und Widersprüche kurz benannt, Prüfauftrag neutral formuliert („Stelle fest, ob …“). `lifecycle-modeler`: Blockdiagramme mit Hinweisen auf lückenhafte Lebenszyklen (Auftrag ebenfalls nach `rules/review-step3.md`).
   3. Maßstab: Eine Lücke liegt vor, wenn ohne die Antwort eine Anforderung nicht formuliert werden kann oder ein Lebenszyklus nicht von der Anlage bis zur Löschung durchläuft (fehlende Stufe, fehlende handelnde Rolle, bei Zuweisung fehlendes Gegenstück im anderen Lebenszyklus), beim Rollenkonzept auch, wenn für eine Operation auf einem Objekt keine Rolle genannt ist, eine Rolle keine Tätigkeit hat oder die Sichtbarkeit nicht benannt ist. Ein Widerspruch liegt vor, wenn die Matrix einem Lebenszyklus widerspricht oder zwei Aussagen des Projektleiters nicht zugleich gelten können; die Fundstelle nennt beide. Denkbare zusätzliche Funktionen sind keine Lücke. Fundstellen, die eine naheliegende Annahme schließt, werden nicht einzeln vorgelegt; die Annahme wird beim Ausarbeiten getroffen und in der fachlichen Spezifikation als Annahme gekennzeichnet. „Vollständig, keine Fundstellen“ ist je Bereich ein vollwertiges Ergebnis.
   4. Dem Projektleiter werden Übersicht und Blockdiagramme (Dateipfade) vorgelegt. Rückfrage mit Optionen: *fertiger Gesamtvorschlag*, der alle Lücken schließt und Widersprüche auflöst, oder *einzeln*: je Fundstelle Vorschlag, dann Annahme, Änderung oder Vertagung. Vertagt der Projektleiter, wird die Fundstelle zurückgestellt (`deferred`).
   5. Entscheidungen über Funktionen oder das Datenmodell legt der Koordinator einzeln vor: in die fachliche Spezifikation überführen oder als `DEC` belassen. Eine Anforderung oder deren Änderung geht direkt in die Spezifikation, nicht ins Entscheidungsprotokoll.
8. **Schritt 4: Weiter oder zurück.** Sind alle Fundstellen bearbeitet, Rückfrage mit Optionen: bei Schritt 1 wieder anknüpfen oder mit dem Ausarbeiten fortfahren. Schritt 3 wird nicht von selbst wiederholt; nach der Bearbeitung werden nur die geänderten Stellen noch einmal betrachtet. Eine neue vollständige Prüfung gibt es nur, wenn der Projektleiter bei Schritt 1 wieder anknüpft.
9. **Schritt 5: Ausarbeiten** der fachlichen Spezifikation `docs/01-functional/requirements.md` im Umfang der Variante von `requirements`:

   | Variante | Umfang |
   |---|---|
   | H | Features, fachliche Rollen und fachliche Lebenszyklen, knapp |
   | T | zusätzlich Abnahmekriterien für Muss-Anforderungen |
   | E | vollständig, mit nicht-funktionalen und impliziten Anforderungen |

   Fachexperten, jeweils soweit nötig; voneinander unabhängige Aufträge parallel:
   * `requirements-organizer`: Listen (Excel, lose Texte) sortieren, kategorisieren, nach fachlicher Rolle ordnen; Anforderungen mit `REQ`-ID, nach Features gegliedert, mit Priorität, wo sinnvoll als User Story („Als [fachliche Rolle] muss / möchte / brauche ich [Funktion oder Operation], um [Zweck, Nutzen oder Mehrwert].“), mit Abnahmekriterien. Hängt eine Muss-Anforderung von einer Soll-Anforderung ab, wird das benannt und geklärt.
   * `rules-expert`: implizite Anforderungen aus Mindestregeln, Sicherheits-Grundanforderungen und, sofern zugeschaltet, dem Regelwerk; sie werden beim Ausarbeiten ergänzt, nicht in Schritt 3.
   * `design-advisor`: Gibt kein Regelwerk ein Design vor, Gestaltungsrichtungen als Mockups (Zahl nach `design-directions`: H eine Richtung, T und E zwei bis drei); der Projektleiter wählt; die Wahl wird als `DEC` protokolliert (Alternativen); aus ihr entsteht in Phase 2 die Design-Grundlage. Iterationen als Rückaufträge an denselben Fachexperten.
   * `mockup-builder`: Mockups der allgemeinen Richtung in `docs/01-functional/mockups/`; Nachbau von Screenshots mit erfundenen Daten.
   * `requirements-engineer`: auf Wunsch bei einem Vorgänger die Ist-Analyse `legacy-analysis.md` (Funktionen und Abläufe des Altsystems, Mängel, Struktur der Bestandsdaten); sie ist Quelle, nicht Teil der fachlichen Spezifikation.

   Aufbau der fachlichen Spezifikation, im Umfang der Projektkonfiguration, vom Allgemeinen zum Besonderen: (1) Ausgangslage und Ziel (kurz, aus `project-profile.md`), (2) Kern-Features und unterstützende Features als Überblick, (3) Begriffe, (4) fachliche Rollen, (5) fachliche Lebenszyklen mit Blockdiagramm, (6) Anforderungen nach Features, (7) Berechtigungen (welche technische Rolle welche Operation auf welchem Objekt und welche Datensätze; bei mehr als einer fachlichen Rolle), (8) nicht-funktionale Anforderungen (Performance, Datenschutz, Barrierefreiheit), (9) Daten (Testdaten; zu übernehmende Bestandsdaten). Überblick vorn, Inhaltsverzeichnis mit Sprungmarken, Änderungsprotokoll am Ende. Anforderungen beschreiben das Zielsystem; Bezüge auf ein Altsystem nur, wo inhaltlich nötig. Festlegungen zum WIE stehen in `design-notes.md`. Annahmen aus Schritt 3 sind als Annahme gekennzeichnet.

   Fachexperten, die Mockups liefern, rendern sie im Browser und prüfen sie anhand eines Screenshots gegen den Auftrag (Inhalte, Zuordnungen, Beschriftungen), bevor sie berichten; der Rückbericht nennt, was geprüft wurde.
10. **Zurückgestellte Fragen aufgreifen.** Vor der Übergabe zur Freigabe greift der Koordinator alle zurückgestellten Fragen der Phase wieder auf. In eine spätere Phase verschiebt er eine Frage nur auf ausdrückliche Entscheidung des Projektleiters (`DEC`).
11. **Schritt 6: Freigabe.** Der Koordinator übergibt die fachliche Spezifikation an `/apptrellis:approve` (Tor `functional-spec`; die Schritte `functional-basis` und `functional-mockups` vorher oder im selben Zug): zurückgestellte Fragen (`approve` hält an und greift sie auf; Freigabe trotz offener Frage nur bei ausdrücklicher Verschiebung in eine spätere Phase per `DEC`, A-06), Prüfbericht (Prüfung nach `independent-review`: Variante H auf Wunsch, in jeder Variante empfohlen bei Rechte- und Sichtbarkeitsregeln; T fachliche Spezifikation; E vor jeder Freigabe), bei einer Revision Vollständigkeitsprüfung durch den `requirements-reviewer` (leerer Kontext) gegen Gesprächsnotizen und Vorversion. Nur `approve` setzt den Freigabestand (B-16).
12. **Lernen aus der Zusammenarbeit.** Ändert, korrigiert oder verwirft der Projektleiter ein Ergebnis oder die Arbeitsweise, leitet der Koordinator eine Erkenntnis (`LRN`) ab, legt sie in einem Satz zur Bestätigung vor und trägt sie in `ways-of-working.md` ein.
13. **Abschluss.** Ist das Sitzungsziel weitgehend erreicht, kurze Gratulation und Nennung der Stelle, an der sich die Arbeit unterbrechen lässt. Folge-Befehle mit Zweck: `/apptrellis:anonymize` (übernommene Daten und Screenshots anonymisieren), `/apptrellis:approve` (Prüfbericht und Freigabevorlage), `/apptrellis:design` (nach Freigabe: Phase 2), `/apptrellis:status`.

## Ergebnisse

| Datei | Status |
|---|---|
| `docs/01-functional/intake-notes.md` | Gesprächsnotizen; kein Freigabestand |
| `docs/01-functional/features-roles-lifecycles.md` | Features, Rollen, Lebenszyklen mit Blockdiagrammen, Rollenkonzept; Phasenschritt `functional-basis` |
| `docs/01-functional/requirements.md` | fachliche Spezifikation; Phasenschritt `functional-spec` (Tor) |
| `docs/01-functional/design-notes.md` | Vormerkungen für Phase 2 |
| `docs/01-functional/legacy-analysis.md` | optional, bei Vorgänger auf Wunsch |
| `docs/01-functional/mockups/` | Mockups der allgemeinen Richtung; Phasenschritt `functional-mockups` |
| `docs/00-project/open-questions.md` | `OQ`-Einträge (`open`, `deferred`, `resolved`) |
| `docs/00-project/decisions.md` | `DEC` für Entscheidungen mit Alternativen (Gestaltungsrichtung, Vertagung in spätere Phase, Funktions-/Datenmodellentscheidungen) |
| `docs/00-project/ways-of-working.md` | bestätigte `LRN` |

Rückbericht im Gespräch: Stand, erreichte Schritte, offene und zurückgestellte Fragen, Folge-Befehle. Berichte von Fachexperten gehen nur als Zusammenfassung an den Koordinator; Ergebnisse sind Dateien.

## Regeln und Grenzen

* Es gelten `rules/core-rules.md`, `rules/security-baseline.md`, `rules/conversation.md`, `rules/review.md`, ein zugeschaltetes Regelwerk und `ways-of-working.md`.
* Aufträge an Fachexperten nach `rules/delegation.md` enthalten Auftrag, Dateien als Pflichtlektüre („muss vollständig gelesen werden“) getrennt von Nachschlagedateien, geltende Regeln (einschließlich Regelentscheidungen und Ausnahmen), Projektkonfiguration wobei die Pflichtlektüre aus dem Plugin (Regeln, Vorlagen) in der Datei des Fachexperten steht und im Auftrag nicht wiederholt wird; der Rückbericht nennt die gelesenen Dateien; fehlt eine Pflichtdatei, gibt der Koordinator den Auftrag zurück.
* Prüfaufträge sind neutral formuliert und nennen Prüfliste und `rules/review.md`; der Koordinator liest vorher `rules/findings.md`.
* Prüfbefunde, deren Behebung das Verhalten für den Nutzer ändert, legt der Koordinator vor; ohne Rückfrage behebt er nur Inkonsistenzen ohne fachliche Wirkung. Entscheidungsvorlagen (Befund, Optionen, Empfehlung) stehen in einer Datei; im Gespräch wird darauf verwiesen.
* Keine Technologie-Empfehlung, keine Festlegung von Oberflächendetails, keine Zeile Code.
* Keine echten Personendaten im Repo; Passwörter und Passwort-Hashes werden nie notiert.
* Der Koordinator setzt in diesem Befehl keinen Freigabestand.
* Schreibrechte der Fachexperten laut KI-Umsetzung 3.4.

## Modellklasse und Werkzeuge

* Koordinator: Hauptsitzung.
* Fachexperten: `requirements-engineer` (hoch), `requirements-organizer` (mittel), `lifecycle-modeler` (mittel), `rules-expert` (mittel), `design-advisor` (mittel), `mockup-builder` (mittel); beim Anstoß der Freigabe über `approve` `requirements-reviewer` (mittel) und `independent-reviewer` (hoch).
* Werkzeuge (Plattformbegriffe): Datei lesen und schreiben, Rückfrage mit Optionen, Fachexperten beauftragen (parallel und fortsetzend), Browser (Vorführung eines Altsystems, Rendern von Mockups), Befehl ausführen (lokale Anonymisierungsskripte über `anonymize`).

## Abnahme

1. Ein Durchlauf des Befehls beginnt mit Eröffnung (Phase 1, Ziel, Stand) und Frage nach dem Sitzungsziel und endet mit einer Liste der Folge-Befehle mit Zweck.
2. In Schritt 1 stellt der Koordinator Verständnisfragen und fragt wiederholt nach Vollständigkeit; er macht keine Vorschläge.
3. Die Feature-Liste ist zweistufig; jedes unterstützende Feature nennt das Kern-Feature, dem es dient; die Zahl der Features liegt innerhalb der Umfangsgrenzen der Vorlage.
4. Fachliche Rollen und Lebenszyklen liegen vor; jeder Lebenszyklus hat Blockdiagramm und Tabelle Stufe × Rolle; Hilfs-Lebenszyklen sind gekennzeichnet; alle stehen in einer Übersicht.
5. Feature-Liste, Rollen und Lebenszyklen wurden dem Projektleiter einzeln zur Bestätigung oder Änderung vorgelegt; bei mehr als einer fachlichen Rolle danach das Rollenkonzept (Matrix mit Sichtbarkeit, Abgrenzung, Vorschlag zur Vereinfachung oder „keine“).
6. Schritt 3 liefert je Bereich Lücken und Widersprüche nach dem Maßstab oder „vollständig, keine Fundstellen“; er prüft nur auf der Ebene von Schritt 2 und wird je Durchgang nur einmal vollständig ausgeführt; fehlende Fundstellen führen nicht zu einer weiteren Prüfung.
7. Der Projektleiter erhält die Wahl zwischen Gesamtvorschlag und einzelner Bearbeitung; bei „später“ oder Vertagung entsteht eine zurückgestellte Frage, die vor der Freigabe wieder aufgegriffen wird.
8. Fundstellen, die eine naheliegende Annahme schließt, werden nicht einzeln vorgelegt und stehen in der fachlichen Spezifikation als Annahme.
9. Eine vom Projektleiter genannte oder geänderte Anforderung steht in `requirements.md` (neue Version, Änderungsprotokoll), nicht als `DEC`.
10. Eine Anforderung zum WIE steht in `design-notes.md`; beim ersten Vorkommen gab es den Hinweis auf Phase 2; eine technische Detailfrage an einer Anforderung trägt den Vermerk „Entscheidung im Entwurf“.
11. Die fachliche Spezifikation hat den Aufbau mit neun Abschnitten, beginnt mit Ausgangslage und Ziel, enthält Überblick und Inhaltsverzeichnis, hat das Änderungsprotokoll am Ende und entspricht im Umfang der Variante von `requirements` (H knapp; T mit Abnahmekriterien für Muss-Anforderungen; E mit nicht-funktionalen und impliziten Anforderungen).
12. Anforderungen tragen `REQ`-IDs; funktionale Anforderungen stehen, wo sinnvoll, als User Story in der vorgegebenen Form; Bezüge auf ein Altsystem stehen nur, wo inhaltlich nötig.
13. Ohne Regelwerk-Design legt der `design-advisor` so viele Gestaltungsrichtungen vor, wie die Variante von `design-directions` vorsieht; mit Regelwerk-Design entfällt er.
14. Eine Vorführung eines Altsystems wird abgelehnt, wenn das Regelwerk-Profil das Sehen echter Daten verbietet; sonst gibt der Koordinator keine Zugangsdaten ein, ändert nichts, notiert keine Passwort- oder Hash-Inhalte und speichert keine Screenshots der Vorführung.
15. Im Repo liegen nach dem Befehl keine echten Personendaten; Originale liegen nur in `raw/`.
16. Mockups sind vom Fachexperten im Browser gerendert und geprüft; der Rückbericht nennt, was geprüft wurde.
17. Jeder Fachexperten-Auftrag listet Pflichtlektüre getrennt von Nachschlagedateien; der Rückbericht nennt die gelesenen Dateien.
18. `idea` setzt keinen Freigabestand.

## Annahmen und offene Punkte

* Annahme: Der Koordinator führt `intake-notes.md` selbst fort; die Quellen nennen dafür keinen Fachexperten.
* Annahme: Die Reihenfolge `requirements-engineer`, dann `lifecycle-modeler` ergibt sich daraus, dass dieser die Rollen und Objekte jenes braucht.
* Annahme: Ein Event Storming schlägt der Koordinator vor; der Projektleiter entscheidet („kann“ im Konzept).
* Annahme: Die Wahl der Gestaltungsrichtung wird als `DEC` protokolliert (Entscheidung mit Alternativen).
* Annahme: Dass `idea` bei Schritt 6 (Freigabe) an `approve` übergibt, folgt daraus, dass nur `approve` den Freigabestand setzt (KI-Umsetzung 5). Erledigt (B-16): `approve` setzt `submitted` beim Zeigen der Freigabevorlage.
* Offen: Umfang der Mockups in Phase 1 (Annahme: Kernansichten zur Bestätigung der Anforderungen); Konzept und KI-Umsetzung sagen nur „allgemeine Richtung“.
* Offen: Umfang der impliziten Anforderungen in den Varianten H und T (das Konzept nennt sie nur für E).
* Erledigt: Umfangsgrenzen und Beispiel der Vorlage für Schritt 2 (KI-Umsetzung 9, Nr. 13) und Prüfliste „fachliche Spezifikation“ (Nr. 12) liegen in TPL-05 und TPL-08 vor.
* Offen: Wie sich dialogische Abläufe prüfen lassen (KI-Umsetzung 9, Nr. 15); die Abnahmekriterien oben sind für die Evals entsprechend zu übersetzen.

## Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-06 (`approve` hält bei zurückgestellten Fragen an), B-09 (`requirements-reviewer` als Prüf-Experte), B-16 (`submitted` durch `approve`); KI-Umsetzung 9 Nr. 12, 13 erledigt |
| 0.1.2 | 2026-12-14 | Verweise auf Erkenntnisse aus Testdurchläufen entfernt; Inhalte sind Teil von Konzept und KI-Umsetzung |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.1.0 | 2026-12-14 | Token-Sparsamkeit Stufe 1: Start über `tools/brief.py` (TOL-09), Leseliste nach `rules/reading.yaml`, Aufträge nach `rules/delegation.md` und `rules/agent-contract.md` |
| 1.2.0 | 2026-12-14 | Token-Sparsamkeit Stufe 2: Auftrag nennt nur Projektdateien als Pflichtlektüre (Plugin-Pflichtlektüre steht in der Datei des Fachexperten); allgemeine Regeln nicht wiederholt |
| 1.3.0 | 2026-12-16 | W-16: fachliches Rollenkonzept als letzter Teil von Schritt 2, Maßstab und Übersicht in Schritt 3; W-17: Freigabe je Phasenschritt, kein Status im Dokumentkopf; freigegeben durch den Projektleiter |
