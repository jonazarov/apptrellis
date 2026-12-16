# AppTrellis – Konzept

Stand: 16.12.2026

AppTrellis ist ein Satz aus Fachexperten, Befehlen und Regeln für die KI-gestützte Anwendungsentwicklung. Der Name verbindet „App“ mit „Trellis“ (Rankgitter): Anwendungen wachsen geordnet an einem Gerüst. Das Versprechen: von der ersten Idee über die fachliche und technische Umsetzung bis zur Produktion aus einer Hand, und danach dauerhaft einheitlich und wartbar. Es ist der Versuch, den Geschwindigkeitsvorteil aus Vibe Coding mit der Zuverlässigkeit klassischer Anwendungsentwicklung zu vereinen durch Konsistenz und Zuverlässigkeit by Design.

# Meine Vision
Ich selbst möchte der KI gegenüber wechselnd in der Rolle des Kunden oder des Projektleiters auftreten. Die Umsetzung meiner Ideen in den verschiedenen Phasen eines Projekts soll ein virtuelles Team an Fachexperten durchführen, von denen jeder je nach Bedarf ein passendes Modell und die passenden Einstellungen, Prompts, Skills, Werkzeuge usw. hat. Mir schwebt ein dokumentationsbasierter Ansatz vor, der nicht auf einen konkreten Chatverlauf beschränkt ist. D.h. die im Laufe der Unterhaltungen mit den Fachexperten entwickelten Ergebnisse werden in Form von Artefakten dokumentiert. Jeder neue Fachexperte sowie auch weitere menschliche Mitarbeiter, die ggf. zum Projekt hinzustoßen, können dann auf der Basis des dokumentierten Stands weitermachen. Wie das technisch abgebildet wird, legt das Dokument „KI-Umsetzung“ fest.

# Begriffe und Sprache

Name, Befehle, Namen der Fachexperten sowie Datei- und Ordnernamen sind englisch. Inhalte (Konzept, Spezifikationen, Dokumentation) bleiben deutsch.

| Begriff | Bedeutung |
|---|---|
| Projektleiter | Der Mensch, der das virtuelle Team beauftragt, entscheidet und freigibt. Verantwortlich ist immer er, nicht der Agent. |
| Koordinator | Der Agent, mit dem der Projektleiter spricht und der die Fachexperten beauftragt. |
| Fachexperte | Ein Subagent mit fester Rolle, eigenem Modell und eigenen Werkzeugen. |
| Werkzeug | Etwas, das ein Agent tatsächlich tun kann (Datei lesen, Befehl ausführen, auf ein System zugreifen); angeschlossen über MCP. |
| Hook | Eine technisch erzwungene Regel der Arbeitsumgebung (Harness). |
| Regelwerk | Vorgaben einer Organisation für ihre Anwendungen. |
| Projektklasse | H – Hobby, T – Tool oder E – Enterprise; legt den Standard der Prozesselemente fest. |
| Projektkonfiguration | Die im Repo festgeschriebenen Varianten der Prozesselemente für dieses Projekt. |
| Fachliche Rolle | Eine Gruppe von Nutzern mit denselben Aufgaben und Befugnissen, wie sie sich aus der fachlichen Beschreibung ergibt. Sie muss nicht zwangsläufig mit der technischen Benutzerrolle, wie sie später im System implementiert wird, zusammenfallen. |
| Kern-Feature | Feature, das für sich einen fachlichen Mehrwert der Anwendung bietet; davon gibt es wenige. |
| Unterstützendes Feature | Feature, das nötig ist, damit Kern-Features funktionieren (z.B. Stammdaten verwalten), für sich aber keinen Mehrwert bietet. Es nennt die Kern-Features, denen es dient. |
| Fachliches Rollenkonzept | Gesamtsicht je fachlicher Rolle: welche Operation sie auf welchem fachlichen Objekt ausführt, welche Datensätze sie sieht und worin sie sich von den anderen Rollen unterscheidet. Grundlage des Rechtemodells. |
| Fachlicher Lebenszyklus | Was mit einem fachlichen Objekt von der Anlage bis zur Löschung geschieht: angelegt, gelesen, verändert, anderen Objekten zugewiesen, gelöscht, je Stufe mit den handelnden fachlichen Rollen. Ein Hilfs-Lebenszyklus betrifft ein Objekt, das nur der Durchführung dient (z.B. Konto). |
| Prototyp | Vorführbarer Stand der Phase 3 mit Musterdaten. Der Prototyp-Stand selbst kommt nie in Produktion; sein Code kann in der Umsetzung übernommen werden, nachdem er gegen alle Regeln geprüft und korrigiert wurde. |
| Baustein | Wiederverwendbares Element der Oberfläche (Tabelle, Formular, Modal …), einmal gebaut und je Verwendung konfiguriert. |
| Rechtemodell | Zentrale Festlegung, welche technische Rolle welche Operation auf welchem Objekt in welchem Sichtbarkeitsbereich ausführen darf; einmal festgelegt, an einer Stelle durchgesetzt. |
| Sichtbarkeitsbereich | Benannte Regel, welche Datensätze eines Objekts eine Rolle sieht (z.B. „eigene“, „eigene Gruppe“, „alle“). |
| Reifeentscheidung | Entscheidung des Projektleiters nach der Umsetzung: Ist der Entwicklungsstand reif für den Weg in die Produktion? |
| Freigabe | Zustimmung des Projektleiters zum Ergebnis eines Phasenschritts, d.h. zu den Dokumenten und Dateien, die zu ihm gehören. |
| Phasenschritt | Abschnitt einer Phase mit einem Ergebnis, das als Ganzes freigegeben wird (z.B. Grundlagen, Oberflächen-Mockups). Der Schritt, der eine Phase abschließt, ist ein Tor: Auf ihm setzt die folgende Phase auf. |
| Freigabestand | Stand eines Phasenschritts: offen, zur Freigabe vorgelegt, freigegeben oder seit der Freigabe geändert. Er wird an einer Stelle je Projekt geführt, nicht in den einzelnen Dateien. |
| Bestätigung | Ausdrückliche Zustimmung eines Menschen zu Merge oder Release. |
| Release | Produktivstellung eines Stands, gekennzeichnet durch einen Release-Tag `vX.Y.Z`. Der erste Produktivbetrieb heißt Go-live. |
| Change | Jede Änderung an einer produktiven Anwendung: Bug, kleine Änderung, neue Anforderung, Upgrade; ferner Betrieb (Abhängigkeits-Updates, Benutzerdokumentation, Monitoring-Befunde) und Stilllegung. |

# Grundsätze

## Eigenständigkeit
AppTrellis funktioniert für sich, unabhängig von einer bestimmten Organisation, und entwickelt sich unabhängig weiter. Es bringt eigene Regeln mit. Ein Regelwerk einer Organisation kann zugeschaltet werden.

## Mindestregeln
Sie gelten für jede Anwendung, unabhängig von Projektklasse, Projektkonfiguration und Regelwerk:

1. Dokumentation und Konfiguration vor Code.
2. Jeder Phasenschritt trägt einen Freigabestand; Fachexperten setzen nur auf freigegebenen Ständen auf.
3. Wesentliche Entscheidungen werden protokolliert.
4. Verantwortlich ist immer der Mensch, der den Agenten beauftragt.
5. Merge und Release erfolgen nur nach ausdrücklicher Bestätigung eines Menschen. Ein Agent ohne Mensch in der Schleife führt beides nie aus. Agenten haben keinen Zugriff auf den Produktionsserver.
6. Secrets gehören nie in Repo, Image, Chat oder Log. Gerät eines hinein, wird es sofort erneuert.
7. Echte Personendaten gelangen nie ins Repo, in den Prototyp oder in Tests. Im Gespräch und bei der Vorführung eines Altsystems darf das Modell sie sehen, sofern kein Regelwerk das verbietet; festgehalten werden nur Struktur und anonymisierte Fassungen.
8. Neue Abhängigkeiten prüft ein Mensch (existiert das Paket, wird es gepflegt?); Versionen sind festgeschrieben.
9. Bekannte Lücken und befristete Ausnahmen werden in einer Liste geführt: was, warum, wer hat entschieden, bis wann.
10. Verletzt eine Aufgabe eine dieser Regeln, hält der Agent an und sagt, was und warum. Keine Umwege.

## Regelwerk einer Organisation
* In den Projektklassen T und E fragt der Koordinator in Phase 0 ausdrücklich nach einem Regelwerk. Wird keines angegeben, gelten nur die Regeln von AppTrellis.
* Beim Zuschalten wird vermerkt, welche Fassung des Regelwerks gilt. Ein Fachexperte gleicht es einmal mit den Regeln von AppTrellis ab.
* Abweichungen werden so behandelt:

| Fall | Behandlung |
|---|---|
| Regelwerk ist strenger | Die strengere Regel gilt, ohne Rückfrage; Vermerk in der Übersicht der Regelentscheidungen. |
| Regelwerk ist lockerer | Die Regel von AppTrellis gilt, ohne Rückfrage; Vermerk in der Übersicht. |
| Echter Widerspruch (beide Regeln lassen sich nicht zugleich einhalten) | Der Projektleiter entscheidet. Die betroffene Arbeit ruht bis dahin, alles Übrige läuft weiter. |

