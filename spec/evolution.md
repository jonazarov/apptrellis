# AppTrellis – Weiterentwicklung

Stand: 09.12.2026

Ideen, zurückgestellte Varianten und offene technische Punkte zu AppTrellis selbst. Einträge sind nicht beschlossen. Status: offen, zurückgestellt, verworfen, übernommen.

## Zurückgestellte Varianten

| Nr. | Thema | Inhalt | Stand heute | Status |
|---|---|---|---|---|
| W-01 | Abhängigkeiten: abgeschwächte Prüfung | Der Agent prüft selbst, ob ein Paket existiert und gepflegt wird, und führt neue Abhängigkeiten in der Freigabevorlage auf. Der Mensch bestätigt nur die Liste. | Mindestregel 8: Ein Mensch prüft. | zurückgestellt |
| W-02 | Release: strengere Variante | Merge und Release-Tag nie durch Agenten; Absicherung über eine geschützte Umgebung auf GitHub mit Pflichtfreigabe. | Agent darf nach ausdrücklicher Bestätigung. | zurückgestellt |
| W-03 | Schutzbedarf als eigenes Merkmal | Neben der Projektklasse ein Merkmal für die Schutzwürdigkeit der Daten, das Prüfungen unabhängig von der Klasse verschärft. | Aufgenommen: Schutzbedarf mit Untergrenzen für Prozesselemente (Konzept, Abschnitt „Schutzbedarf“). | übernommen |
| W-04 | Anforderungsaufnahme durch Fachbereiche | Eigener Agent außerhalb des Projekts (erprobt mit Langdock), der Anforderungen im Gespräch erfasst und ein Protokoll liefert; denkbar mit Ablage in einem gemeinsamen Ordner (z.B. SharePoint). | Entfallen; der Projektleiter führt die Gespräche und lässt die KI mitlaufen. | verworfen |

## Ideen

| Nr. | Thema | Inhalt | Status |
|---|---|---|---|
| W-05 | Regelwerk-Profile wiederverwenden | Ein einmal erstelltes und freigegebenes Regelwerk-Profil in weiteren Projekten derselben Organisation nutzen, statt es je Projekt neu zu erzeugen. | offen |
| W-06 | Name | „AppTrellis“ vor externer Verwendung auf Marken und Domains prüfen. | offen |
| W-07 | Migration in geschützter Umgebung | Hinweis im Befehl `migrate`, wo der Lauf mit echten Daten erfolgen darf, wenn eine Organisation dafür eine freigegebene Umgebung hat. | offen |

## Offene technische Punkte

| Nr. | Punkt | Klärung |
|---|---|---|
| W-08 | Hook „Kein Code ohne freigegebene Spezifikation“: Zuordnung von Code zu Dokument | Erstellung der Dateien |
| W-09 | Sperrregeln unter Windows: Erfassen sie auch PowerShell-Befehle? | Test |
| W-10 | Zwei Plugins nebeneinander (AppTrellis und das Plugin eines Regelwerks) | Test |
| W-11 | Werkzeuge zu Power Platform, HubSpot und Produktionsserver | Erstellung der Dateien |
| W-12 | Lokale Texterkennung für das Unkenntlichmachen von Screenshots | Test |
| W-13 | Modellzuordnung der Fachexperten | Durchlauf |
| W-14 | Marketplace-Name im Plugin-Repo festlegen; die Repo-Vorlage setzt ihn voraus | Erstellung der Dateien (Plugin-Repo) |
| W-15 | Format der maschinenlesbaren Baustein-Definitionen als Schema für `check_config.py` | Erstellung der Dateien |
