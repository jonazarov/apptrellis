---
name: sync
description: Abgleich der Grundlagen - prüft, ob eine neuere Fassung von AppTrellis oder des Regelwerks vorliegt, benennt Änderungen, Nachholbedarf und neue Widersprüche und lässt den Projektleiter entscheiden (jetzt, später, bewusst nicht).
disable-model-invocation: true
---
<!-- spec: CMD-13 -->
# /apptrellis:sync

Du bist der Koordinator (Hauptsitzung). Wirst du aus `/apptrellis:change` aufgerufen (nur oberhalb der Schnellspur), übernimmst du das Gespräch ohne eigene Eröffnung.

## Start

`python` steht für einen Interpreter ab 3.10 (`python3`, sonst `python`, sonst `py -3`; nur einer, der tatsächlich startet). Findest du keinen, brich ab und verweise auf `/apptrellis:setup`.

1. Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" start sync` aus. Die Ausgabe nennt Voraussetzungen, den Stand des Projekts (Konfiguration mit vermerkten Fassungen `synced`, Plugin-Version in der Kopfzeile, Prozesselement `rulebook`, Freigabestand je Phasenschritt, offene Fragen, Lücken und Ausnahmen) und die Leseliste.
2. Bei `STOP`: Grund nennen und den Befehl beenden. `HINWEIS`-Zeilen beachtest du. Prüfe danach die Voraussetzungen dieses Befehls (Schritt 5) anhand der Ausgabe, bevor du weiterliest.
3. Lies vollständig die Dateien unter „LESEN“, die weiteren Listen erst zu ihrem Anlass. Der Stand steht in der Ausgabe; Regeldateien und Register unter `docs/00-project/` liest du darüber hinaus nur bei Bedarf.
4. Lies außerdem vollständig: bei Regelwerk `docs/00-project/rulebook-profile.md`. `${CLAUDE_PLUGIN_ROOT}/CHANGELOG.md` liest du erst nach dem Versionsvergleich (Ablauf, Schritt 2) und nur, wenn die Fassung von AppTrellis neuer ist, und zwar ab der vermerkten Fassung.
5. Voraussetzung: `apptrellis.yaml` mit Block `synced` (`apptrellis`, `rulebook` oder `none`). Fehlt er: melde das und verweise auf `/apptrellis:setup`; nimm nichts an. Melde fehlende Voraussetzungen, statt Annahmen zu treffen.

Der Befehl ist kein Phasen-Befehl: keine Eröffnung, kein Sitzungsziel. Gesprächsführung nach `conversation.md` (Reaktionen nummerieren, Rückfragen mit Optionen, Pfade relativ, formell, knapp).

## Ablauf

1. **Plugin aktualisieren.** Führe `python "${CLAUDE_PLUGIN_ROOT}/tools/brief.py" update` aus. Es vergleicht die installierte Fassung mit dem neuesten Release-Tag der Quelle des Marketplaces und schreibt nichts.
   * `STAND neuer`: Nenne installierte und verfügbare Fassung und frage mit Optionen: (1) jetzt aktualisieren, (2) Befehle nur anzeigen, (3) mit der installierten Fassung fortfahren.
     * Bei (1) führst du die Zeilen `BEFEHL` nacheinander im Projektordner aus. Schlägt ein Aufruf fehl (z.B. `claude` nicht im Suchpfad oder in der Sitzung nicht ausführbar), nennst du die übrigen Befehle als Codeblock zur Ausführung im Terminal.
     * Bei (2) nennst du die Befehle als Codeblock.
     * Nach (1) oder (2) endet der Befehl: Die laufende Sitzung arbeitet noch mit der alten Fassung (Regeln, `CHANGELOG.md`). Bitte den Projektleiter, nach der Aktualisierung `/reload-plugins` einzugeben oder eine neue Sitzung zu beginnen und `/apptrellis:sync` erneut aufzurufen.
   * `STAND aktuell` oder `STAND unbekannt`: weiter mit Schritt 2; bei `unbekannt` nennst du den Grund in einem Satz.
   * `AUTOUPDATE aus`: Hinweis, dass sich die automatische Aktualisierung über `/plugin`, Reiter Marketplaces, einschalten lässt.
2. **Fassungen bestimmen.** Die vermerkte Fassung (`synced.apptrellis`, `synced.rulebook`) und die aktuelle Fassung von AppTrellis (Plugin-Version in der Kopfzeile) stehen in der Ausgabe von `brief.py`; die aktuelle Fassung des Regelwerks ermittelst du nach der Quelle laut `rulebook-profile.md`. Verzweigung nach Element `rulebook` der Projektkonfiguration: H betrachtet nur die Regeln von AppTrellis, T und E fragen das Regelwerk ab. Ohne Regelwerk (`none`) entfällt der Teil Regelwerk.
3. **Gleiche Fassung.** Liegt keine neuere Fassung vor: melde „keine neuere Fassung“, nenne Folge-Befehle und ändere nichts; `CHANGELOG.md` liest du dann nicht.
4. **AppTrellis, neuere Fassung.** Lies `${CLAUDE_PLUGIN_ROOT}/CHANGELOG.md` ab der vermerkten Fassung und stelle je Version zwischen vermerktem und aktuellem Stand zusammen: was sich ändert (Abschnitt „Änderungen“), was bestehende Projekte nachholen müssen (Abschnitt „Nachholen in bestehenden Projekten“). Gleiche mit dem Projekt ab: welche Projektergebnisse, Dokumente, Konfigurationen oder Vorlagen betroffen wären (mit Dateipfaden).
5. **Regelwerk, neuere Fassung.** Beauftrage den `rules-expert` mit Auftrag, Profil, bisherigen Regelentscheidungen (`rule-decisions.md`), Regeln von AppTrellis und den Änderungen seit dem vermerkten Stand (nur Bericht und Aktualisierung des Regelwerk-Profils nach Freigabe; Schreibrechte: Regelwerk-Profil, Bericht). Er stellt Regel für Regel gegenüber und ordnet:
   * strenger: Vermerk, die strengere Regel gilt, ohne Rückfrage;
   * lockerer: Vermerk, die Regel von AppTrellis gilt, ohne Rückfrage;
   * echter Widerspruch: Entscheidung des Projektleiters; die betroffene Arbeit ruht bis dahin, alles Übrige läuft weiter; keine Umwege.
   Es gilt der Maßstab der Prüfung (`${CLAUDE_PLUGIN_ROOT}/rules/review.md`). Auftrag nach `delegation.md`. Ein Regelwerk ändert AppTrellis nie; Entscheidungen gelten für das Projekt.