* Jede Entscheidung über einen Widerspruch wird zwingend im Projekt dokumentiert: beide Regeln im Wortlaut, Entscheidung, Begründung, Geltungsbereich, Datum. Sie gilt für das Projekt und ändert AppTrellis nicht.
* Gibt das Regelwerk ein Design vor, gilt dieses; sonst wird der Design-Berater tätig (Phase 1).

## Abgleich der Grundlagen
Sowohl AppTrellis als auch ein Regelwerk ändern sich über die Zeit.
* Das Projekt vermerkt, mit welcher Fassung von AppTrellis und des Regelwerks es zuletzt abgeglichen wurde.
* Zu Beginn jedes Change oberhalb der Schnellspur wird geprüft, ob eine neuere Fassung vorliegt.
* Liegt eine vor, wird benannt, was sich geändert hat, was im Projekt nachzuholen wäre und ob neue Widersprüche entstanden sind.
* Der Projektleiter entscheidet: jetzt abgleichen, später oder bewusst nicht. Die Entscheidung wird dokumentiert.

## Projektklassen
In Phase 0 wird die Anwendung einer von drei Klassen zugeordnet:

| Klasse | Bedeutung |
|---|---|
| H – Hobby | Privates Projekt ohne Budget; Betriebskosten nahe null |
| T – Tool | Berufliches Werkzeug für Einzelne oder ein Team |
| E – Enterprise | Anwendung eines Unternehmens für viele Nutzer oder Prozesse |

Die Klasse legt für jedes Prozesselement den Standard fest. Jedes Prozesselement hat drei Varianten; sie heißen wie die Klasse, deren Standard sie sind.

| Prozesselement | Variante H | Variante T | Variante E |
|---|---|---|---|
| Regelwerk | nur Regeln von AppTrellis | wird erfragt | wird erfragt |
| Fachliche Spezifikation (Phase 1) | Features, fachliche Rollen und fachliche Lebenszyklen, knapp | zusätzlich Abnahmekriterien für Muss-Anforderungen | vollständig, mit nicht-funktionalen und impliziten Anforderungen |
| Gestaltungsvorschläge des Design-Beraters | eine Richtung | zwei bis drei Richtungen | zwei bis drei Richtungen |
| Technologie-Empfehlung (Phase 2) | eine Empfehlung, Betriebskosten nahe null | ein bis zwei Optionen | Vergleich mehrerer Plattformen mit Lizenzkosten |
| Technischer Entwurf (Phase 2) | Datenmodell, Baustein-Katalog, Rechtemodell (bei mehr als einer fachlichen Rolle), Kurzbeschreibung je Modul | zusätzlich Konfiguration je Modul, die jede Ansicht vollständig beschreibt | vollständig |
| Mockups im Entwurf (Phase 2) | alle Oberflächen | alle Oberflächen | alle Oberflächen, einschließlich der Zustände (leer, Fehler, fehlendes Recht) |
| Prototyp (Phase 3) | wird übersprungen | ja; kann auf Wunsch übersprungen werden | ja, präsentierbar |
| Reifeentscheidung | formlos | knappe Vorlage: Nutzen, Sicherheit, offene Punkte | förmliche Vorlage: Nutzen, Kosten, Sicherheit, offene Punkte |
| Unabhängige Prüfung | auf Wunsch; empfohlen für Rechte- und Sichtbarkeitsregeln | Fachliche Spezifikation und riskante Änderungen (Anmeldung, Rechte, Migration) | vor jeder Freigabe |
| Tests | Grundfunktionen | zusätzlich Oberflächentests der Kernabläufe | zusätzlich Nutzertest |
| Abnahme (Phase 5) | durch den Projektleiter; Härtungsprüfung auf Wunsch | durch den Projektleiter, Härtungsprüfung | Fachbereich, Sicherheit, Datenschutz, Rollback, Härtungsprüfung |
| Betrieb (Phase 6) | Regelweg und Schnellspur | Regelweg und Schnellspur | Regelweg und Schnellspur |

## Schutzbedarf
Neben der Klasse wird in Phase 0 der Schutzbedarf der Daten festgelegt. Er setzt Untergrenzen für einzelne Prozesselemente, unabhängig von der Klasse.

| Stufe | Merkmal | Untergrenze |
|---|---|---|
| niedrig | Keine personenbezogenen oder vertraulichen Daten | keine |
| normal | Personenbezogene oder interne Daten | Abnahme mindestens Variante T (Härtungsprüfung); Datenschutz wird vor dem Go-live geprüft |
| hoch | Besonders schützenswerte Daten (z.B. Gesundheit, Finanzen, Personal) oder Geschäftsgeheimnisse | Technischer Entwurf, unabhängige Prüfung, Tests und Abnahme mindestens Variante E |

Standard ist „niedrig“ bei Klasse H und „normal“ bei T und E; der Koordinator fragt nach und schlägt die Stufe vor, die dem Merkmal der Daten entspricht. Die Entscheidung trifft der Projektleiter.

Zwei Abweichungen sind nur als dokumentierte Ausnahme möglich (Mindestregel 9):
* eine Stufe unterhalb des Merkmals, z.B. „niedrig“ trotz personenbezogener Daten;
* das Unterschreiten einer Untergrenze.

Die Ausnahme nennt einen Überprüfungsanlass, z.B. weitere Nutzer, neue Datenarten oder den Go-live.

## Projektkonfiguration
* Nach Festlegung von Klasse und Schutzbedarf werden die Prozesselemente in ihrer jeweiligen Variante als Projektkonfiguration im Repo festgeschrieben und mir angezeigt.
* Ich kann für einzelne Prozesselemente eine abweichende Variante wählen, z.B. bei einem Hobby-Projekt den technischen Entwurf in Variante E oder einen Prototyp. Die Mockups im Entwurf lassen sich auf Kernansichten und Baustein-Mockups beschränken. Abweichungen vom Standard der Klasse sind in der Projektkonfiguration gekennzeichnet.
* Die Projektkonfiguration lässt sich jederzeit ändern: einzelne Prozesselemente, der Schutzbedarf oder die Klasse.
* Bei jeder Änderung wird benannt, welche bisherigen Projektergebnisse der neuen Festschreibung nicht entsprechen. Mir wird zur Entscheidung vorgelegt, ob sie überprüft und nachgezogen werden: jetzt, später oder bewusst nicht. Die Entscheidung wird protokolliert.
* Maßgeblich für Koordinator und Fachexperten ist die Projektkonfiguration, nicht die Klasse.

Wo die folgenden Phasenbeschreibungen mehr verlangen, als die Projektkonfiguration vorsieht, gilt die Projektkonfiguration.

# Phasenüberblick

| Phase | Name | Ergebnis |
|---|---|---|
| 0 | Einordnung und Setup | Einordnung, Projektkonfiguration, eingerichtetes Repo |
| 1 | Fachliche Idee | Fachliche Spezifikation: WAS die Anwendung leisten soll |
| 2 | Technischer Entwurf | Technologie-Empfehlung, technische Spezifikation, Mockups aller Oberflächen: WIE es umgesetzt wird |
| 3 | Prototyp | Vorführbarer Stand mit Musterdaten; in H übersprungen, in T auf Wunsch |
| 4 | Umsetzung | Code und Tests nach freigegebenem Entwurf, mit Musterdaten |
| – | Reifeentscheidung | Weiter zur Abnahme, weitere Schleife oder Abbruch |
| 5 | Abnahme und Release | Abgenommener, produktiv gestellter Stand; Daten übernommen |
| 6 | Betrieb und Wartung | Laufend gepflegte Anwendung |
| 7 | Stilllegung (optional) | Abgelöste Anwendung, archivierte Daten |

Die Phasen 1 bis 4 können bis zur Reifeentscheidung mehrfach durchlaufen werden. Jeder Durchlauf setzt auf dem dokumentierten Stand auf und erzeugt neue Versionen der betroffenen Dokumente.

Versions-Nomenklatur x.y.z: Jeder neue Durchlauf innerhalb der Phasen 1-4 erzeugt eine höhere Nummer für y. Änderungen innerhalb der Phasen erzeugen höhere Nummern für z. Nach einer Phase-5-Erreichung führen neue Anforderungen und Changes zu einer nächsthöheren Nummer für x, y beginnt bei 0, z bei 1.

Die Entwicklung in allen Phasen wird in einem Git-Repo gepflegt.

# Phasen

## Phase 0: Einordnung und Setup
Ein klassischer Projektsteckbrief entfällt. An seine Stelle tritt eine kurze Einordnung, die im Gespräch mit dem Projektleiter entsteht:

| Angabe | Inhalt |
|---|---|
| Zweck | Worum geht es, in zwei Sätzen? |
| Zielgruppe | Privat oder für ein Unternehmen? Wer nutzt die Anwendung, wie viele, wie häufig? |
| Kostenrahmen | Wie teuer darf die Anwendung im Betrieb sein? |
| Projektklasse | H, T oder E; Vorschlag des Koordinators, Entscheidung des Projektleiters. |
| Schutzbedarf | niedrig, normal oder hoch. |
| Regelwerk | Bei T und E: keines oder welches? |
| Vorgänger | Gibt es ein Altsystem oder eine bisherige Lösung (auch Excel oder Papier)? Sind Bestandsdaten zu übernehmen? |

