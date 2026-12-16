---
version: 0.1.0
date: {{DATE}}
---

# Features, fachliche Rollen und fachliche Lebenszyklen {{PROJECT_NAME}}

{{OVERVIEW}}

<!-- Ergebnis der Schritte 2 und 3 der Phase 1 (/apptrellis:idea). Füllt: requirements-engineer (Features, Rollen, Rollenkonzept, Übersicht der Lücken), lifecycle-modeler (Lebenszyklen); der Koordinator legt vor. Abgeleitet aus intake-notes.md (Pflichtlektüre; fehlt sie, wird der Auftrag zurückgegeben). Nur das WAS auf hoher fachlicher Ebene; keine Felder, Ablaufschritte oder Bildschirme; keine Swimlanes. Umfangsgrenzen (Richtwerte): höchstens ca. 12 Features; Kern-Features ca. 1 bis 4; fachliche Rollen ca. 3 bis 5; Lebenszyklen nur der Fachobjekte (Hilfs-Lebenszyklen nur, wenn für die Rollenrechte nötig, mit Zusatz „(Hilfs-Lebenszyklus)“); Gesamtlänge unter ca. 120 Zeilen ohne Kopf und Änderungsprotokoll. Überschreitungen im Rückbericht begründen oder kürzen. Gilt in allen Varianten gleich. Der Projektleiter bestätigt Features, Rollen, Lebenszyklen und Rollenkonzept getrennt (Vermerk im Änderungsprotokoll). -->

## Inhalt

