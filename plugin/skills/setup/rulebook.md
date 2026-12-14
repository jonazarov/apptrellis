<!-- spec: CMD-01 -->
# setup: Regelwerk zuschalten

Teil von `/apptrellis:setup`, Schritt 5. Wird nur gelesen, wenn die Variante T oder E gilt und der Projektleiter ein Regelwerk angegeben hat. Vorher: `${CLAUDE_PLUGIN_ROOT}/rules/delegation.md`.

1. Erfrage die Quelle (Repo, Ordner oder Dokumente).
2. Beauftrage den Fachexperten `rules-expert` mit dem Regelwerk-Profil `docs/00-project/rulebook-profile.md` mit den sechs Punkten: Quelle und Fassung; Fundort der verbindlichen Regeln und der Angebote; mitgebrachte Vorlagen; ergänzte oder ersetzte Skills und Prüf-Agenten; Vorgaben zu Design, Technologie und Kennzeichnungen; ob das Modell echte Personendaten sehen darf.
3. Lege das Profil dem Projektleiter zur Freigabe vor.
4. Beauftrage den `rules-expert` mit dem Erstabgleich, Regel für Regel gegenüber den Regeln von AppTrellis; Ergebnis in `docs/00-project/rule-decisions.md` (`RD`-IDs). Strengeres Regelwerk: Vermerk, die strengere Regel gilt, ohne Rückfrage. Lockereres Regelwerk: Vermerk, die Regel von AppTrellis gilt, ohne Rückfrage. Echter Widerspruch: beide Regeln im Wortlaut, Rückfrage mit Optionen; der Projektleiter entscheidet; protokolliere die Entscheidung mit Begründung, Geltungsbereich und Datum als `DEC`; die betroffene Arbeit ruht bis dahin, alles Übrige läuft weiter.
5. Vermerke die Fassung des Regelwerks in `apptrellis.yaml` (`synced.rulebook`, über `project_config.py`).
6. Bringt das Regelwerk ein eigenes Plugin mit, weise darauf hin, es neben `apptrellis` zu installieren.
7. Verbietet das Profil, dass das Modell echte Personendaten sieht, weise darauf hin, Bilder nur über `raw/` einzugeben und kein Altsystem vorzuführen.
8. Gibt das Regelwerk ein Design vor, vermerke das im Profil; sonst wird in Phase 1 der `design-advisor` tätig.

Aufträge an den `rules-expert` nach `delegation.md`: Pflichtlektüre aus dem Projekt sind die Quelle des Regelwerks und `apptrellis.yaml`; Modellklasse mittel.