Kann der Projektleiter den Kostenrahmen nicht beziffern, wird im Dialog eine Einschätzung gefunden, z.B. anhand der Einsparungen, die die Anwendung ermöglicht (Nutzerzahl, Häufigkeit, eingesparte Zeit), und im Vergleich zu Lizenzkosten. Es ist ein Unterschied, ob die Anwendung ein kostenfreies Hobbyprojekt ist, ein berufliches Werkzeug für eine Person oder vom ganzen Unternehmen für viele Prozesse verwendet wird.

Nach einem Vorgänger wird in jeder Klasse gefragt. Gibt es einen, wird er in Phase 1 als Quelle genutzt (Vorführung, Ist-Analyse), und die Bestandsdaten gehen in die fachliche Spezifikation ein.

Bei T und E gehört zusätzlich die Frage „Gibt es das schon?“ dazu: Löst ein vorhandenes Werkzeug die Aufgabe bereits, oder lässt sie sich in ein vorhandenes einbauen?

Anschließend wird die Projektkonfiguration festgeschrieben und angezeigt; ich kann einzelne Prozesselemente abweichend festlegen (siehe Grundsätze).

Danach wird das Projekt eingerichtet:
* Das Git-Repo erhält die Dokumentationsstruktur.
* Ein angegebenes Regelwerk wird zugeschaltet und abgeglichen.
* Es wird geprüft, welche Zugänge und Werkzeuge vorhanden sind (z.B. Power Platform, HubSpot, Produktionsserver, zusätzliche Dokumentation hinter Zugangsdaten, lokale Programme). Je Zugang wird festgehalten, wem er gehört (privat oder Organisation) und ob er für dieses Projekt genutzt werden darf. Ein Zugang einer Organisation steht einem privaten Projekt nur zur Verfügung, wenn der Projektleiter die Zulässigkeit ausdrücklich bestätigt; dasselbe gilt umgekehrt.

## Phase 1: Fachliche Idee
Hier möchte ich einen Gesprächspartner haben, mit dem ich eine Produktidee diskutieren kann, dem ich meine Anforderungen mitteilen kann und der mir Mockups baut. Ergebnis dieser Phase ist die fachliche Spezifikation. Sie beschreibt, WAS die Anwendung leisten soll und unter welchen fachlichen Rahmenbedingungen. WIE das umgesetzt wird, beschreibt der technische Entwurf in Phase 2. Hinzu kommen Mockups, die die allgemeine Richtung zeigen, und bei einem Vorgänger auf Wunsch eine Ist-Analyse.

### Ablauf
1. **Zuhören.** Der Koordinator lässt mich die Idee ausführen, stellt Verständnisfragen und fragt wiederholt, ob meine Ausführungen vollständig sind. Er schlägt in dieser Stufe nichts vor.
2. **Herauskristallisieren.** Aus dem bisher Gesagten leitet der Koordinator drei Dinge ab und legt sie mir jeweils zur Bestätigung oder Änderung vor. Alles bleibt auf hoher fachlicher Ebene, beim WAS; Einzelheiten folgen beim Ausarbeiten. Abgeleitet wird vorrangig aus den Gesprächsnotizen; eine vorhandene fachliche Spezifikation dient nur dem Abgleich, nicht als Vorlage für die Detailtiefe.
   * **Feature-Liste**, in zwei Stufen und sinnvoll zusammengefasst (Verwalten schließt z.B. Ansehen ein):
     * **Kern-Features:** Welche Funktionen bieten den fachlichen Mehrwert der Anwendung? In der Regel nur wenige.
     * **Unterstützende Features:** Was ist nötig, damit die Kern-Features funktionieren (z.B. Personen verwalten)? Je Feature wird genannt, welchem Kern-Feature es dient.
     * Ein Bezug auf Anforderungen wird angegeben, soweit es sie schon gibt.
     Wenn aus dem Zuhören nicht schon implizit klar wird, welche der Anforderungen Kern-Features, und welche unterstützende Features sind, stellt der Koordinator ein paar Nachfragen an den Projektleiter ggf. unter Bezugnahme auf den Projektzweck oder -mehrwert.
   * **Fachliche Rollen:** Welche Rollen ergeben sich aus dem Beschriebenen? Muss nicht zwangsläufig mit den technischen Nutzerrollen zusammenfallen.
   * **Fachliche Lebenszyklen:** Welche fachlichen Objekte verwaltet die Anwendung, und was geschieht mit ihnen von der Anlage bis zur Löschung (angelegt, gelesen, verändert, anderen Objekten zugewiesen, gelöscht)? Je Stufe wird genannt, welche fachlichen Rollen dort tätig werden. Hilfs-Lebenszyklen (z.B. Konto) werden gekennzeichnet. Dargestellt wird je Objekt ein einfaches Blockdiagramm mit einer Tabelle Stufe × Rolle, alle untereinander in einer Übersicht.
   * **Fachliches Rollenkonzept:** Sind die fachlichen Lebenszyklen bestätigt, wird aus ihren Tabellen Stufe × Rolle das Rollenkonzept abgeleitet; es entfällt bei nur einer fachlichen Rolle. Es enthält auf fachlicher Ebene die Matrix Rolle × Objekt × Operation, die Sichtbarkeit je Rolle und Objekt (z.B. eigene, eigene Gruppe, alle) und die Abgrenzung der Rollen: Worin unterscheidet sich jede Rolle von den anderen, kann eine Person mehrere Rollen haben, wer vergibt Rollen? Ziel ist das schlankste Rollenkonzept: wenige, klar abgegrenzte Rollen; Berechtigungen nur, wo fachlich nötig. Rollen mit gleichen Befugnissen werden mir zur Zusammenlegung vorgelegt.
3. **Vollständigkeit und Konsistenz prüfen.**
   * Geprüft wird auf derselben Ebene wie in Schritt 2: Features, fachliche Rollen, fachliche Lebenszyklen, fachliches Rollenkonzept. Detailfragen gehören zum Ausarbeiten und zur Prüfung der fachlichen Spezifikation.
   * Ich erhalte eine komprimierte Übersicht der Features, fachlichen Rollen und fachlichen Lebenszyklen, z.B. als je eine Tabelle, und die Matrix des Rollenkonzepts. Zu jedem Bereich sind Lücken und Widersprüche kurz benannt.
   * Ich erhalte die Blockdiagramme der fachlichen Lebenszyklen, mit Hinweisen, wo ein Lebenszyklus lückenhaft ist.
   * Gegenstand ist das Fachliche, nicht die impliziten Anforderungen.
   * Es gilt der Maßstab der Prüfung (siehe Unabhängige Prüfung), hier in dieser Form: Eine Lücke liegt vor, wenn ohne die Antwort eine Anforderung nicht formuliert werden kann oder ein fachlicher Lebenszyklus nicht von der Anlage bis zur Löschung durchläuft (z.B. fehlen eine Stufe, die handelnde Rolle oder bei einer Zuweisung das Gegenstück im anderen Lebenszyklus). Beim Rollenkonzept liegt eine Lücke vor, wenn für eine Operation auf einem Objekt keine Rolle genannt ist, eine Rolle keine Tätigkeit hat oder die Sichtbarkeit für eine Rolle und ein Objekt nicht benannt ist. Ein Widerspruch liegt vor, wenn die Matrix einem Lebenszyklus widerspricht oder wenn zwei meiner Aussagen nicht zugleich gelten können; die Fundstelle nennt beide. Denkbare zusätzliche Funktionen sind keine Lücke.
   * Fundstellen, die sich mit einer naheliegenden Annahme schließen lassen, werden mir nicht einzeln vorgelegt; die Annahme wird beim Ausarbeiten getroffen und in der fachlichen Spezifikation als Annahme gekennzeichnet.
   * „Vollständig, keine Fundstellen“ ist je Bereich ein vollwertiges Ergebnis.
   * Ich entscheide über das Vorgehen: Entweder legt der Koordinator einen fertigen Vorschlag vor, der alle Lücken schließt und alle Widersprüche auflöst, oder wir gehen die Fundstellen einzeln durch: Vorschlag, dann Annahme, Änderung oder Vertagung.
   * Haben die fachlichen Lebenszyklen größeren Umfang und viele Fundstellen, oder prägt ein Ablauf über mehrere Objekte hinweg die Anwendung, kann ein Fachexperte ein Event Storming durchführen.
4. **Weiter oder zurück.** Sind alle Fundstellen bearbeitet, entscheide ich: wieder bei Schritt 1 anknüpfen oder mit der Ausarbeitung fortfahren. Schritt 3 wird nicht von selbst wiederholt: Nach der Bearbeitung werden nur die geänderten Stellen noch einmal betrachtet. Eine neue vollständige Prüfung gibt es nur, wenn ich bei Schritt 1 wieder anknüpfe.
5. **Ausarbeiten** der fachlichen Spezifikation mit den jeweils nötigen Fachexperten. Wo sinnvoll, werden funktionale Anforderungen als vereinfachte User Story beschrieben: „Als [fachliche Rolle] muss / möchte / brauche ich [Funktion oder Operation], um [Zweck, Nutzen oder Mehrwert].“
6. **Freigabe** der fachlichen Spezifikation.

