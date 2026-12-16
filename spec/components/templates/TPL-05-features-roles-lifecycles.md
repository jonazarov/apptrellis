---
status: approved
version: 1.1.0
date: 2026-12-16
---

# TPL-05 Features, fachliche Rollen, fachliche Lebenszyklen

Vorlage für `docs/01-functional/features-roles-lifecycles.md` (Ergebnis der Schritte 2 und 3 der Phase 1). Schließt offenen Punkt 13 der KI-Umsetzung (Umfangsgrenzen und Beispiel).

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Auslöser und Voraussetzungen](#3-auslöser-und-voraussetzungen)
4. [Gliederung der Vorlage](#4-gliederung-der-vorlage)
5. [Umfangsgrenzen](#5-umfangsgrenzen)
6. [Regeln](#6-regeln)
7. [Beispiel](#7-beispiel)
8. [Abnahme](#8-abnahme)
9. [Annahmen und offene Punkte](#9-annahmen-und-offene-punkte)
10. [Änderungsprotokoll](#10-änderungsprotokoll)

## 1. Zweck

Das Dokument legt dem Projektleiter in Schritt 2 auf hoher fachlicher Ebene vor: zweistufige Feature-Liste (Kern und unterstützend), fachliche Rollen, fachliche Lebenszyklen als Blockdiagramme mit Tabelle Stufe × Rolle, alle untereinander in einer Übersicht, und danach das fachliche Rollenkonzept. Es ist Gegenstand der Bestätigung (Schritt 2) und der Prüfung auf Lücken und Widersprüche (Schritt 3) und bleibt Grundlage der Abschnitte 2, 4 und 5 der fachlichen Spezifikation. Ziel in `plugin/`: `templates/functional/features-roles-lifecycles.md`.

## 2. Quellen

Konzept: Phase 1 Ablauf Schritte 2 bis 4, Begriffe (Kern-Feature, Unterstützendes Feature, Fachliche Rolle, Fachliches Rollenkonzept, Fachlicher Lebenszyklus), Unabhängige Prüfung (Maßstab). KI-Umsetzung 3.3 (`idea`), 3.4 (`requirements-engineer`, `lifecycle-modeler`), 9 Nr. 13.

## 3. Auslöser und Voraussetzungen

* Schritt 2 von `/apptrellis:idea`, nach dem Zuhören (Schritt 1). Auch bei Revisionen, wenn sich fachlich etwas ändert (Rücksprung zu Phase 1).
* **Füllt:** `requirements-engineer` (Features, Rollen, Lebenszyklen, Rollenkonzept, Übersicht der Lücken), `lifecycle-modeler` (Abschnitt Lebenszyklen); Koordinator legt vor.
* **Pflichtlektüre des Auftrags:** `intake-notes.md`, `project-profile.md`, diese Vorlage. **Nachschlagen:** vorhandene fachliche Spezifikation nur zum Abgleich, nicht als Vorlage für die Detailtiefe (Ableitung vorrangig aus den Gesprächsnotizen). Fehlen die Gesprächsnotizen, wird der Auftrag zurückgegeben.
* Die Vorlage gilt in allen Varianten gleich (Annahme: Das Konzept unterscheidet erst das Ausarbeiten nach Variante, nicht Schritt 2).

## 4. Gliederung der Vorlage

Kopf, Überblick, Inhaltsverzeichnis, Änderungsprotokoll nach TPL-02. Dazwischen:

| Nr. | Abschnitt | Pflicht? | Inhalt |
|---|---|---|---|
| 0 | Grundlage (ein Satz) | Pflicht | Abgeleitet aus `intake-notes.md` (Stand); nur das WAS, hohe fachliche Ebene |
| 1 | Feature-Liste | Pflicht | 1.1 Überblick (zwei Sätze), 1.2 Kern-Features, 1.3 Unterstützende Features |
| 2 | Fachliche Rollen | Pflicht | Tabelle Rolle, Beschreibung; Hinweis, dass sie nicht mit technischen Benutzerrollen zusammenfallen muss; ggf. Hierarchie („höhere Rolle darf alles, was die niedrigere darf“) |
| 3 | Fachliche Lebenszyklen | Pflicht | Übersicht (Satz: welche Objekte, welche Hilfs-Lebenszyklen), dann je Objekt: Blockdiagramm + Tabelle Stufe × Rolle |
| 4 | Fachliches Rollenkonzept | Pflicht bei mehr als einer fachlichen Rolle; nach Bestätigung der Lebenszyklen | 4.1 Matrix Rolle × Objekt × Operation, je Zelle die Operationen (A anlegen, L lesen, V verändern, Z zuweisen, D löschen) mit Sichtbarkeit in Klammern (z.B. eigene, eigene Gruppe, alle); 4.2 Abgrenzung: je Rolle der Unterschied zu den anderen und wer sie vergibt; ob eine Person mehrere Rollen haben kann; Vorschlag zur Vereinfachung (Rollen mit gleichen Befugnissen zusammenlegen) oder „keine“ |
| 5 | Übersicht der Lücken und Widersprüche | Pflicht ab Schritt 3 | je Bereich (Features, Rollen, Lebenszyklen, Rollenkonzept) „vollständig, keine Fundstellen“ oder die Fundstellen; Annahmen für das Ausarbeiten |

**Feature-Tabellen:**

* Kern-Features: ID `K-n`, Feature, Nutzen (fachlicher Mehrwert), Priorität, Bezug (`REQ`-IDs, soweit vorhanden; sonst leer).
* Unterstützende Features: ID `U-n`, Feature, Beschreibung, dient (Kern-Features `K-n`, bei „alle“ Kurzform), Bezug.

**Lebenszyklus je Objekt:**

* Blockdiagramm als Text im Repo (Mermaid `flowchart LR`): Stufen angelegt, gelesen, verändert, gelöscht in einer Linie; „zugewiesen“ als Abzweigung von „verändert“ mit je Zuweisungsziel; Stufen sinngemäß benannt.
* Tabelle Stufe × Rolle: Spalten „Stufe“ und „Beteiligte fachliche Rollen“ (mit Einschränkung in Klammern, z.B. „im eigenen Bereich“). Eine Zeile je Stufe, bei Zuweisungen je Ziel.
* Hilfs-Lebenszyklen (Objekt dient nur der Durchführung, z.B. Konto) tragen den Zusatz „(Hilfs-Lebenszyklus)“ in der Überschrift.
* Lückenhafte Stellen sind im Diagramm und in der Tabelle gekennzeichnet (Vermerk „Lücke: …“).

## 5. Umfangsgrenzen

Richtwerte aus dem erprobten Durchlauf (Annahme: an einem Projekt erprobt, im Durchlauf zu bestätigen; KI-Umsetzung 9 Nr. 13). Sie stehen im Auftrag an den Fachexperten:

| Gegenstand | Grenze |
|---|---|
| Features insgesamt | höchstens ca. 12 |
| Kern-Features | in der Regel wenige; ca. 1 bis 4; mehr nur mit Begründung |
| Unterstützende Features | zusammenfassen (Verwalten schließt Ansehen ein); ein eigenes Feature nur bei eigenem Nutzen (z.B. komfortable Navigation) |
| Fachliche Rollen | ca. 3 bis 5 |
| Lebenszyklen | nur Lebenszyklen der Fachobjekte; Hilfs-Lebenszyklen nur, wenn sie für die Rollenrechte nötig sind und gekennzeichnet |
| Gesamtlänge des Dokuments | Ziel unter ca. 120 Zeilen (ohne Kopf und Änderungsprotokoll) |
| Detailtiefe | WAS, keine Ablaufschritte, keine Felder, keine Bildschirme; keine Swimlanes; Prozesse im engeren Sinn (Ablauf über mehrere Objekte) nur, wo ein solcher Ablauf die Anwendung fachlich prägt; dann Ablaufdiagramm durch `lifecycle-modeler` bzw. Event Storming (Konzept, Schritt 3) |

Überschreitet das Ergebnis die Grenzen, begründet der Fachexperte das im Rückbericht oder kürzt. Der Auftrag nennt Umfang und Form konkret und führt das Beispiel (Abschnitt 7) als Anschauung an; ohne diese Vorgaben übernimmt ein Fachexperte erfahrungsgemäß die Detailtiefe einer vorhandenen Spezifikation.

## 6. Regeln

* Die Vorlage wird dem Projektleiter zur Bestätigung oder Änderung vorgelegt, jeweils getrennt für Features, Rollen, Lebenszyklen und danach das Rollenkonzept (Konzept, Schritt 2).
* Das Rollenkonzept wird aus den Tabellen Stufe × Rolle der bestätigten Lebenszyklen abgeleitet, in der schlanksten Fassung: wenige, klar abgegrenzte Rollen; Berechtigungen nur, wo fachlich nötig. Es bleibt auf fachlicher Ebene; die technische, maschinenlesbare Fassung ist das Rechtemodell der Phase 2. Bei nur einer fachlichen Rolle entfällt es (ein Satz im Abschnitt).
* Kern-Features sind erkennbar am fachlichen Mehrwert; sind sie aus dem Zuhören nicht erkennbar, stellt der Koordinator Nachfragen unter Bezug auf Projektzweck und -mehrwert.
* Der Bezug auf Anforderungen ist optional, weil es in frühen Ständen noch keine gibt.
* Schritt 3 prüft auf derselben Ebene (Features, Rollen, Lebenszyklen, Rollenkonzept). Beim Rollenkonzept: Lücke, wenn für eine Operation auf einem Objekt keine Rolle genannt ist, eine Rolle keine Tätigkeit hat oder die Sichtbarkeit nicht benannt ist; Widerspruch, wenn die Matrix einem Lebenszyklus widerspricht; ein Vorschlag zur Vereinfachung ist keine Fundstelle. Sonst gilt als Maßstab: Lücke, wenn ohne die Antwort eine Anforderung nicht formuliert werden kann oder ein Lebenszyklus nicht von der Anlage bis zur Löschung durchläuft (fehlende Stufe, fehlende handelnde Rolle, bei Zuweisung das Gegenstück im anderen Lebenszyklus). Widerspruch: zwei Aussagen des Projektleiters, die nicht zugleich gelten; Fundstelle nennt beide. Denkbare zusätzliche Funktionen sind keine Lücke. Fundstellen, die sich mit einer naheliegenden Annahme schließen lassen, werden nicht einzeln vorgelegt, sondern als Annahme vermerkt. Prüfliste: TPL-08.
* Detailfragen gehören ins Ausarbeiten (Schritt 5) und in die Prüfung der fachlichen Spezifikation.
* Nach der Bearbeitung der Fundstellen werden nur geänderte Stellen erneut betrachtet.

## 7. Beispiel

Erfunden und neutral: Eine Leihbibliothek eines Vereins.

---

*Beispielauszug (Dokumentinhalt):*

**0. Grundlage.** Abgeleitet aus den Gesprächsnotizen vom 2026-01-10. Nur das WAS, auf hoher fachlicher Ebene.

**1. Feature-Liste**

Überblick: Die Anwendung bietet zwei Kern-Features mit eigenem Mehrwert: Bestand überblicken und Ausleihen abwickeln. Alle übrigen Features sind unterstützend.

| ID | Kern-Feature | Nutzen | Priorität | Bezug |
|---|---|---|---|---|
| K-1 | Bestand überblicken | Mitglieder finden, welche Medien vorhanden und verfügbar sind. | Muss | |
| K-2 | Ausleihen abwickeln | Verleihen, Zurücknehmen und überfällige Ausleihen erkennen. | Muss; Erinnerung per E-Mail: Kann | |

| ID | Unterstützendes Feature | Beschreibung | dient | Bezug |
|---|---|---|---|---|
| U-1 | Medien verwalten | Medien erfassen, ändern, ausmustern. | K-1, K-2 | |
| U-2 | Mitglieder verwalten | Mitglieder aufnehmen, ändern, austreten lassen. | K-2 | |
| U-3 | Konten und Rollen | Anmeldung; jeder sieht und tut, was seiner Rolle entspricht. | alle | |

**2. Fachliche Rollen**

| Rolle | Beschreibung |
|---|---|
| Verwalter | Betreut Bestand, Mitglieder und alle Ausleihen. |
| Helfer | Wickelt Ausleihen ab und sieht Bestand und Mitglieder. |
| Mitglied | Sieht den Bestand und die eigenen Ausleihen. |

Die Rollen sind abgestuft: Eine höhere Rolle darf alles, was die niedrigere darf.

**3. Fachliche Lebenszyklen**

Zwei fachliche Objekte (Medium, Ausleihe) und der Hilfs-Lebenszyklus Konto (hier nicht ausgeführt).

*3.1 Medium*

```mermaid
flowchart LR
    A["Medium wird angelegt"] --> L["Medium wird gelesen"] --> V["Medium wird verändert"] --> D["Medium wird gelöscht<br/>(ausgemustert)"]
    V -.- Z["Medium wird zugewiesen"]
    Z -.- Z1["einer Ausleihe"]
```

| Stufe | Beteiligte Rollen |
|---|---|
| Anlegen | Verwalter |
| Lesen | Alle |
| Verändern | Verwalter |
| Zuweisen: Ausleihe | Verwalter; Helfer |
| Löschen | Verwalter (nur ohne offene Ausleihe) |

*3.2 Ausleihe*

```mermaid
flowchart LR
    A["Ausleihe wird angelegt"] --> L["Ausleihe wird gelesen"] --> V["Ausleihe wird verändert<br/>(verlängert, zurückgenommen)"] --> D["Ausleihe wird gelöscht"]
    V -.- Z["Ausleihe wird zugewiesen"]
    Z -.- Z1["einem Mitglied"]
    Z -.- Z2["einem Medium"]
```

| Stufe | Beteiligte Rollen |
|---|---|
| Anlegen | Verwalter; Helfer |
| Lesen | Verwalter; Helfer; Mitglied (nur eigene) |
| Verändern | Verwalter; Helfer |
| Zuweisen: Mitglied, Medium | Verwalter; Helfer |
| Löschen | Verwalter |

**4. Fachliches Rollenkonzept**

| Rolle | Medium | Ausleihe |
|---|---|---|
| Verwalter | A L V Z D (alle) | A L V Z D (alle) |
| Helfer | L Z (alle) | A L V Z (alle) |
| Mitglied | L (alle) | L (eigene) |

Abgrenzung: Nur der Verwalter pflegt den Bestand und löscht; der Helfer wickelt Ausleihen ab; das Mitglied liest. Rollen vergibt der Verwalter; eine Person hat genau eine Rolle. Vereinfachung: keine, jede Rolle hat eigene Befugnisse.

**5. Übersicht der Lücken und Widersprüche**

| Bereich | Ergebnis |
|---|---|
| Features | vollständig, keine Fundstellen |
| Fachliche Rollen | vollständig, keine Fundstellen |
| Fachliche Lebenszyklen | Lücke: Der Lebenszyklus Mitglied fehlt, obwohl „Mitglieder verwalten“ (U-2) und die Zuweisung in 3.2 ihn voraussetzen. |
| Fachliches Rollenkonzept | vollständig, keine Fundstellen |
| Annahmen für das Ausarbeiten | Gelöschte Medien bleiben in der Ausleihhistorie als „ausgemustert“ erhalten. |

---

## 8. Abnahme

* Struktur: Abschnitte 0 bis 3 vorhanden; Abschnitt 4 nach Bestätigung der Lebenszyklen (bei mehr als einer fachlichen Rolle); Abschnitt 5 nach Schritt 3.
* Rollenkonzept: Jede Rolle aus Abschnitt 2 und jedes Objekt aus Abschnitt 3 steht in der Matrix; jede Zelle nennt Operationen mit Sichtbarkeit oder „–“; die Abgrenzung nennt je Rolle den Unterschied und wer sie vergibt; ein Vorschlag zur Vereinfachung oder „keine“ ist vorhanden.
* Zweistufige Feature-Liste; jedes unterstützende Feature nennt mindestens ein Kern-Feature, dem es dient.
* Jedes Fachobjekt der Features hat einen Lebenszyklus mit Blockdiagramm und Tabelle; Hilfs-Lebenszyklen sind gekennzeichnet.
* Umfangsgrenzen eingehalten oder begründet; keine Felder, Ablaufschritte oder Oberflächendetails.
* Jede in einer Lebenszyklus-Tabelle genannte Rolle steht in Abschnitt 2; jede Zuweisung hat ein Gegenstück im Lebenszyklus des Ziels oder eine Lückenmarkierung.
* Abgeleitet aus Gesprächsnotizen: Der Rückbericht nennt sie als gelesen.
* Schritt-3-Ergebnis je Bereich vorhanden („vollständig, keine Fundstellen“ ist vollwertig).
* Der Projektleiter hat Features, Rollen, Lebenszyklen und Rollenkonzept bestätigt (Vermerk im Änderungsprotokoll).

## 9. Annahmen und offene Punkte

* Annahme: Richtwerte aus Abschnitt 5 (Rollen 3 bis 5, Kern-Features 1 bis 4, Zeilenziel); nur die Werte „ca. 12 Features“ und „unter 120 Zeilen“ stammen aus der Erprobung (Quelle: KI-Umsetzung 9 Nr. 13 nennt die 12 als Beispiel).
* Annahme: Kurz-IDs `K-n`/`U-n`; Mermaid als Diagrammformat.
* Erledigt (W-17): Das Dokument hat den eigenen Phasenschritt `functional-basis`; `approve` gibt ihn frei, damit die fachliche Spezifikation auf einem freigegebenen Stand aufsetzt. Der Kopf der Vorlage trägt keinen Status mehr.
* Annahme: Kürzel A, L, V, Z, D für die Operationen der Matrix.
* Offen: Umfang bei Projekten mit mehr als ca. 12 Features (Aufteilung nach Bereichen?); im Durchlauf prüfen.
* Beim Bau festgelegt (3f): Der Beispielauszug (Abschnitt 7) ist noch nicht im Plugin; sein Ort wird beim Bau der Befehle festgelegt.

## 10. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | B-02, B-16 (Statuswechsel über `approve` im offenen Punkt vermerkt) |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | Festlegungen beim Bau (3f) |
| 1.1.0 | 2026-12-16 | W-16: Abschnitt 4 „Fachliches Rollenkonzept“ (Matrix Rolle × Objekt × Operation mit Sichtbarkeit, Abgrenzung, Vereinfachung), Übersicht der Lücken wird Abschnitt 5; W-17: Kopf ohne Status, Phasenschritt `functional-basis`; freigegeben durch den Projektleiter |
