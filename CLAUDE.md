# Arbeiten im Plugin-Repo AppTrellis

Diese Datei gilt für Sitzungen in diesem Repo (Entwicklung des Plugins). Sie gehört nicht zum Plugin unter `plugin/` und wird nicht an Projekte ausgeliefert.

## Versionserhöhung nach Freigabe

Nach jeder Freigabe von Änderungen (Status `approved` gesetzt) und vor jedem Push prüfst du, ob die Version des Plugins zu erhöhen ist (PKG-04, Regel 4):

1. `python scripts/check_spec.py` ausführen. Ohne `--base` vergleicht es mit dem neuesten Release-Tag `v<x.y.z>`.
2. Meldet es `VERSION_NOT_RAISED` (oder hat sich seit dem letzten Tag etwas unter `plugin/` geändert), schlägst du dem Projektleiter die neue Version nach dem Schema in PKG-04 vor (`x` erzwingt Nachziehen, `y` neue oder geänderte Funktion, `z` Korrektur; vor `1.0.0` bleibt `x` gleich 0).
3. Nach Zustimmung: `version` in `plugin/.claude-plugin/plugin.json` erhöhen; in `plugin/CHANGELOG.md` den Abschnitt „Unveröffentlicht“ in `## <x.y.z> – <JJJJ-MM-TT>` überführen und darüber einen leeren Abschnitt „Unveröffentlicht“ anlegen; „Nachholen in bestehenden Projekten“ prüfen.
4. Nach dem Push den Tag `v<x.y.z>` setzen und pushen, nur auf Anweisung des Projektleiters (Mindestregel 5).

Meldet `check_spec.py` die Warnung `NO_RELEASE_TAG`, fehlt der Vergleichsstand: Projektleiter darauf hinweisen.

Ohne erhöhte Version erreicht eine Änderung die Projekte nicht: Die Plattform aktualisiert das Plugin nach der Versionsnummer, und `/apptrellis:sync` vergleicht `synced.apptrellis` in `apptrellis.yaml` mit ihr.