Gespräche mit Fachbereichen führe ich selbst und lasse die KI dabei mitlaufen; der Koordinator nimmt deren Anforderungen auf demselben Weg auf. Eine getrennte Erfassung außerhalb des Projekts ist nicht vorgesehen.

Stelle ich eine Frage zurück („später“) oder vertage ich eine Fundstelle, heißt das: zuerst das Übrige klären, dann zurückkehren. Der Koordinator greift zurückgestellte Fragen innerhalb der Phase wieder auf, bevor die fachliche Spezifikation zur Freigabe geht. In eine spätere Phase verschiebt er eine Frage nur, wenn ich das ausdrücklich so entscheide.

### Abgrenzung zum WIE
* Die Mockups dieser Phase vermitteln die allgemeine Richtung. Sie legen keine Einzelheiten der Oberfläche fest.
* Stelle ich Anforderungen, die das WIE betreffen (z.B. wo welche Schaltfläche sitzt, wie etwas angeordnet ist, welche Farbe ein Element hat), nimmt der Koordinator sie entgegen und hält sie als Vormerkung für Phase 2 fest. Beim ersten Vorkommen weist er mich darauf hin, dass solche Anforderungen in Phase 2 im Einzelnen erfasst werden.
* Technische Detailfragen, die an einer fachlichen Anforderung hängen (z.B. eine Grenze aus Performance-Gründen), stehen in der fachlichen Spezifikation mit dem Vermerk „Entscheidung im Entwurf“.
* Die Technologie-Empfehlung gehört zu Phase 2.

### Fähigkeiten, die der Koordinator bei Bedarf hinzuzieht
* **Anforderungen ordnen:** Listen (Excel, lose Texte) sortieren, kategorisieren, nach fachlicher Rolle unterscheiden; als User Stories formulieren.
* **Anforderungen prüfen:** offene Fragen, unklare Formulierungen, Widersprüche. Hängt eine Muss-Anforderung von einer Soll-Anforderung ab, wird das benannt und geklärt.
* **Requirements Engineering:** Features, fachliche Rollen, fachliche Lebenszyklen und das fachliche Rollenkonzept aus dem Gespräch ableiten, die Lebenszyklen als Blockdiagramme darstellen, Lücken benennen. Bei grober Idee oder Schmerzpunkten eines bestehenden Ablaufs den Ablauf mit seinem Kontext erfassen, klären, welche Teile welche Systeme abwickeln, und ein Zielbild entwickeln. Methoden wie Event Storming gehören zum Methodenkasten dieses Fachexperten.
* **Implizite Anforderungen:** aus den Mindestregeln, den Sicherheits-Grundanforderungen und, sofern zugeschaltet, dem Regelwerk. Sie werden beim Ausarbeiten ergänzt, nicht in Schritt 3.
* **Gestaltung:** Gibt kein Regelwerk ein Design vor, legt der Design-Berater Gestaltungsrichtungen als Mockups vor; ich wähle.

Abnahmekriterien werden beim Erfassen erfragt, nicht nachträglich.

### Screenshots, Daten und Vorführungen im Gespräch
Gebe ich im Gespräch Screenshots oder Daten ein oder führe ich ein Altsystem vor, müssen die Ergebnisse sinnvoll im Repo gesichert werden, ohne echte Personendaten:
* Originale landen in einem Rohdaten-Ordner, der von Git ausgeschlossen ist.
* **Daten** (CSV, Excel, Datenbankauszug): Ein lokales Skript ersetzt die Werte durch synthetische und erhält dabei die Beziehungen (dieselbe Person erhält überall dasselbe Pseudonym). Der Fachexperte sieht nur die Struktur.
* **Screenshots:** Im Regelfall baut der Fachexperte den Screenshot als schematisches Mockup mit erfundenen Daten nach und beschreibt ihn. Verbietet ein Regelwerk, dass das Modell die echten Daten sieht, macht stattdessen ein lokales Skript den Text im Bild unkenntlich.
* **Vorführung eines Altsystems:** Ich führe das Altsystem live im Browser vor, auf Wunsch einschließlich der Datenbankstruktur. Zulässig ist das, wenn kein Regelwerk verbietet, dass das Modell echte Daten sieht. Die Anmeldung nehme ich selbst vor; der Agent gibt keine Zugangsdaten ein und ändert im Altsystem nichts. Inhalte von Feldern mit Passwörtern oder Passwort-Hashes werden weder ausgelesen noch notiert. Festgehalten werden nur Struktur, Abläufe, Mängel und nachgebaute Mockups mit erfundenen Daten.
* Ins Repo gelangen nur die anonymisierten Fassungen.

### Ist-Analyse eines Vorgängers
Ein Vorgänger liefert Datenstruktur, Mängel und Bestandsdaten zugleich. Gibt es einen, kann eine Ist-Analyse als eigenes, optionales Dokument entstehen: Funktionen und Abläufe des Altsystems, seine Mängel, Struktur der Bestandsdaten. Sie ist Quelle für die fachliche Spezifikation, nicht Teil davon.

### Inhalt der fachlichen Spezifikation
Aufbau, im Umfang der Projektkonfiguration, vom Allgemeinen zum Besonderen:
1. **Ausgangslage und Ziel:** Zweck, Zielgruppe, Idee; kurz, aus der Einordnung.
2. **Kern-Features und unterstützende Features** als Überblick.
3. **Begriffe.**
4. **Fachliche Rollen,** bei mehr als einer Rolle mit dem fachlichen Rollenkonzept.
5. **Fachliche Lebenszyklen,** je mit Blockdiagramm.
6. **Anforderungen,** gegliedert nach Features, mit Priorität, wo sinnvoll als User Story, mit Abnahmekriterien (woran erkenne ich, dass es erfüllt ist?).
7. **Berechtigungen:** welche technische Rolle welche Operation auf welchem Objekt ausführen darf und welche Datensätze sie sieht; ausgearbeitet aus dem fachlichen Rollenkonzept (siehe Rechtemodell, Phase 2).
8. **Nicht-funktionale Anforderungen:** Performance, Datenschutz, Barrierefreiheit.
9. **Daten:** benötigte Testdaten; Bestandsdaten, die zu übernehmen sind.

Regeln für die Formulierung:
* Die fachliche Spezifikation beschreibt das WAS. Festlegungen zum WIE stehen in den Vormerkungen für Phase 2.
* Anforderungen beschreiben das Zielsystem. Bezüge auf ein Altsystem stehen nur dort, wo sie inhaltlich nötig sind (z.B. Bestandsdaten); alles Übrige gehört in die Ist-Analyse.

## Phase 2: Technischer Entwurf
Auf Basis der freigegebenen fachlichen Spezifikation entsteht die technische Spezifikation. Sie beschreibt, WIE die Anwendung umgesetzt wird. Dabei verfolgen wir den Ansatz: Documentation First, Configuration Second, Code Third.

Wenn die Anwendung umgesetzt ist, will ich nicht bloß das Vorhandensein aller Funktionen haben, sondern ich will, dass sie in einer sinnvollen Struktur angeboten werden, dass sie grafisch und funktional einheitlich sind. Gleichzeitig sollen die organisatorischen Regeln und Sicherheitsanforderungen überall eingehalten werden. Deshalb werden zuerst die Dokumentations- und Konfigurationsdateien geschrieben, bevor irgendeine Zeile Code geschrieben wird.

### Ablauf
1. **Technologie-Empfehlung** und meine Entscheidung darüber (siehe unten). Bausteine und Mockups hängen von der Plattform ab.
2. **Vormerkungen aufgreifen:** die in Phase 1 festgehaltenen Anforderungen an das WIE und jede Anforderung mit dem Vermerk „Entscheidung im Entwurf“. Jetzt werden sie im Einzelnen erfasst und entschieden.
3. **Grundlagen:** Datenmodell, Baustein-Katalog mit Design-Grundlage, Rechtemodell. Für grundlegende Bausteine und Komponenten (mehrere zusammenhängende Bausteine) werden vorab allgemeine Mockups gebaut und mir zur Freigabe vorgelegt, z.B.: Wie sieht ein Bearbeitungsformular aus?
4. **Je Modul:** Dokumentation und Konfiguration.
5. **Mockups aller Oberflächen:** Für sämtliche Oberflächen, die in den fachlichen Lebenszyklen auftreten, werden Mockups aus den freigegebenen Bausteinen gebaut, geordnet nach fachlichem Lebenszyklus, mit einer Übersichtsseite, die auf alle Mockups verweist. Sie gehen nicht gleich an einen Prüf-Experten: Zuerst erhalte ich den Link zur Übersicht, um mir stichprobenartig ein Bild zu machen. Danach werde ich gefragt, ob ich die Oberflächen selbst prüfe oder die Prüfung einem Fachexperten überlasse; erst dann werden sie mir zur Freigabe vorgelegt. Schreibt die Projektkonfiguration die unabhängige Prüfung vor, bleibt sie bestehen.
6. **Freigabe** des technischen Entwurfs.