0. [Grundlage](#0-grundlage)
1. [Feature-Liste](#1-feature-liste)
2. [Fachliche Rollen](#2-fachliche-rollen)
3. [Fachliche Lebenszyklen](#3-fachliche-lebenszyklen)
4. [Fachliches Rollenkonzept](#4-fachliches-rollenkonzept)
5. [Übersicht der Lücken und Widersprüche](#5-übersicht-der-lücken-und-widersprüche)
6. [Änderungsprotokoll](#6-änderungsprotokoll)

## 0. Grundlage

Abgeleitet aus den Gesprächsnotizen vom {{INTAKE_DATE}}. Nur das WAS, auf hoher fachlicher Ebene.

## 1. Feature-Liste

### 1.1 Überblick

{{FEATURE_OVERVIEW}} <!-- zwei Sätze -->

### 1.2 Kern-Features

<!-- Erkennbar am fachlichen Mehrwert. Bezug: REQ-IDs, soweit vorhanden; sonst leer. -->

| ID | Kern-Feature | Nutzen | Priorität | Bezug |
|---|---|---|---|---|
| K-1 | {{CORE_FEATURE}} | {{BENEFIT}} | {{PRIORITY}} | |

### 1.3 Unterstützende Features

<!-- Zusammenfassen (Verwalten schließt Ansehen ein); ein eigenes Feature nur bei eigenem Nutzen. Bei „alle“ Kurzform. -->

| ID | Unterstützendes Feature | Beschreibung | dient | Bezug |
|---|---|---|---|---|
| U-1 | {{SUPPORTING_FEATURE}} | {{DESCRIPTION}} | K-1 | |

## 2. Fachliche Rollen

Die fachlichen Rollen müssen nicht mit technischen Benutzerrollen zusammenfallen.

| Rolle | Beschreibung |
|---|---|
| {{ROLE}} | {{ROLE_DESCRIPTION}} |

<!-- Gegebenenfalls Hierarchie: „Eine höhere Rolle darf alles, was die niedrigere darf.“ -->

## 3. Fachliche Lebenszyklen

Übersicht: {{LIFECYCLE_OVERVIEW}} <!-- welche Objekte, welche Hilfs-Lebenszyklen -->

### 3.1 {{OBJECT}}

<!-- Stufen angelegt, gelesen, verändert, gelöscht in einer Linie; „zugewiesen“ als Abzweigung von „verändert“ mit je Zuweisungsziel; Stufen sinngemäß benannt. Lückenhafte Stellen im Diagramm und in der Tabelle mit „Lücke: …“ kennzeichnen. Hilfs-Lebenszyklen tragen den Zusatz „(Hilfs-Lebenszyklus)“ in der Überschrift. -->

```mermaid
flowchart LR
    A["{{OBJECT}} wird angelegt"] --> L["{{OBJECT}} wird gelesen"] --> V["{{OBJECT}} wird verändert"] --> D["{{OBJECT}} wird gelöscht"]
    V -.- Z["{{OBJECT}} wird zugewiesen"]
    Z -.- Z1["{{ASSIGNMENT_TARGET}}"]
```

| Stufe | Beteiligte Rollen |
|---|---|
| Anlegen | {{ROLES}} |
| Lesen | {{ROLES}} |
| Verändern | {{ROLES}} |
| Zuweisen: {{ASSIGNMENT_TARGET}} | {{ROLES}} |
| Löschen | {{ROLES}} |

## 4. Fachliches Rollenkonzept

<!-- Entsteht nach Bestätigung der Lebenszyklen aus deren Tabellen Stufe × Rolle; entfällt bei nur einer fachlichen Rolle (dann genügt ein Satz). Schlankste Fassung: wenige, klar abgegrenzte Rollen; Berechtigungen nur, wo fachlich nötig. Fachliche Ebene; die technische Fassung ist das Rechtemodell der Phase 2. -->

### 4.1 Matrix Rolle × Objekt × Operation

<!-- Je Zelle die Operationen (A anlegen, L lesen, V verändern, Z zuweisen, D löschen) und in Klammern die Sichtbarkeit (z.B. eigene, eigene Gruppe, alle); „–“ heißt kein Zugriff. -->

| Rolle | {{OBJECT}} | {{OBJECT}} |
|---|---|---|
| {{ROLE}} | {{OPERATIONS}} ({{VISIBILITY}}) | – |

### 4.2 Abgrenzung

| Rolle | Unterschied zu den anderen Rollen | Vergeben von |
|---|---|---|
| {{ROLE}} | {{DIFFERENCE}} | {{ASSIGNED_BY}} |

Mehrere Rollen je Person: {{MULTIPLE_ROLES}}

Vereinfachung: {{SIMPLIFICATION}} <!-- Rollen mit gleichen Befugnissen zur Zusammenlegung vorschlagen; sonst „keine“. Der Projektleiter entscheidet. -->

## 5. Übersicht der Lücken und Widersprüche

<!-- Pflicht ab Schritt 3. Je Bereich „vollständig, keine Fundstellen“ oder die Fundstellen. Lücke: ohne die Antwort ist eine Anforderung nicht formulierbar oder ein Lebenszyklus läuft nicht von der Anlage bis zur Löschung; beim Rollenkonzept: Operation ohne Rolle, Rolle ohne Tätigkeit, Sichtbarkeit nicht benannt. Widerspruch: die Matrix widerspricht einem Lebenszyklus, oder zwei Aussagen des Projektleiters, die nicht zugleich gelten (Fundstelle nennt beide). Fundstellen, die sich mit einer naheliegenden Annahme schließen lassen, werden als Annahme vermerkt. -->

| Bereich | Ergebnis |
|---|---|
| Features | {{RESULT}} |
| Fachliche Rollen | {{RESULT}} |
| Fachliche Lebenszyklen | {{RESULT}} |
| Fachliches Rollenkonzept | {{RESULT}} |
| Annahmen für das Ausarbeiten | {{ASSUMPTIONS}} |

## 6. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | {{DATE}} | Angelegt |

## Beispiel (beim Anlegen entfernen)

Erfunden und neutral: Eine Leihbibliothek eines Vereins. Beispielauszug (Dokumentinhalt):

````markdown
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
````
