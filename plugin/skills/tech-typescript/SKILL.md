---
name: tech-typescript
description: "Fachwissen zu TypeScript: Typsystem, tsconfig, strenger Modus, typisierte Schnittstellen und Zugriffsschicht, Laufzeitvalidierung an Systemgrenzen. Nicht für Laufzeit und Pakete (tech-nodejs) oder React-Komponenten (tech-react)."
status: draft
version: 0.2.0
date: 2026-12-15
---
<!-- spec: SKL-10 -->

# TypeScript

TypeScript ergänzt JavaScript um ein statisches Typsystem. Der Compiler prüft Typen vor der Ausführung; zur Laufzeit existieren sie nicht. Dieser Skill behandelt Sprache, Typsystem und Compiler-Einstellungen. Laufzeit, Module und Paketverwaltung stehen in `tech-nodejs` (SKL-09), Oberflächen in `tech-react` (SKL-11). Quellen in Abschnitt 2.

## Inhalt

1. [Einsatzgebiet](#1-einsatzgebiet)
2. [Dokumentation](#2-dokumentation)
3. [Zugangsprüfung](#3-zugangsprüfung)
4. [Prototyp, Entwicklung, Test](#4-prototyp-entwicklung-test)
5. [Bausteine](#5-bausteine)
6. [Rechtemodell](#6-rechtemodell)
7. [Schemaänderungen und Rollback](#7-schemaänderungen-und-rollback)
8. [Fallstricke, Beispiele, Prüffragen](#8-fallstricke-beispiele-prüffragen)
9. [Änderungsprotokoll](#9-änderungsprotokoll)

## 1. Einsatzgebiet

* **Einsatz:** typisierter Code für Server (Node.js) und Oberfläche (Browser, z.B. React). Gegenüber reinem JavaScript fängt der Compiler Tippfehler, falsche Aufrufe und vergessene Null-Fälle vor der Ausführung ab; Schnittstellen der Bausteine lassen sich als Typen festschreiben und bleiben bei Änderungen prüfbar.
* **Grenzen:**
  * Typen gelten nur zur Übersetzungszeit. Das Handbuch beschreibt TypeScript als statische Typprüfung für JavaScript, die vor der Ausführung läuft. Daten von außen (Eingaben, Dateien, API-Antworten) sind zur Laufzeit nicht durch Typen geschützt; dafür ist Laufzeitvalidierung nötig (Abschnitt 4).
  * Lernaufwand und Konfigurationsaufwand (`tsconfig.json`); Bibliotheken ohne eigene Typen brauchen Typdefinitionen oder eine eigene Deklaration.
  * Ausführung: Entweder Übersetzung nach JavaScript (`tsc` oder Bündler) oder Ausführung ohne eigenen Übersetzungsschritt. Node.js kann `.ts`-Dateien direkt ausführen („type stripping“: Typen werden entfernt, es gibt keine Typprüfung und keine Codeerzeugung). Eingeschränkt auf löschbare Syntax (keine `enum`, keine ausführbaren `namespace`, keine Parameter-Eigenschaften), `tsconfig.json` wird zur Laufzeit ignoriert, Dateiendung `.ts` im Import ist Pflicht, `.tsx` und TypeScript in `node_modules` werden nicht unterstützt. Voraussetzung ist eine Node.js-Version, in der das Entfernen von Typen verfügbar ist (Mindestversion und Stabilität in Quelle 3). Typprüfung bleibt Aufgabe von `tsc --noEmit` im Test.
* **Lizenzmodell und Kostentreiber:** quelloffen unter Apache-2.0 (Quelle 4). Keine Lizenzkosten; Kostentreiber sind nur Build- und Prüfschritte in der Entwicklung. Eignung nach Projektklasse: H (Betriebskosten nahe null) geeignet, E und T ebenso; es entsteht keine Laufzeitabhängigkeit, wenn nach JavaScript übersetzt wird.

## 2. Dokumentation

Quellenverzeichnis; tagesaktuelle Angaben (Preise und Lizenzbedingungen, Versionen und Unterstützung, Sicherheitshinweise) werden bei Bedarf dort abgerufen.

| Quelle | Beantwortet | Link | Abrufdatum |
|---|---|---|---|
| TypeScript Dokumentation (Einstieg) | Überblick über Handbuch und Referenzen | https://www.typescriptlang.org/docs/ | 2026-12-14 |
| Quelle 1: TSConfig-Referenz | Bedeutung und Standardwerte der Compiler-Optionen | https://www.typescriptlang.org/tsconfig/ | 2026-12-14 |
| Quelle 2: TypeScript Handbuch | Sprache und Typsystem | https://www.typescriptlang.org/docs/handbook/intro.html | 2026-12-14 |
| Quelle 3: Node.js: TypeScript ausführen (type stripping) | Voraussetzungen und Einschränkungen der Ausführung ohne Build | https://nodejs.org/api/typescript.html | 2026-12-14 |
| Quelle 4: Preise und Lizenzbedingungen (TypeScript Repository) | Lizenz | https://github.com/microsoft/TypeScript | 2026-12-14 |
| Quelle 5: Versionen und Unterstützung (Versionshinweise, hier 6.0; neuere über Quelle 7) | geänderte Standardwerte, entfernte Optionen je Hauptversion | https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html | 2026-12-14 |
| Quelle 6: Versionen und Unterstützung (Node.js Veröffentlichungsstände) | unterstützte Node.js-Linien | https://nodejs.org/en/about/previous-releases | 2026-12-14 |
| Quelle 7: Versionen und Unterstützung (TypeScript Dev Blog) | aktuelle Version, Vorabversionen, Ankündigungen | https://devblogs.microsoft.com/typescript/ | 2026-12-15 |
| Quelle 8: Sicherheitshinweise (Security-Richtlinie des Repositorys) | Meldeweg und veröffentlichte Hinweise | https://github.com/microsoft/TypeScript/security | 2026-12-15 |

Dauerhafte Vorgabe: Vor jedem Compiler-Wechsel auf eine neue Hauptversion die Versionshinweise lesen (Quelle 5 bzw. neuere über Quelle 7): Standardwerte ändern sich, veraltete Optionen entfallen.

## 3. Zugangsprüfung

Zu Beginn abzufragen (nie Werte im Skill, Repo oder Bericht):

* Ist Node.js installiert (Version) und welche Paketverwaltung ist vorgegeben? Wie bei `tech-nodejs`; hier nicht wiederholt.
* Ist TypeScript installiert (`tsc --version`, als Entwicklungsabhängigkeit im Projekt) und welche Version ist vorgegeben? Welche Hauptversion (Auswirkung geänderter Standardwerte, Quelle 5)?
* Zugang zum Paketregister (öffentlich oder privat; Anmeldedaten gehören nicht in den Skill, nicht ins Repo).
* Eigentümer des Zugangs (privat oder Organisation): im Projekt festzuhalten (`project-profile.md`).

Fehlt der Zugang (kein Paketregister, kein Node.js): wie bei `tech-nodejs`. Der Fachexperte meldet das im Rückbericht und liefert nur Typ-Entwürfe ohne Prüflauf; nichts wird als geprüft ausgegeben, was nicht übersetzt wurde.

## 4. Prototyp, Entwicklung, Test

**Prototyp:** Typen zuerst für Datenmodell und Schnittstellen der Bausteine; synthetische Daten; Ausführung ohne Build (Node.js type stripping) ist für kleine Prototypen möglich, wenn die Einschränkungen aus Abschnitt 1 eingehalten werden.

**Entwicklung:**

* `strict: true` als Standard; neuere Compiler setzen das als Standardwert; es wird trotzdem ausdrücklich gesetzt, damit alle Compiler-Versionen gleich arbeiten. Begründung: `strict` schaltet die Gruppe `noImplicitAny`, `strictNullChecks`, `strictFunctionTypes`, `strictBindCallApply`, `strictPropertyInitialization`, `noImplicitThis`, `useUnknownInCatchVariables`, `alwaysStrict` ein (Quelle 1).
* Zusätzlich empfehlenswert, nach Projektgröße zu entscheiden: `noUncheckedIndexedAccess` (Lesen über Index liefert `T | undefined`), `exactOptionalPropertyTypes` (unterscheidet „fehlt“ von „undefined“), `noImplicitOverride`, `noImplicitReturns`, `noFallthroughCasesInSwitch`, `noPropertyAccessFromIndexSignature` (Quelle 1).
* Module: `module`/`moduleResolution` auf `nodenext` für Node.js, `bundler` für Bündler-Code (Quelle 1). Für direkte Ausführung ohne Build (Quelle 3): `noEmit`, `erasableSyntaxOnly`, `verbatimModuleSyntax`, `rewriteRelativeImportExtensions` (jeweils nur, wenn die Compiler-Version die Option kennt; Quelle 1); Typimporte mit `import type`.
* **`any`:** vermeiden; für Unbekanntes `unknown` und danach eingrenzen. **Unterdrückung:** `@ts-expect-error` mit Begründung und nur an einer Stelle statt `@ts-ignore` (`@ts-expect-error` schlägt fehl, sobald der Fehler verschwindet). **Typzusicherung** (`as`) nur, wenn der Wert zuvor geprüft wurde; nie, um einen Fehler loszuwerden.
* **Typen und Werte trennen:** Typen existieren nicht zur Laufzeit; ein Typ ersetzt keine Prüfung. Wo Laufzeitwerte aus Typen gebraucht werden (Liste erlaubter Werte), den Wert definieren und den Typ ableiten (`as const`, `typeof`).
* **Laufzeitvalidierung an Systemgrenzen (Pflicht):** Eingaben von Benutzern, Dateien, Umgebungsvariablen, Antworten fremder Schnittstellen und Nachrichten (z.B. Webhooks) sind zur Laufzeit zu prüfen (Form, Typ, Wertebereich) und erst danach als typisierter Wert weiterzugeben. Typprüfung (Compiler) und Validierung (Laufzeit) sind zwei verschiedene Maßnahmen; die Typprüfung ersetzt die Validierung nicht. Umsetzung je Laufzeit (Bibliothek oder eigener Code) gehört zu `tech-nodejs`; eine Bibliothek für Schemas ist eine Technologieentscheidung mit Quelle, hier nicht festgelegt.

**Test:**

* `tsc --noEmit` (oder gleichwertig) ist Teil jeder Integration; Fehler sind Testfehler.
* Tests der Laufzeitvalidierung mit gültigen, ungültigen und Grenzwerten (fehlende Felder, falscher Typ, zusätzliche Felder).
* Typtests (Aussagen, dass ein Ausdruck sich nicht übersetzen lässt, z.B. mit `@ts-expect-error`) dort, wo ein Typ eine Schutzfunktion hat (z.B. Berechtigungstypen).
* Prüfung in der laufenden Integration: gleiche Compiler-Version und gleiche `tsconfig.json` lokal und dort.

## 5. Bausteine

**Umsetzung:**

* Schnittstelle jedes Bausteins als Typ (Eigenschaften, Ereignisse, Rückgaben). Die Typen des Baustein-Katalogs liegen an einer einzigen Stelle (ein gemeinsames Paket oder Verzeichnis, im Projekt festgelegt) und werden importiert, nicht kopiert.
* Konfiguration je Modul als typisiertes Objekt, das dem Schema des Baustein-Katalogs entspricht (`satisfies` prüft die Form, ohne den Typ des Werts zu verbreitern; ein Modul trägt nur Konfiguration, keinen eigenen Baustein-Code).
* Ein einziger gemeinsamer Satz an `tsconfig`-Grundeinstellungen (Basisdatei), Module erweitern sie nur um ihre Pfade (`extends`).

**Erkennungsmerkmale für den `drift-checker`** (jeweils an Code oder Konfigurationsdateien prüfbar):

* Suche `@ts-ignore` oder `@ts-expect-error` ohne Begründungstext in Modulcode; Treffer in Baustein-Importen sind Abweichungen.
* Suche `as any`, `: any`, `<any>` sowie `as unknown as` in Modulcode, besonders an Aufrufen von Baustein-Schnittstellen.
* Typdeklarationen (`interface X`, `type X =`) in Modulordnern, deren Name oder Form einem Typ des Katalogs entspricht (Kopien).
* Konfigurationsobjekte, die als `const config = { ... }` ohne Katalogtyp (`: KatalogTyp` oder `satisfies KatalogTyp`) übergeben werden.
* In `tsconfig.json`: `"strict": false` oder einzelne `strict*`-Flags auf `false`, `"ignoreDeprecations"` ohne Eintrag in der Projektdokumentation, `"skipLibCheck"` ohne Begründung, `"noImplicitAny": false`; Module, deren `tsconfig.json` nicht von der gemeinsamen Basisdatei erbt (`extends` fehlt).

## 6. Rechtemodell

**Umsetzung:**

* Berechtigungen (Aktion, Objekt, Rolle) als Typen: Aktionen und Rollen als Vereinigung von Zeichenketten-Literalen, die Rechte-Matrix als typisierte Tabelle. Der Compiler meldet dann nicht definierte Aktionen oder Rollen.
* Daten sind nur über die exportierte Schnittstelle der Zugriffsschicht erreichbar; deren Rückgabetypen stammen aus dem Datenmodell. Module importieren nur die Schnittstelle (öffentliches Einstiegsmodul), nicht die Datenzugriffs-Interna.
* **Typen setzen nichts durch.** Die Berechtigungsprüfung geschieht zur Laufzeit auf dem Server, je Objekt (Umsetzung in `tech-nodejs`). Ein Typ wie `Berechtigt<Dokument>` ist nur Dokumentation und Hilfe gegen Vergessen, solange kein Laufzeitcode prüft.

**Erkennungsmerkmale für den `drift-checker`:**

* Importe von Datenbank-Clients, ORM-Paketen, Dateizugriffen oder HTTP-Clients für das Datensystem außerhalb des Verzeichnisses der Zugriffsschicht (Importpfade abgleichen).
* Typzusicherungen (`as Berechtigt<...>`, `as AuthorizedUser`, `as unknown as ...`) in Aufrufen von Zugriffsfunktionen; Konstruktion „berechtigter“ Typen außerhalb der Zugriffsschicht.
* Datenobjekt-Typen in Modulen, die nicht aus dem Datenmodell importiert sind (lokal von Hand geschriebene Kopien).
* Funktionen, die Zugriffsschicht-Typen annehmen, aber an der Stelle der Verwendung ohne Prüfaufruf erzeugt werden.

## 7. Schemaänderungen und Rollback

* **Typen aus dem Datenmodell ableiten oder erzeugen**, nicht von Hand pflegen; ein Erzeugungsschritt gehört in den Build, erzeugte Dateien tragen einen Hinweis „erzeugt“.
* **Erst erweitern, später aufräumen:** neue Felder zunächst als optional (`feld?: T`; mit `exactOptionalPropertyTypes` bewusst entscheiden, ob `undefined` zulässig ist), Auswertung tolerant gegenüber fehlenden und zusätzlichen Feldern; erst wenn alle Schreiber das Feld setzen, wird es Pflicht. Entfernen erst nach der Umstellung aller Leser.
* **Übersetzungsfehler als Wegweiser:** Nach der Typänderung zeigen die Fehler der Übersetzung alle betroffenen Stellen; keine Unterdrückung zur Beschleunigung.
* **Rückwärtsverträglichkeit veröffentlichter Schnittstellen:** Eigenschaften nur hinzufügen (optional), nicht umbenennen oder Typen einengen; Breaking Changes nur mit neuer Schnittstellenversion.
* **Rollback:** Typen und Code werden gemeinsam auf die Vorversion zurückgesetzt (ein Stand im Versionsverwaltungssystem); auch die `tsconfig.json` und die TypeScript-Version (Sperrdatei der Paketverwaltung) gehören dazu. Ein Compiler-Wechsel (Hauptversion) ist eine eigene Änderung mit eigenem Rollback; neue Standardwerte (Quelle 5) vorab in die `tsconfig.json` schreiben.

## 8. Fallstricke, Beispiele, Prüffragen

### Fallstricke

* Typzusicherung statt Prüfung: `JSON.parse(text) as Kunde` prüft nichts.
* Typen für Fremddaten ohne Validierung: der Typ beschreibt dann nur den Wunsch.
* Neue Hauptversionen ändern Standardwerte (z.B. `types`, `module`, `rootDir`) und entfernen Optionen: Projekte, die auf Standardwerte bauten, brechen scheinbar ohne Codeänderung (Fehler wie „Cannot find name 'process'“: `"types": ["node"]` setzen; Quelle 5).
* Direkte Ausführung ohne Build: `enum`, Parameter-Eigenschaften und ausführbare `namespace` schlagen fehl; Importe ohne `type` für reine Typen führen zur Laufzeit zu Fehlern (Quelle 3).
* `skipLibCheck` verbirgt Typfehler in Abhängigkeiten.
* Unterschiedliche Compiler-Versionen lokal und in der Integration.

### Beispiele

Neutral und erfunden:

```ts
type Rolle = "leser" | "bearbeiter";
type Aktion = "lesen" | "aendern";
const matrix = {
  leser: ["lesen"],
  bearbeiter: ["lesen", "aendern"],
} as const satisfies Record<Rolle, readonly Aktion[]>;

function parseArtikel(eingabe: unknown): { id: string; menge: number } {
  if (typeof eingabe !== "object" || eingabe === null) throw new Error("ungültig");
  const { id, menge } = eingabe as Record<string, unknown>;
  if (typeof id !== "string" || typeof menge !== "number") throw new Error("ungültig");
  return { id, menge }; // Laufzeitprüfung, danach typisiert
}
```

### Prüffragen für den technology-expert

* Welche TypeScript-Version und welche Laufzeit sind vorgesehen, und passt die Kombination (Quellen 3 und 5)?
* Wird übersetzt oder direkt ausgeführt, und ist die genutzte Syntax dafür zulässig?
* Wo liegen die Typen des Baustein-Katalogs, und wer pflegt sie?
* Welche Systemgrenzen gibt es, und wo wird dort zur Laufzeit validiert?
* Wie werden Typen aus dem Datenmodell erzeugt, und wie läuft der Rollback?

## 9. Änderungsprotokoll

| Version | Datum | Änderung |
|---|---|---|
| 0.1.0 | 2026-12-14 | Angelegt |
| 0.1.1 | 2026-12-14 | Beschreibung im Kopf gekürzt (steht in jeder Sitzung im Kontext) |
| 0.2.0 | 2026-12-15 | Angleichung an KI-Umsetzung 3.5: keine tagesaktuellen Angaben, Abschnitt 2 als Quellenverzeichnis |