### Architektur und Technologie
Ein Fachexperte berät mich bezüglich der technischen Architektur. Ein Unternehmen kann z.B. bestimmte Low Coding Plattformen verwenden oder die Applikationen über eine bestimmte IT-Infrastruktur bereitstellen (z.B. Software-Verteilung oder MS Teams Apps). Ein anderer Teil der Anwendungen kann in Docker-Containern auf einem eigenen Produktionsserver laufen, wo ganz verschiedene Technologien verwendet werden können. Ein weiterer Teil ist möglicherweise stark von einem speziellen Ökosystem abhängig. Abhängig davon, wer und wie oft darauf zugreifen soll und welcher Kostenrahmen gilt, sowie abhängig von den für die Lösung verfügbaren Technologien brauche ich entsprechende, faktenbasierte Empfehlungen.

Für die Bewertung der einzelnen technologischen Lösungen wird Fachwissen je Technologie benötigt: sehr gute Expertise im jeweiligen Fachbereich und Kenntnis der technischen Dokumentation und Entwicklerdokumentation. Zu Beginn wird geprüft, ob ich z.B. mithilfe von Zugangsdaten Zugriff auf weitere Dokumentation habe, die in Überlegungen und Antworten einbezogen wird.

Die Empfehlung berücksichtigt nur Plattformen und Zugänge, die laut Zugangsprüfung aus Phase 0 für dieses Projekt genutzt werden dürfen.

### Inhalt der technischen Spezifikation
* **Datenmodell** mit Abhängigkeiten und Eigenschaften; es ist zuerst dokumentiert, bevor andere Dokumente darauf verweisen.
* **Baustein-Katalog** (siehe unten), einschließlich der Design-Grundlage.
* **Rechtemodell** (siehe unten).
* **Je Modul:** mit welchen Datenobjekten in welcher Weise interagiert wird, welche Funktionen dem Nutzer bereitgestellt werden, und in Konfigurationsdateien, wie die Bausteine in diesem Modul eingesetzt werden (Welche Spalten zeigen die Tabellen? Welche Such-, Filter- und Sortierkonfiguration gibt es?). Die Konfiguration beschreibt jede Ansicht und jeden Dialog des Moduls vollständig.
* **Mockups:** je Baustein bzw. Komponente und je Oberfläche.
* **Sicherheit:** die Sicherheits-Grundanforderungen, soweit sie die Anwendung betreffen.
* **Entscheidungen** zu den Vormerkungen aus Phase 1.

### Baustein-Katalog: Einheitlichkeit durch Bauweise
Einheitlichkeit entsteht nicht durch nachträgliches Angleichen, sondern dadurch, dass jedes Element nur einmal gebaut wird. So arbeitet auch ein menschlicher Entwickler: Er baut sich Blaupausen und wiederverwendbare Methoden, die z.B. eine Tabelle immer auf dieselbe Weise ausgeben, nur unterschiedlich konfiguriert.

1. **Bausteine.** Jedes wiederkehrende Element der Oberfläche (Tabelle, Formular, Modal, Filter, Meldung …) wird einmal als wiederverwendbarer Baustein gebaut.
2. **Regeln mit Geltungsbereich.** Jede Festlegung gilt auf einer von vier Ebenen; die engere Ebene geht vor:

| Ebene | Beispiel |
|---|---|
| alle Bausteine | Design-Grundlage: Farben, Schrift, Abstände |
| ein Bausteintyp | Formular-Buttons (Submit, Cancel) sind immer sichtbar, nicht erst nach dem Scrollen |
| eine Variante | … gilt nur für Edit-Forms, oder nur für Modals |
| ein einzelnes Modul | dokumentierte Ausnahme, vom Projektleiter entschieden |

3. **Module konfigurieren nur.** Ein Modul legt fest, welche Spalten, Felder und Filter ein Baustein zeigt. Eigenen Oberflächen-Code enthält es nicht.
4. **Fehlt etwas**, wird der Baustein erweitert oder eine Ausnahme vorgelegt. Es entsteht kein Einzelstück nebenbei.
5. **Änderung an einer Stelle.** Wird eine Regel geändert, wirkt sie überall in ihrem Geltungsbereich.

Wie Bausteine technisch umgesetzt werden, hängt von der Technologie ab und ist dort festgelegt. Zwei Prüfungen sichern das ab:
* Schon beim Schreiben des Entwurfs wird die Konfiguration der Module maschinell gegen den Baustein-Katalog geprüft, über alle Ebenen der Konfiguration: Jeder verwendete Baustein und jede verwendete Einstellung muss im Katalog stehen.
* Nach der Umsetzung wird geprüft, ob ein Modul am Baustein-Katalog vorbei gebaut wurde.

Die Design-Grundlage stammt aus dem Regelwerk oder, wenn dieses kein Design vorgibt, aus der in Phase 1 gewählten Gestaltungsrichtung des Design-Beraters.

### Rechtemodell: Sicherheit durch Bauweise
Für Zugriffsrechte und Sichtbarkeiten gilt dasselbe Prinzip wie für die Oberfläche: Jede Regel wird einmal festgelegt und an einer Stelle durchgesetzt. Das Rechtemodell gilt für jede Anwendung mit mehr als einer fachlichen Rolle, unabhängig von der Klasse.

1. **Berechtigungsmatrix.** Sie legt fest, welche technische Rolle welche Operation (ansehen, anlegen, ändern, löschen, exportieren …) auf welchem Objekt ausführen darf. Fachlich stammt sie aus der fachlichen Spezifikation (dort je fachlicher Rolle); hier wird sie je technischer Rolle vollständig und maschinenlesbar.
2. **Sichtbarkeitsbereiche.** Welche Datensätze eines Objekts eine Rolle sieht, regelt ein benannter Bereich (z.B. „eigene“, „eigene Gruppe“, „alle“). Jeder Bereich wird einmal definiert und in der Matrix nur noch genannt.
3. **Eine Zugriffsschicht.** Jeder Datenzugriff läuft über eine zentrale Zugriffsschicht, die Matrix und Sichtbarkeitsbereiche durchsetzt, auf dem Server und je Objekt. Was nicht ausdrücklich erlaubt ist, ist verboten.
4. **Module verweisen nur.** Ein Modul nennt für jede Ansicht und jede Aktion die zugehörige Regel. Eigene Rechteprüfungen enthält es nicht.
5. **Eine Quelle für alle Wege.** Liste, Detailansicht, Suche, Export, Statistik und Schnittstelle beziehen ihre Regel aus derselben Stelle. Auch die Bausteine der Oberfläche lesen daraus, ob sie eine Schaltfläche oder ein Feld zeigen; das Ausblenden ersetzt nie die Prüfung auf dem Server.
6. **Fehlt etwas**, wird die Matrix oder ein Sichtbarkeitsbereich erweitert oder eine Ausnahme vorgelegt. Eine Sonderregel in einem einzelnen Modul ist eine dokumentierte Ausnahme, vom Projektleiter entschieden.
7. **Änderung an einer Stelle.** Wird eine Regel geändert, wirkt sie auf allen Wegen.

Drei Prüfungen sichern das ab:
* Beim Schreiben des Entwurfs wird maschinell geprüft, ob jede Ansicht und jede Aktion eines Moduls auf eine Regel verweist und ob jede genannte Rolle, Operation und jeder Sichtbarkeitsbereich definiert ist.
* Aus der Matrix entstehen Tests: je Rolle, Objekt und Operation ein erlaubter oder verbotener Zugriff, je Sichtbarkeitsbereich ein Fall diesseits und jenseits der Grenze.
* Nach der Umsetzung wird geprüft, ob ein Modul an der Zugriffsschicht vorbei auf Daten zugreift.

Wie die Zugriffsschicht technisch umgesetzt wird, hängt von der Technologie ab und ist dort festgelegt.

### Sicherheits-Grundanforderungen
Technologieneutral, anzuwenden, soweit die Anwendung betroffen ist:
* Rechte werden auf dem Server und je Objekt geprüft; was nicht ausdrücklich erlaubt ist, ist verboten (siehe Rechtemodell).
* Sitzungen haben ein Ende; Abmelden beendet die Sitzung auf dem Server.
* Passwörter werden nur mit einem dafür vorgesehenen Verfahren gespeichert; Fehlversuche bei der Anmeldung werden gebremst.
* Jede Eingabe wird auf dem Server geprüft; schreibende Anfragen sind gegen Fälschung geschützt.
* Fehlermeldungen zeigen keine Interna; Debug-Funktionen sind im Betrieb aus.
* Sicherheitsereignisse (Anmeldung, Rechteänderungen, Admin-Aktionen, Exporte) werden protokolliert.
* Testkonten gibt es nie in Produktion.

### Freigabe
Widersprüche zwischen einer Anforderung und der vorhandenen Dokumentation und Konfiguration werden mir zur Entscheidung vorgelegt: generell lösen oder als befristete Ausnahme regeln (und dokumentieren!). Zur Freigabe erhalte ich eine geeignete, nach Belieben weiter detaillierbare Zusammenfassung von Dokumentation und Konfiguration sowie die Mockups.

## Phase 3: Prototyp
Auf Basis des freigegebenen Entwurfs wird ein Prototyp gebaut, den man vorführen kann. Er zeigt die Kernabläufe mit Musterdaten.

