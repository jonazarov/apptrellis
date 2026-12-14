<!-- spec: RUL-02 -->
# Sicherheits-Grundanforderungen

## Anforderungen

Technologieneutral, anzuwenden, soweit die Anwendung betroffen ist:

* Rechte werden auf dem Server und je Objekt geprüft; was nicht ausdrücklich erlaubt ist, ist verboten (siehe Rechtemodell).
* Sitzungen haben ein Ende; Abmelden beendet die Sitzung auf dem Server.
* Passwörter werden nur mit einem dafür vorgesehenen Verfahren gespeichert; Fehlversuche bei der Anmeldung werden gebremst.
* Jede Eingabe wird auf dem Server geprüft; schreibende Anfragen sind gegen Fälschung geschützt.
* Fehlermeldungen zeigen keine Interna; Debug-Funktionen sind im Betrieb aus.
* Sicherheitsereignisse (Anmeldung, Rechteänderungen, Admin-Aktionen, Exporte) werden protokolliert.
* Testkonten gibt es nie in Produktion.

---

## Hinweise zur Anwendung (nicht Teil der Anforderungen)

* Beurteile je Anforderung, ob sie die Anwendung betrifft. Betrifft sie sie nicht (z.B. keine Anmeldung, daher keine Sitzungen), halte das mit Begründung fest und übergehe sie nicht stillschweigend. Im Entwurf nennt der Sicherheitsabschnitt je Anforderung, wie sie erfüllt wird oder warum sie entfällt.
* Diese Datei gilt neben den Mindestregeln (`core-rules.md`) und ersetzt sie nicht. Mit einem Regelwerk gilt je Fall die strengere Regel.

## Schutzbedarf

Der Schutzbedarf ändert nicht den Inhalt dieser Anforderungen, sondern die Untergrenzen der Prozesselemente. Bei „normal“ sind Härtungsprüfung und Datenschutzprüfung vor dem Go-live Pflicht, bei „hoch“ gelten zusätzlich für Technischer Entwurf, unabhängige Prüfung, Tests und Abnahme mindestens die Variante E. Die Untergrenzen stehen in `process-elements.yaml`.