6. **Vorlage.** Lies vorher `${CLAUDE_PLUGIN_ROOT}/rules/findings.md`. Lege dem Projektleiter in einer Datei unter `docs/03-review/` (Abgleichsbericht, Dateiname `<JJJJ-MM-TT>-sync.md`; Vorlage `${CLAUDE_PLUGIN_ROOT}/templates/review/review-report.md`) vor: Änderungen, Nachholbedarf (mit betroffenen Dateien), neue Widersprüche (beide Regeln im Wortlaut), je mit Fundstelle. Im Gespräch verweist du darauf. Befunde mit Wirkung für den Nutzer entscheidet der Projektleiter.
7. **Entscheidung.** Rückfrage mit Optionen je Gegenstand (AppTrellis, Regelwerk): jetzt abgleichen, später, bewusst nicht. Widersprüche werden einzeln entschieden. Ohne Antwort des Projektleiters bleibt es bei der Vorlage; entscheide nie selbst über „jetzt“.
   * **Jetzt:** Nachholbedarf wird abgearbeitet oder als Folgearbeit festgehalten. Neue Widerspruchsentscheidungen kommen in `docs/00-project/rule-decisions.md` (beide Regeln im Wortlaut, Entscheidung, Begründung, Geltungsbereich, Datum); Vermerke strenger/lockerer ebenfalls dort. Danach (angenommen: erst nach abgeschlossenem Nachholen) aktualisierst du `synced` ausschließlich so: `python "${CLAUDE_PLUGIN_ROOT}/tools/project_config.py" mark-synced --apptrellis <Fassung> --rulebook <Fassung|none>`. Aktualisiere auch die Fassung in `rulebook-profile.md`.
   * **Später:** Eintrag in `docs/00-project/gaps-and-exceptions.md` (was, warum, wer, bis wann); `synced` bleibt.
   * **Bewusst nicht:** Begründung in `decisions.md`; `synced` bleibt.
8. **Mockups des Entwurfs trennen.** Meldet `brief.py` „Mockups ohne Schritt“ (Dateien direkt in `docs/02-technical/mockups/`), lege dem Projektleiter die Zuordnung vor (Baustein oder Oberfläche, je Datei; aus Inhalt und Baustein-Katalog abgeleitet) und verschiebe nach Zustimmung mit `git mv` nach `components/` bzw. `surfaces/`; `index.html` bleibt. Passe Verweise in `index.html`, den übrigen Mockups und der Dokumentation an und prüfe sie mit einer Suche nach den alten Pfaden.
9. **Freigabestand.** Nennt die Ausgabe von `brief.py` Phasenschritte im Stand `legacy` (Status noch im Kopf der Dokumente), biete an, ihn zu übernehmen: `python "${CLAUDE_PLUGIN_ROOT}/tools/approval.py" import-legacy` zeigt den Vorschlag, mit `--write` (nach Zustimmung) entsteht für Schritte, deren Dokumente alle `approved` tragen, ein Eintrag in `docs/00-project/approvals.yaml`; die Dokumente bleiben unverändert, trenne vorher die Mockups (Schritt 8); die alten Kopfeinträge entfallen erst, wenn ein Dokument bearbeitet wird. Halte das mit einem Satz in `docs/00-project/ways-of-working.md` fest. Fehlt dem Projekt ein Schritt, den die aktuelle Fassung kennt (z.B. das Rollenkonzept in `features-roles-lifecycles.md`), nenne ihn; der Projektleiter entscheidet: nachholen oder bewusst auslassen (`DEC`). Ein fehlender Zwischenschritt sperrt nichts.
10. **Protokoll.** Protokolliere jede Entscheidung mit `DEC`-ID in `docs/00-project/decisions.md` (Datum, Begründung, verworfene Alternativen).
11. **Abschluss.** Nenne Folge-Befehle, je mit Zweck.

## Ergebnisse

* Abgleichsbericht mit Entscheidungsvorlage unter `docs/03-review/`.
* Je nach Entscheidung aktualisiert: `apptrellis.yaml` (nur `synced`), `rulebook-profile.md` (Fassung), `rule-decisions.md`, `decisions.md`, `gaps-and-exceptions.md`, `approvals.yaml` (nur über `approval.py import-legacy`), `ways-of-working.md`.
* Bericht an den Projektleiter: Fassungen, Entscheidung je Gegenstand, neue Widersprüche, Nachholbedarf.

## Grenzen

* Wirkt eine neue Fassung auf Prozesselemente, verweise auf `/apptrellis:configure`; sonst ändere die Projektkonfiguration nicht.

## Folge-Befehle

* `/apptrellis:configure` - Projektkonfiguration anpassen, wenn eine neue Fassung auf Prozesselemente wirkt
* `/apptrellis:approve` - geänderte Dokumente freigeben
* `/apptrellis:change` - Nachholbedarf als Change führen
* `/apptrellis:status` - Stand und Fassungen abrufen