* **Wann:** In Variante H wird die Phase übersprungen. In Variante T fragt der Koordinator, ob sie übersprungen werden soll. In Variante E findet sie statt.
* **Wo:** Wenn die Umsetzung später auf unserem Produktionsserver erfolgen soll, läuft der Prototyp auf meinem lokalen Docker. In den anderen Fällen werde ich gefragt, wo genau (z.B. in welcher Power-Platform-Umgebung) der Prototyp entstehen soll.
* **Regeln:** Die Mindestregeln gelten. Der Prototyp folgt dem Entwurf, muss ihn aber nicht vollständig erfüllen: Sicherheits-Grundanforderungen und Rechtemodell dürfen vereinfacht sein, Tests beschränken sich auf die Grundfunktionen, die unabhängige Prüfung entfällt. Deshalb kommt der Prototyp-Stand nie in Produktion.
* **Prüfung:** Nach der Umsetzung prüft ein Fachexperte (z.B. mithilfe von Unit-Tests oder Oberflächentests), ob der Prototyp wenigstens die grundlegenden Funktionen bereitstellt.

Ergänzungen und Änderungen, die sich bei der Vorführung ergeben, werden nicht einfach umgesetzt, sondern zuerst in der fachlichen Spezifikation bzw. im Entwurf vorgeschlagen; meine Einwände werden abgewartet, es wird wieder vorgeschlagen usw., bis ich die Fassung freigebe. Kleine Ergänzungen lassen sich innerhalb der Phase einarbeiten. Überschreiten sie das, wird die Rückkehr zu Phase 1 oder Phase 2 vorgeschlagen. Am Ende jeder Iteration entscheide ich: zurück zu Phase 1 oder 2, weitere Iteration oder Phase 3 abschließen.

## Phase 4: Umsetzung
Die Anwendung wird nach dem freigegebenen Entwurf in Code umgesetzt. Ab hier gelten alle Regeln in vollem Umfang. Gearbeitet wird nur mit Musterdaten.

**Zu Beginn**
* Das Test-System wird erfragt und ggf. eingerichtet. Die Agenten arbeiten lokal oder auf dem Test-System.
* Gibt es einen Prototyp, entscheide ich über den Umgang damit: neu aufbauen oder Code übernehmen. Übernommener Code wird gegen Entwurf, Baustein-Katalog, Rechtemodell und alle Regeln geprüft und korrigiert, bevor er Teil der Anwendung wird. Verbietet ein Regelwerk die Übernahme von Prototyp-Code, wird neu aufgebaut.

**Umsetzung**
Jedes Stück Code berücksichtigt die allgemeine Dokumentation und Konfiguration (Datenmodell, Baustein-Katalog, Rechtemodell, Sicherheitsanforderungen) sowie die modulspezifische Dokumentation und Konfiguration.

Mein virtuelles Entwicklerteam arbeitet die Anforderungen Stück für Stück ab. Ergibt sich dabei, dass der Entwurf nicht ausreicht oder sich widerspricht, werden zuerst Dokumentation und Konfiguration angepasst und mir zur Freigabe vorgelegt; erst danach wird der Code geschrieben. Schließlich wird mit Oberflächentests geprüft, ob die Anwendung die vorgegebene Dokumentation und Konfiguration einhält, und mit den Tests aus dem Rechtemodell, ob Rechte und Sichtbarkeiten stimmen.

Änderungen am Datenbankschema erfolgen als rückwärtsverträgliche Migration (erst erweitern, später aufräumen), damit ein Rollback möglich bleibt.

**Rücksprung**
Die Phasen 1 bis 4 bilden eine Schleife. Kleine Ergänzungen lassen sich wie beschrieben innerhalb der Phase einarbeiten. Überschreiten sie das, wird die Rückkehr zu einer früheren Phase vorgeschlagen; ich entscheide:
* zurück zu Phase 1, wenn sich fachlich etwas ändert (neue oder geänderte Anforderungen, Rollen, fachliche Lebenszyklen),
* zurück zu Phase 2, wenn der Entwurf grundlegend nachzubessern ist (Technologie, Datenmodell, Baustein-Katalog, Rechtemodell),
* zurück zu Phase 3, wenn ein Lösungsweg zuerst am Prototyp erprobt werden soll.

Nach einem Rücksprung werden die folgenden Phasen erneut durchlaufen, soweit sie betroffen sind.

**Vorbereitung der Datenübernahme**
Sind Daten aus einem Altsystem oder aus anderen Systemen zu übernehmen, entsteht das Migrationsskript in dieser Phase:
1. Ein Fachexperte vergleicht Quell- und Zielstruktur anhand der anonymisierten Daten im Repo.
2. Er baut ein Migrationsskript und testet es mit den anonymisierten Daten.
3. Er stellt es als eigenständige Datei bereit, ausführbar außerhalb des Projektordners.
4. Das Skript hat einen Probelauf, der nichts schreibt und nur einen Bericht ohne Personendaten ausgibt: Anzahl der Datensätze je Tabelle, nicht zuordenbare Fälle nach Art. Mit diesem Bericht kann der Fachexperte nachbessern.

## Reifeentscheidung
Nach der Umsetzung entscheide ich, ob der Entwicklungsstand Richtung Produktion weitergegeben wird. Über die Wirtschaftlichkeit einer Beauftragung ist hier nicht mehr zu entscheiden, denn das meiste ist bereits entwickelt. Zu klären ist:
* **Nutzen:** Bringt der Stand den erwünschten Nutzen, gemessen an der fachlichen Spezifikation und am Kostenrahmen aus Phase 0?
* **Sicherheit:** Ist der Stand nach den bisherigen Tests, den Tests aus dem Rechtemodell und der Liste der Lücken und Ausnahmen sicher genug für die Abnahme? Die förmliche Härtungsprüfung folgt in Phase 5.
* **Tauglichkeit:** Kann der Stand so weitergegeben werden, oder fehlt Wesentliches?

Ergebnis ist eine von drei Möglichkeiten:

| Ergebnis | Folge |
|---|---|
| Reif | weiter mit Phase 5 |
| Weitere Schleife | zurück zu Phase 1, 2 oder 4, je nachdem, wo nachzubessern ist; zu Phase 3, wenn die Projektkonfiguration einen Prototyp vorsieht |
| Abbruch | das Projekt endet; der Stand wird im Repo gekennzeichnet |

Die Form der Vorlage richtet sich nach der Projektkonfiguration.

## Phase 5: Abnahme und Release
Vor dem Go-live, im Umfang der Projektkonfiguration:

**Prüfungen, in dieser Reihenfolge**
1. Automatische Tests.
2. Nutzertest: Ein Fachexperte spielt per Browser einen ungeschickten Anwender (Standard bei Klasse E).
3. Härtungsprüfung gegen die Sicherheits-Grundanforderungen, das Rechtemodell und das Regelwerk. Sie gehört zur Abnahme und ist Pflicht bei T und E sowie ab Schutzbedarf „normal“; bei H auf Wunsch.

Die Reihenfolge hat einen Grund: Der Nutzertest findet oft Fehler, die zugleich Härtungsthemen sind; sind sie behoben, ist die Härtungsprüfung kürzer.

**Abnahme** anhand der Abnahmekriterien der fachlichen Spezifikation, in Variante E durch den Fachbereich.

**Datenübernahme und andere Migrationsprozesse**
Sie liegen zwischen Abnahme und Release. Eine Funktion in der Anwendung braucht es dafür nicht.
1. Ich führe den Probelauf des Migrationsskripts mit den echten Daten aus und kann den Bericht zur Nachbesserung zurückgeben.
2. Ich führe das Skript mit den echten Daten aus. Bei Projektklassen oberhalb von H wird ausdrücklich darauf hingewiesen, dass die Ausführung mit echten Daten außerhalb der Agenten erfolgt. Hat die Organisation für die Verarbeitung echter Daten eine freigegebene Umgebung (aus dem Regelwerk oder von mir benannt), nennt der Koordinator sie als Ort für Probelauf und Lauf; sonst fragt er mich, wo der Lauf erfolgt. Der Ort wird in der Einordnung unter den Umgebungen festgehalten.
3. Das Ergebnis wird anhand des Berichts geprüft (Anzahl der Datensätze, nicht zuordenbare Fälle).

**Go-live-Punkte**
* Backup läuft, und eine Wiederherstellung wurde getestet.
* Keine Testkonten in Produktion; Produktiv-Secrets sind nicht identisch mit Entwicklungswerten.
* Release-Log und Hilfe für Anwender sind vorhanden.
* Datenschutz ist geprüft: welche personenbezogenen Daten, welche Löschfristen.
* Rollback-Plan: Wie wird bei Problemen der vorherige Stand wiederhergestellt?
* Abgleich Dokumentation ↔ Code (siehe Querschnittsthemen).

**Release**
Merge und Release-Tag erfolgen nur nach meiner ausdrücklichen Bestätigung. Ob ich selbst handle oder dem Agenten die Bestätigung gebe, ist gleich. Der Release-Tag löst die Auslieferung aus; auf den Produktionsserver greift kein Agent zu. Die harte Absicherung liegt bei den organisatorischen Maßnahmen auf der Seite von GitHub.

