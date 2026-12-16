---
status: approved
version: 1.3.0
date: 2026-12-16
---

# TPL-08 Prüflisten je Art des Ergebnisses

Schließt offenen Punkt 12 der KI-Umsetzung (Prüflisten erarbeiten).

## Inhalt

1. [Zweck](#1-zweck)
2. [Quellen](#2-quellen)
3. [Aufbau einer Prüfliste](#3-aufbau-einer-prüfliste)
4. [Prüflisten](#4-prüflisten)
5. [Abnahme](#5-abnahme)
6. [Annahmen und offene Punkte](#6-annahmen-und-offene-punkte)
7. [Änderungsprotokoll](#7-änderungsprotokoll)

## 1. Zweck

Je Art des Ergebnisses eine feste Prüfliste. Der Prüfer arbeitet sie ab; der Prüfbericht (TPL-07) nennt je Punkt „geprüft, ohne Befund“ oder den Befund. Ziel in `plugin/`: `templates/review/checklist-<art>.md` (Annahme: je Prüfliste eine Datei; Namen siehe 4).

## 2. Quellen

Konzept: Unabhängige Prüfung (Maßstab, Prüfumfang, Vollständigkeit bei Revisionen, Abgleich), Phase 1 Schritt 3, Rechtemodell (drei Prüfungen), Baustein-Katalog (zwei Prüfungen), Sicherheits-Grundanforderungen, Phase 5 (Prüfungen). KI-Umsetzung 3.4, 5, 6.

## 3. Aufbau einer Prüfliste

* Kopf, Überblick, Inhaltsverzeichnis, Änderungsprotokoll nach TPL-02; je Punkt: Kennung `<Kürzel>-nn`, Prüfpunkt (eine prüfbare Frage), Maßstab/Quelle (Konzept, KI-Umsetzung, Regeldatei oder Artefakt), Geltung (alle / nur Variante / nur bei Bedingung).
* Befund nur, wenn Fundstelle, verletzte Anforderung oder Regel und konkrete Folge benannt werden können (Befundschwelle). Ein Punkt ohne Befund heißt „geprüft, ohne Befund“.
* Nicht zutreffende Punkte (Geltung) heißen „entfällt“ mit Grund; sie zählen nicht als geprüft.
* Der Auftrag nennt die Prüfliste; der Prüfer ergänzt keine eigenen Punkte (Annahme: neue Punkte im Bericht nur als Hinweis „außerhalb der Prüfliste“, höchstens im Rahmen der fünf Hinweise).
* Jede Prüfliste enthält am Ende die gemeinsamen Punkte GE-1 bis GE-3.

### 3.1 Gemeinsame Punkte (in jeder Prüfliste)

| Nr. | Prüfpunkt |
|---|---|
| GE-1 | Kopf, Status, Version, Datum und Änderungsprotokoll vorhanden und stimmig (TPL-02) |
| GE-2 | Keine echten Personendaten, keine Secrets, keine Zugangsdaten im Artefakt (Mindestregeln 6, 7) |
| GE-3 | Mindestregeln und Regelentscheidungen eingehalten; Ausnahmen nur mit `EXC`/`DEC` (Mindestregeln 2, 9) |

## 4. Prüflisten

Wer prüft und wann: Konzept, Projektklassen, Element „Unabhängige Prüfung“ (H auf Wunsch, empfohlen bei Rechte- und Sichtbarkeitsregeln; T: fachliche Spezifikation und riskante Änderungen; E: vor jeder Freigabe); Schutzbedarf hoch mindestens E.

### 4.1 Fachliche Spezifikation (`checklist-requirements.md`, Kürzel FS)

Prüft `independent-reviewer`; bei Revisionen zusätzlich `requirements-reviewer` (FS-9 bis FS-10; der `requirements-reviewer` mit leerem Kontext ist der Prüf-Experte für die Vollständigkeit bei Revisionen, B-09). In der Schnellspur entfällt die Prüfung durch den Prüf-Experten; dort prüft allein der Koordinator, ob die geänderte Anforderung gegen bestehende verstößt (A-03).

| Nr. | Prüfpunkt | Maßstab |
|---|---|---|
| FS-1 | Aufbau entspricht TPL-04 (Abschnitte 1 bis 6, bei mehreren Rollen 7; je Variante 8 und 9) | Konzept, Inhalt der fachlichen Spezifikation |
| FS-2 | Jede Anforderung hat ID, Feature, Priorität; Abnahmekriterien in dem Umfang der Variante (T: Muss; E: vollständig) | Konzept, Projektklassen |
| FS-3 | Jedes Feature und jedes fachliche Objekt/jeder Lebenszyklus aus `features-roles-lifecycles.md` hat Anforderungen | Konzept, Phase 1 |
| FS-4 | Widersprüche zwischen Anforderungen, zu `intake-notes.md`, zu Entscheidungen | Maßstab: Widerspruch |
| FS-5 | Lücken: Anforderung nicht formulierbar ohne Antwort; Lebenszyklus nicht von Anlage bis Löschung | Maßstab: Lücke |
| FS-6 | Berechtigungen (Abschnitt 7): jede Rolle × Objekt × Operation entschieden; Sichtbarkeit je Datensatzmenge | Konzept, Rechtemodell |
| FS-7 | Hängt eine Muss- von einer Soll-Anforderung ab, ist das benannt | Konzept, Anforderungen prüfen |
| FS-8 | Das WAS wird beschrieben, nicht das WIE; Altsystem-Bezüge nur bei Bestandsdaten; technische Detailfragen mit „Entscheidung im Entwurf“; Annahmen gekennzeichnet | Konzept, Regeln für die Formulierung |
| FS-9 | (Revision) Inhalt der Vorversion und der Gesprächsnotizen ist vollständig übernommen oder bewusst entfallen (mit Vermerk) | Konzept, Vollständigkeit bei Revisionen |
| FS-10 | (Revision) Änderungsprotokoll nennt alle inhaltlichen Änderungen | TPL-02 |
| FS-11 | Implizite Anforderungen aus Mindestregeln, Sicherheits-Grundanforderungen und Regelwerk berücksichtigt (nur E vollständig) | Konzept, Phase 1 |
| FS-12 | Keine zurückgestellte Frage zum Dokument offen; Freigabe nicht auf Entwurf aufgesetzt | Konzept, offene Fragen |

### 4.2 Technische Spezifikation einschließlich Konfiguration (`checklist-design.md`, Kürzel TS)

Prüft `independent-reviewer`; Gegenstand: Technologie-Empfehlung, Datenmodell, Design-Grundlage, Baustein-Katalog, Rechtemodell, Sicherheit, Module, `config/`.

| Nr. | Prüfpunkt | Maßstab |
|---|---|---|
| TS-1 | Jede aktive Muss-Anforderung ist einem Modul/Dokument zugeordnet und rückverfolgbar (`REQ`) | Konzept, Nachverfolgbarkeit |
| TS-2 | Datenmodell deckt alle Objekte der fachlichen Spezifikation; keine Widersprüche zwischen Datenmodell, Rechtemodell, Modulen | Konzept, Phase 2 |
| TS-3 | `check_config.py` ohne Befund; Konfiguration verwendet nur Bausteine und Einstellungen des Katalogs (rekursiv) | KI-Umsetzung 6 |
| TS-4 | Jede Regel im Katalog nennt ihre Ebene; Ebene Modul verweist auf `EXC`/`DEC` | KI-Umsetzung 5 |
| TS-5 | Rechtemodell (nur bei mehr als einer fachlichen Rolle, sonst entfällt; B-14): Matrix vollständig, Bereiche einmal definiert, jede Ansicht und Aktion eines Moduls verweist auf eine Regel; keine Sonderregel ohne `EXC`/`DEC` | Konzept, Rechtemodell |
| TS-6 | Rechtemodell auf allen Wegen (Liste, Detail, Suche, Export, Statistik, Schnittstelle) aus derselben Quelle; serverseitige Durchsetzung beschrieben | Konzept, Rechtemodell (5) |
| TS-7 | Umsetzbarkeit auf der gewählten Technologie (Technologie-Skill Punkte 5 bis 7) | Technologie-Skill |
| TS-8 | Sicherheits-Grundanforderungen berücksichtigt, soweit die Anwendung betroffen ist | Konzept, Sicherheits-Grundanforderungen |
| TS-9 | Technologie-Empfehlung: nur zulässige Zugänge; Kosten gegen Kostenrahmen; Entscheidung dokumentiert | Konzept, Phase 2 |
| TS-10 | Vormerkungen aus Phase 1 und „Entscheidung im Entwurf“ sind entschieden und eingearbeitet | Konzept, Phase 2 Ablauf 2 |
| TS-11 | Schemaänderungen und Migration rückwärtsverträglich beschrieben (Rollback) | Konzept, Phase 4 |
| TS-12 | Umfang entspricht der Variante (Element „technical-design“); Untergrenzen des Schutzbedarfs eingehalten | Projektkonfiguration |
| TS-13 | Abhängigkeitsdokumente (fachliche Spezifikation, Design-Grundlage) sind freigegeben | Mindestregel 2 |

### 4.3 Mockups (`checklist-mockups.md`, Kürzel MK)

Prüft `independent-reviewer`; Gegenstand: Mockups der Phase 1 (nur MK-1 bis MK-3) und der Phase 2.

| Nr. | Prüfpunkt | Maßstab |
|---|---|---|
| MK-1 | Inhalte, Zuordnungen und Beschriftungen stimmen mit der fachlichen Spezifikation (Rollen, Felder, Beziehungen); erfundene Daten sind neutral und widerspruchsfrei | Auftrag; Erfahrung: Zuordnungsfehler |
| MK-2 | Keine echten Personendaten | Mindestregel 7 |
| MK-3 | Jede Oberfläche ist je Ergebnis der fachlichen Lebenszyklen vorhanden bzw. für Phase 1 nur die allgemeine Richtung | Konzept, Phase 1 und 2 |
| MK-4 | Nur freigegebene Bausteine, ausschließlich gemäß Konfiguration | Konzept, Phase 2 Ablauf 5 |
| MK-5 | Je Oberfläche genannt: fachlicher Lebenszyklus, `REQ`-IDs, Status | KI-Umsetzung 5 |
| MK-6 | Berechtigungen sichtbar korrekt (Schaltflächen/Felder je Rolle gemäß Rechtemodell) | Konzept, Rechtemodell |
| MK-7 | Zustände (leer, Fehler, fehlendes Recht) in Variante E; sonst entfällt | Konzept, Projektklassen |
| MK-8 | Der Fachexperte hat im Browser gerendert und das Ergebnis anhand eines Screenshots geprüft; Rückbericht nennt, was geprüft wurde | KI-Umsetzung 3.4 |
| MK-9 | Design entspricht Design-Grundlage (Phase 2) | Konzept, Baustein-Katalog |

### 4.4 Code (`checklist-code.md`, Kürzel CD)

Prüft `independent-reviewer` (vor Freigabe des Stands); die Tests selbst führt `tester` aus.

| Nr. | Prüfpunkt | Maßstab |
|---|---|---|
| CD-1 | Code entspricht dem freigegebenen Entwurf; jede Funktion hat `REQ`-Bezug; Abweichungen sind zuerst im Entwurf geändert | Konzept, Phase 4 |
| CD-2 | Module konfigurieren nur; keine Oberflächen-Einzelstücke am Baustein-Katalog vorbei | Konzept, Baustein-Katalog |
| CD-3 | Datenzugriffe laufen über die Zugriffsschicht; keine eigenen Rechteprüfungen in Modulen | Konzept, Rechtemodell |
| CD-4 | Tests aus `permissions.yaml` vorhanden und grün: je Rolle, Objekt, Operation; je Bereich diesseits und jenseits der Grenze | Konzept, Rechtemodell |
| CD-5 | Tests je Variante vorhanden (H: Grundfunktionen; T: zusätzlich Oberflächentests der Kernabläufe; E: zusätzlich Nutzertest/Härtung folgen in Phase 5) | Konzept, Projektklassen |
| CD-6 | Sicherheits-Grundanforderungen im Code (Server-Prüfung der Eingaben, Sitzungsende, keine Interna in Fehlern, Debug aus, Protokollierung) | Konzept, Sicherheits-Grundanforderungen |
| CD-7 | Keine Secrets, keine echten Personendaten, keine Testkonten für Produktion; Musterdaten synthetisch | Mindestregeln 6, 7; Konzept |
| CD-8 | Neue Abhängigkeiten gemeldet und festgeschrieben; Prüfung durch Menschen vermerkt | Mindestregel 8 |
| CD-9 | Schemaänderungen als rückwärtsverträgliche Migration | Konzept, Phase 4 |
| CD-10 | Übernommener Prototyp-Code ist gegen Entwurf, Baustein-Katalog, Rechtemodell und Regeln geprüft und korrigiert (sonst entfällt) | Konzept, Phase 4 |

### 4.5 Härtungsprüfung (`checklist-hardening.md`, Kürzel HD)

Prüft `independent-reviewer` in Phase 5 nach Nutzertest; Hinweisgrenze entfällt (Konzept). Die Härtungsprüfung gehört zur Abnahme: Pflicht bei T und E sowie ab Schutzbedarf `normal`, bei H auf Wunsch (A-04). Gegenstand: Anwendung (lokal/Test-System), Konfiguration.

| Nr. | Prüfpunkt | Maßstab |
|---|---|---|
| HD-1 | Rechte werden auf dem Server und je Objekt geprüft; Standard verboten (Stichprobe je Rolle und Objekt, auch direkte Aufrufe) | Sicherheits-Grundanforderungen |
| HD-2 | Sichtbarkeitsbereiche auf allen Wegen (Liste, Suche, Export, Statistik, Schnittstelle) | Rechtemodell |
| HD-3 | Sitzungen haben ein Ende; Abmelden beendet die Sitzung serverseitig | Sicherheits-Grundanforderungen |
| HD-4 | Passwortspeicherung mit vorgesehenem Verfahren; Fehlversuche gebremst | Sicherheits-Grundanforderungen |
| HD-5 | Eingaben serverseitig geprüft; schreibende Anfragen gegen Fälschung geschützt | Sicherheits-Grundanforderungen |
| HD-6 | Fehlermeldungen ohne Interna; Debug im Betrieb aus | Sicherheits-Grundanforderungen |
| HD-7 | Sicherheitsereignisse protokolliert (Anmeldung, Rechteänderungen, Admin-Aktionen, Exporte) | Sicherheits-Grundanforderungen |
| HD-8 | Keine Testkonten in Produktion; Produktiv-Secrets nicht identisch mit Entwicklungswerten | Konzept, Go-live-Punkte |
| HD-9 | Regelwerk-Vorgaben (sofern zugeschaltet) eingehalten | Konzept, Phase 5 |
| HD-10 | Offene Lücken und Ausnahmen (`gaps-and-exceptions.md`) für den Go-live bewertet; Fristen | Mindestregel 9 |
| HD-11 | Befunde des Nutzertests, die Härtungsthemen sind, sind behoben | Konzept, Phase 5 Reihenfolge |

### 4.6 Abgleich Dokumentation ↔ Code (`checklist-drift.md`, Kürzel AB)

Prüft `drift-checker` vor jedem Release und auf Wunsch.

| Nr. | Prüfpunkt | Maßstab |
|---|---|---|
| AB-1 | Jede freigegebene `REQ` hat Umsetzung und Test, jeder Code ist auf eine `REQ` rückführbar | Nachverfolgbarkeit |
| AB-2 | Anwendung entspricht dem dokumentierten Stand (Datenmodell, Konfiguration, Module, Mockups) | Konzept, Abgleich |
| AB-3 | Kein Modul ist am Baustein-Katalog vorbei gebaut (Erkennungsmerkmale aus dem Technologie-Skill, Punkt 5) | Konzept, Baustein-Katalog |
| AB-4 | Kein Modul greift an der Zugriffsschicht vorbei auf Daten zu (Erkennungsmerkmale aus dem Technologie-Skill, Punkt 6) | Konzept, Rechtemodell |
| AB-5 | `permissions.yaml` und Tests stimmen überein; `check_config.py` ohne Befund | KI-Umsetzung 6 |
| AB-6 | Release-Log (`docs/04-release/release-log.md`), Version und Eintrag in `plugin/CHANGELOG.md` (nur im Plugin-Repo, B-04) passen zum Stand | Konzept, Phase 5 |
| AB-7 | Zu jeder Abweichung: Meldung an den Projektleiter, Zuordnung „Dokumentation oder Code nachziehen“ als Option | Konzept, Abgleich |

### 4.7 Weitere Listen (Annahme: gleicher Aufbau)

* **Schritt 3 der Phase 1** (`checklist-intake.md`, Kürzel IN): Übersicht nur auf Ebene Features, Rollen, Lebenszyklen, Rollenkonzept (siehe TPL-05, 6): IN-1 Features vollständig und zweistufig; IN-2 jedes unterstützende Feature nennt ein Kern-Feature; IN-3 Rollen aus den Notizen ableitbar; IN-4 je Lebenszyklus Anlage bis Löschung; IN-5 Zuweisungen haben Gegenstück im Zielobjekt; IN-6 handelnde Rolle je Stufe; IN-7 Widersprüche zwischen Aussagen mit beiden Fundstellen; IN-8 naheliegende Annahmen gekennzeichnet statt einzeln vorgelegt; IN-9 keine Detailfragen und keine „denkbaren Funktionen“; nur bei mehr als einer fachlichen Rolle: IN-10 jede Operation auf jedem Objekt hat mindestens eine Rolle, jede Rolle mindestens eine Tätigkeit; IN-11 Sichtbarkeit je Rolle und Objekt benannt; IN-12 die Matrix widerspricht keinem Lebenszyklus. Prüft `requirements-engineer` (Übersicht), nach `rules/review.md`.
* **Nutzertest** (`checklist-usertest.md`, Kürzel NT): NT-1 Kernabläufe aus den Muss-Anforderungen mit ungeschicktem Verhalten (Fehlbedienung, leere Eingaben, Abbruch); NT-2 verständliche Fehlermeldungen; NT-3 Zustände leer/Fehler/fehlendes Recht; NT-4 Rollenwechsel; NT-5 Befunde, die Härtungsthemen sind, gesondert markiert. Prüft `user-tester`.
* **Abgleich mit dem Regelwerk** (Kürzel RW; `rules-expert`): RW-1 Regel für Regel gegenübergestellt; RW-2 jede Abweichung als strenger/lockerer/Widerspruch eingeordnet; RW-3 bei Widerspruch beide Regeln im Wortlaut; RW-4 Fassung vermerkt.
* **Technologie-Skill** (`checklist-technology-skill.md`, Kürzel TK; `independent-reviewer` bei `tech-add`, vor `tech-promote` und bei der ersten Nutzung eines Skills im Status `draft`): TK-1 die sieben Pflichtabschnitte nach TPL-09 vorhanden, Abschnitte 5 bis 7 bei Bedarf „entfällt“ mit Begründung; TK-2 keine tagesaktuellen Angaben (Preise, Lizenzbedingungen, Versionsstände, Sicherheitshinweise) und keine Zusammenfassung der verlinkten Dokumentation, Quellenverzeichnis mit Frage und Abrufdatum je Quelle und den Quellen für Preise, Versionen und Sicherheitshinweise, Unsicheres gekennzeichnet; TK-3 Erkennungsmerkmale für den `drift-checker` in Abschnitt 5 und 6 konkret prüfbar; TK-4 keine Projekt-, Organisations- oder Personendaten, keine Zugangsdaten; TK-5 `description` nennt Technologie und Anlass zum Laden; TK-6 Abgrenzung zu verwandten Skills benannt.

## 5. Abnahme

* Je Art des Ergebnisses existiert genau eine Prüfliste; jede Liste enthält GE-1 bis GE-3.
* Jeder Punkt ist eine prüfbare Frage mit Maßstab; kein Punkt verlangt Geschmacksurteile oder alternative Lösungswege.
* Jeder Punkt aus Konzept „Unabhängige Prüfung“ (Widersprüche, Lücken, Regelverstöße, Revisions-Vollständigkeit, Abgleich in drei Richtungen) ist durch mindestens einen Prüfpunkt abgedeckt.
* Die Prüflisten sind in `rules/review.md`/Prüfaufträgen referenzierbar (Dateinamen stabil).
* Ein Prüfbericht nach TPL-07 lässt sich vollständig aus einer Prüfliste erzeugen (jeder Punkt hat eine Zeile im Prüfumfang).

## 6. Annahmen und offene Punkte

* Die Punkte sind aus Konzept und KI-Umsetzung abgeleitet; eine Erprobung steht aus (KI-Umsetzung 9 Nr. 12). Kürzel und Dateinamen sind Annahmen.
* Annahme: Es gibt Listen auch für Schritt 3 der Phase 1, Nutzertest und Regelwerk-Abgleich, da der Maßstab laut Konzept für jede Prüfung gilt.
* Offen: Prüflisten für Prüfung des Prototyps (Konzept: Fachexperte prüft Grundfunktionen; unabhängige Prüfung entfällt; `approve` in Phase 3 ohne Prüfbericht, B-06). Erledigt (A-03): Für Changes der Schnellspur gibt es keine Prüfliste; dort prüft allein der Koordinator, ob die geänderte Anforderung gegen bestehende verstößt.
* Offen: Rechtliche Datenschutzprüfung (Go-live-Punkt) ist keine Prüfliste dieser Gruppe; der Prüfumfang für „Datenschutz geprüft“ ist in den Befehlsspezifikationen (`accept`) festzulegen.

## 7. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-11 | Angelegt |
| 0.1.1 | 2026-12-14 | A-03 (Schnellspur), A-04 (Härtung zur Abnahme), B-04 (`plugin/CHANGELOG.md`), B-06, B-09, B-14 |
| 1.0.0 | 2026-12-14 | Freigegeben durch den Projektleiter |
| 1.0.1 | 2026-12-14 | 3g: Prüfliste Technologie-Skill |
| 1.1.0 | 2026-12-14 | Prüfliste Technologie-Skill: TK-5 mit Grenze, TK-7 (Umfang und Dopplungen) |
| 1.2.0 | 2026-12-15 | TK-2: keine tagesaktuellen Angaben, Quellenverzeichnis mit Pflichtquellen (KI-Umsetzung 3.5); freigegeben durch den Projektleiter |
| 1.3.0 | 2026-12-16 | W-16: Prüfliste Schritt 3 um IN-10 bis IN-12 (fachliches Rollenkonzept) ergänzt; freigegeben durch den Projektleiter |