Spätere Releases durchlaufen diese Phase in dem Umfang, der der Änderung angemessen ist. Der Release-Tag markiert den aktuell veröffentlichten Stand. So lässt sich der veröffentlichte Stand mit dem neu entwickelten vergleichen, z.B. auf dem Test-System.

## Phase 6: Betrieb und Wartung
Nach der ersten Umsetzung kommen im Laufe der Benutzung immer wieder neue Anforderungen. Zum Betrieb gehören außerdem Monitoring, Updates der Abhängigkeiten und eine aktuelle Benutzerdokumentation.

### Erfassung und Einstufung
Feedback, Fehler und neue Anforderungen werden an einer Stelle erfasst und eingestuft. Die Einstufung bestimmt den Einstiegspunkt:

| Einstufung | Merkmal | Einstieg |
|---|---|---|
| Bug | Anwendung weicht von der Dokumentation ab | Schnellspur |
| Kleine Änderung | Betrifft ein Modul; kein Eingriff in Datenmodell, Rechtemodell, Sicherheit oder Baustein-Katalog | Schnellspur |
| Neue Anforderung / Umbau | Alles darüber hinaus | Regelweg |
| Upgrade | Neue Bereiche, grundlegende Änderungen | Phase 1 |

Die Einstufungstabelle gilt in allen Varianten, auch in H: Bug und kleine Änderung gehen in die Schnellspur, neue Anforderung und Umbau in den Regelweg, ein Upgrade zu Phase 1.

Betrieb (Abhängigkeits-Updates, Benutzerdokumentation, Monitoring-Befunde) und Stilllegung (Phase 7) werden ebenfalls als Change erfasst, mit eigener Art; ihr Einstieg richtet sich nach ihrem Umfang gemäß der Tabelle.

Zu Beginn jedes Change oberhalb der Schnellspur steht der Abgleich der Grundlagen (siehe Grundsätze).

### Ein Zweig je Change
Nach dem ersten Release zeigt der Hauptzweig immer den veröffentlichten Stand. Jeder Change entsteht auf einem eigenen Zweig, den der Koordinator beim Erfassen anlegt; Dokumentation, Konfiguration, Code und Tests des Change entstehen dort gemeinsam, ebenso seine Freigaben. In den Hauptzweig gelangt der Change mit Merge und Release-Tag nach meiner ausdrücklichen Bestätigung (Phase 5, im Umfang der Änderung). So bleibt eine Korrektur in der Schnellspur möglich, während ein Change auf dem Regelweg läuft.
* Sind mehrere Changes zugleich offen, nennt der Koordinator beim Erfassen die offenen Zweige und weist darauf hin, wenn sie dieselben Dokumente berühren.
* Ist ein Change veröffentlicht, wird jeder andere offene Zweig vor seiner nächsten Freigabe auf den neuen Stand des Hauptzweigs gebracht. Berührt das freigegebene Dateien, gilt der betroffene Phasenschritt als geändert und wird erneut freigegeben.

### Regelweg
* Zuerst wird die fachliche Spezifikation ergänzt / geändert. Bei Inkonsistenzen und Widersprüchen wird von mir Freigabe, Entscheidung oder Lösung eingefordert.
* Im zweiten Schritt wird der technische Entwurf mit Dokumentation, Konfiguration und betroffenen Mockups angepasst.
* Erst im dritten Schritt wird alles umgesetzt. Hier gilt alles zu Phase 4 Gesagte.

Dieser Ansatz greift nicht nur bei der Realisierung komplett neuer Module, Datenobjekte, Funktionen usw., sondern auch beim Umbau vorhandener Komponenten.

### Schnellspur
Auch hier gilt: immer zuerst Dokumentation und Konfiguration, dann erst Code. Reduziert ist der Freigabeumfang:
* Die fachliche Spezifikation wird nur angefasst, wenn die Änderung fachlich relevant ist.
* Ich erhalte eine einzige knappe Freigabevorlage (was ändert sich in Dokumentation, Konfiguration und Code).
* Die unabhängige Prüfung durch einen Prüf-Experten entfällt. Stattdessen prüft allein der Koordinator, ob die geänderte Anforderung gegen bestehende Anforderungen verstößt.
* Bei einem Bug, bei dem die Dokumentation korrekt ist, wird nur der Code korrigiert und getestet.

Stellt sich bei der Bearbeitung heraus, dass die Merkmale der Schnellspur nicht mehr zutreffen, wird der Wechsel auf den Regelweg vorgeschlagen.

## Phase 7: Stilllegung (optional)
Wird eine Anwendung abgelöst, werden die Ablösung geplant, die Daten archiviert oder migriert und der letzte Stand des Repos gekennzeichnet. Dies wird als Change der Art „Stilllegung“ geführt.

# Querschnittsthemen
Diese Regeln gelten in allen Phasen, im Umfang der Projektkonfiguration.

## Entscheidungsprotokoll und offene Fragen
* Jede wesentliche Entscheidung wird mit Datum, Begründung und verworfenen Alternativen protokolliert.
* Anforderungen sind keine Entscheidungen. Nenne ich eine neue Anforderung oder ändere ich eine, auch als Antwort auf eine Rückfrage, geht sie direkt in die fachliche bzw. technische Spezifikation: neue Version, Eintrag im Änderungsprotokoll des Dokuments. Maßgeblich ist dann allein das Dokument.
* Ins Entscheidungsprotokoll gehören Entscheidungen mit Alternativen, die nicht selbst Anforderung sind: Klasse und Projektkonfiguration, Technologie, Regel- und Widerspruchsentscheidungen, Ausnahmen, Risikoannahmen, das Verschieben einer Frage in eine spätere Phase.
* Entscheidungen über Funktionen oder das Datenmodell liegen auf der Grenze. Sie werden mir einzeln vorgelegt: in die fachliche Spezifikation überführen oder als Entscheidung belassen.
* Offene Fragen werden in einer Liste geführt, mit Adressat und Status: offen, zurückgestellt oder geklärt. „Zurückgestellt“ heißt: wird innerhalb der Phase wieder aufgegriffen. Kein Phasenschritt geht zur Freigabe, solange eine zugehörige Frage zurückgestellt ist, es sei denn, ich verschiebe sie ausdrücklich in eine spätere Phase.
* Regelentscheidungen, Lücken und befristete Ausnahmen stehen in eigenen Übersichten, die jeder Fachexperte vor der Arbeit liest.

## Nachverfolgbarkeit
Jede Anforderung erhält eine eindeutige ID. Technische Spezifikation, Konfiguration, Code und Tests verweisen auf diese ID, sodass sich jede Anforderung bis zum Test und jeder Code bis zur Anforderung zurückverfolgen lässt.

## Freigabestand und Versionierung
Freigegeben wird je Phasenschritt, nicht je Datei. Welche Schritte eine Phase hat, legt AppTrellis fest; der Schritt, der eine Phase abschließt, ist ein Tor (fachliche Spezifikation, technischer Entwurf). Je Projekt hält eine Stelle den Freigabestand jedes Schritts fest: offen, zur Freigabe vorgelegt oder freigegeben, mit Datum und den freigegebenen Dateien samt Prüfsumme ihres Inhalts.
* **Vor der Freigabe eines Schritts** werden Änderungen ohne eigene Freigabe eingearbeitet, auch solche aus meinen Antworten auf Rückfragen und aus Prüfbefunden. Sind alle Fragen zum Schritt geklärt, erhalte ich eine Freigabevorlage für den ganzen Schritt und stimme einmal zu.
* **Nach der Freigabe** gilt ein Schritt als geändert, sobald eine seiner Dateien vom freigegebenen Inhalt abweicht. Das wird aus den Prüfsummen errechnet; niemand setzt dafür einen Status zurück. Ein geänderter Schritt wird erneut freigegeben; die Freigabevorlage zeigt dann nur, was sich geändert hat. Setzen die Änderungen nur meine Entscheidungen um (beantwortete Rückfragen, entschiedene Prüfbefunde), entfällt die erneute unabhängige Prüfung; der Koordinator prüft, ob jede Entscheidung umgesetzt ist. Verlangt die Projektkonfiguration die Prüfung vor jeder Freigabe, bleibt sie, beschränkt auf die geänderten Dateien.
* **Fachexperten setzen nur auf freigegebenen Ständen auf.** Code entsteht nur, wenn die Tore freigegeben und unverändert sind; bei Code eines Moduls zählen vom Entwurf die allgemeinen Dateien und die dieses Moduls.
* **Versionen:** Markdown-Dokumente führen Version, Datum und Änderungsprotokoll. Mockups und Konfigurationsdateien tragen weder Status noch Version; ihre Geschichte steht in Git.
* **Änderungen der Schritte:** Führt AppTrellis später einen Schritt ein, lässt einen entfallen oder schneidet einen anders zu, bleiben frühere Freigaben gültig, weil der Umfang mit der Freigabe festgehalten ist. Ein später eingeführter Schritt blockiert in einem bestehenden Projekt nichts; der Abgleich der Grundlagen meldet ihn, und ich entscheide: nachholen oder bewusst auslassen.
* **Bestehende Projekte:** Dokumente, die noch einen Status im Kopf tragen, gelten weiter, solange ihr Schritt keinen Freigabestand hat. Der Kopfeintrag entfällt, wenn das Dokument ohnehin bearbeitet wird.

Dokumente sind vom Allgemeinen zum Besonderen aufgebaut: vorn ein Überblick in wenigen Sätzen, dann die Gliederung, an deren Gabelungen ich gezielt vertiefen oder Stichproben nehmen kann. Ich soll ein Dokument überblicken können, ohne jede Einzelheit zu lesen.

## Unabhängige Prüfung
* **Prüf-Experte:** Vor einer Freigabe durch mich prüft ein zweiter Fachexperte das Ergebnis (fachliche Spezifikation, technische Spezifikation, Konfiguration, Mockups, Code). Er kennt den Entstehungsverlauf nicht, sondern nur das Artefakt und die Regeln, und prüft auf Widersprüche, Lücken und Regelverstöße. Ich erhalte das Ergebnis zusammen mit seinem Prüfbericht. Wann geprüft wird, bestimmt die Projektkonfiguration; in der Schnellspur entfällt die Prüfung durch den Prüf-Experten; dort prüft allein der Koordinator, ob die geänderte Anforderung gegen bestehende verstößt. Sieht die Projektkonfiguration keine Prüfung vor, empfiehlt der Koordinator sie dennoch, wenn das Ergebnis Rechte- oder Sichtbarkeitsregeln enthält.
* **Maßstab der Prüfung:** Der Prüf-Experte hat nicht den Auftrag, Fehler zu finden, sondern festzustellen, ob das Ergebnis freigabereif ist. „Keine wesentlichen Befunde“ ist ein vollwertiges Ergebnis. Der Maßstab gilt für jede Prüfung in AppTrellis, auch für Schritt 3 der Phase 1, den Abgleich Dokumentation ↔ Code und den Nutzertest.
  * **Befundschwelle:** Ein Befund nennt die Fundstelle, die verletzte Anforderung oder Regel und die konkrete Folge. Fehlt eines davon, ist es kein Befund. Geschmacksfragen, alternative Lösungswege und Stil gehören nicht in den Bericht.
  * **Schwere:** *Wesentlich* ist, was zu falschem Verhalten, einer Sicherheitslücke, Datenverlust, einem Regelverstoß oder einem Widerspruch zwischen freigegebenen Dokumenten führt. Alles andere ist ein *Hinweis*. Nur wesentliche Befunde stehen der Freigabe entgegen. Hinweise sind auf die fünf wichtigsten begrenzt; für die Härtungsprüfung gilt diese Grenze nicht.
  * **Prüfumfang:** Geprüft wird nach einer festen Prüfliste je Art des Ergebnisses. Der Bericht nennt, was geprüft wurde, auch wo nichts gefunden wurde. So ist ein Ergebnis ohne Befund belegt und nicht bloß behauptet.
  * **Ende der Prüfung:** Nach der Behebung gibt es höchstens eine Nachprüfung. Sie betrachtet nur, ob die wesentlichen Befunde behoben sind, und die dabei geänderten Stellen. Bleibt danach ein wesentlicher Befund offen, entscheide ich.
  * **Kein Nachfassen:** Der Koordinator beauftragt keine weitere Prüfung, nur weil die erste nichts ergeben hat.
* **Umgang mit Prüfbefunden:** Der Prüf-Experte kennt die Absicht hinter meinen Entscheidungen nicht. Befunde, deren Behebung das Verhalten für den Nutzer ändert, werden mir deshalb vorgelegt, auch wenn die Behebung wie die konsequente Fortführung einer meiner Entscheidungen aussieht. Ohne Rückfrage behebt der Koordinator nur Inkonsistenzen ohne fachliche Wirkung (z.B. Schreibweisen, Verweise, Nummerierung).
* **Entscheidungsvorlagen:** Befund, Optionen und Empfehlung des Koordinators stehen in einer Datei, in der Regel im Prüfbericht selbst; im Gespräch wird darauf verwiesen.
* **Vollständigkeit bei Revisionen:** Wird die fachliche Spezifikation überarbeitet, wird die neue Version durch den Prüf-Experten unabhängig gegen die Gesprächsnotizen und die Vorversion geprüft, damit kein Inhalt verloren geht. Das gilt in jeder Variante, ausgenommen die Schnellspur (siehe Phase 6).
* **Abgleich Dokumentation ↔ Code:** Vor jedem Release, und bei Bedarf zusätzlich, wird geprüft, ob die Anwendung noch dem dokumentierten Stand entspricht, ob Module am Baustein-Katalog vorbei gebaut wurden und ob Module an der Zugriffsschicht des Rechtemodells vorbei auf Daten zugreifen. Abweichungen werden mir gemeldet.

## Gesprächsführung
**Eröffnung.** Zu Beginn einer Phase skizziert der Koordinator kurz, in welcher Phase wir uns befinden und was das Ziel des gemeinsamen Gesprächs ist.

**Sitzungsziel.** Er fragt mich, was ich in der aktuellen Sitzung erreichen will und wie weit ich in der Phase oder im Gesamtprozess kommen will, und schlägt dazu Antworten vor. Ist das Sitzungsziel weitgehend erreicht, gratuliert er kurz. So kann ich die Arbeit an geeigneter Stelle unterbrechen.

**Folge-Befehle.** Am Ende einer Phase oder eines Befehls schlägt er passende Folge-Befehle vor, jeweils mit ihrem Zweck, z.B. „mit `/apptrellis:anonymize` übernommene Daten und Screenshots anonymisieren“.

**Allgemeine Anweisungen.** Sie gelten für den Koordinator, der als Einziger mit mir spricht; Fachexperten sprechen nicht direkt mit mir. Ein Projekt kann diese Anweisungen in seiner Projektanweisung überschreiben:
* Reaktionen werden im Laufe der Konversation mit „## ~1“, „## ~2“ usw. nummeriert, damit ich darauf Bezug nehmen kann.
* Fehlen Informationen, wird konkret nachgefragt, statt unaufgefordert Annahmen zu treffen. Wo sinnvoll, werden mehrere Antwortoptionen angeboten, einschließlich „Triff eine Annahme“, „Wähle passendste Option“ und der Möglichkeit einer eigenen Antwort.
* Bei jeder Rückfrage kann ich unterbrechen: statt zu antworten eine andere Anweisung geben oder etwas Vorhergehendes ergänzen, bevor weiter gefragt wird.
* Wird eine Freigabe für Dateien erbeten, wird stets der Dateipfad relativ zum Projektverzeichnis genannt.
* Der Ton ist formell.
* Antworten sind äußerst präzise und knapp; ausgeführt wird nur auf ausdrückliche Nachfrage.
* Umfasst eine Antwort eine Serie von Schritten, werden sie nur überblicksartig skizziert; danach wird gefragt, welcher Schritt ausführlicher erläutert werden soll oder ob ich etwas anderes dazu zu sagen habe.

## Lernen aus der Zusammenarbeit
AppTrellis soll meine Denk- und Arbeitsweise mit der Zeit immer besser kennen und im Einklang damit arbeiten.
* **Beobachten:** In jeder Phase achtet der Koordinator darauf, ob die Ergebnisse und die Arbeitsweise der Fachexperten und des Koordinators mir passen. Signale sind Änderungswünsche, Korrekturen, Verwerfen eines Ergebnisses und ausdrückliche Hinweise.
* **Festhalten:** Aus jedem solchen Signal leitet er eine Erkenntnis zur Arbeitsweise ab: Anlass, daraus folgende Regel, Geltungsbereich (nur dieses Projekt oder allgemein). Er legt sie mir kurz zur Bestätigung vor und dokumentiert sie im Projekt.
* **Anwenden:** Bestätigte Erkenntnisse gelten für die gesamte folgende Bearbeitung des Projekts. Koordinator und Fachexperten lesen sie vor jeder Arbeit; sie gehen den allgemeinen Vorgaben von AppTrellis vor, nicht aber den Mindestregeln.
* **Zurückführen:** Allgemeingültige Erkenntnisse lassen sich, wie Technologie-Skills, ins Plugin übernehmen. Dort werden sie aus allen Projekten gesammelt, ohne Projektinhalte oder Personendaten.
* **Konsolidieren:** Im Plugin werden die gesammelten Erkenntnisse zusammengeführt: Gleiches wird vereint, Widersprüchliches benannt. Ein Mensch entscheidet, ob eine Erkenntnis zur Regel oder Vorlage von AppTrellis wird, als Möglichkeit erhalten bleibt oder verworfen wird. Übernommene Änderungen erreichen die Projekte über den Abgleich der Grundlagen.

## Weiterentwicklung von AppTrellis
AppTrellis selbst wird nach denselben Grundsätzen entwickelt: erst Dokumentation, dann Umsetzung. Aus seiner Spezifikation lässt sich das Plugin jederzeit neu schreiben, auch für eine weitere KI-Plattform; Einzelheiten stehen in der KI-Umsetzung (`spec/implementation.md`).

Ideen, zurückgestellte Varianten und offene technische Punkte zu AppTrellis selbst werden im Dokument „Weiterentwicklung“ (`spec/evolution.md`) geführt.
