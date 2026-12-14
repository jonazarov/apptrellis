# AppTrellis

**Deutsch** · [English](#english)

AppTrellis ist ein Plugin für KI-Coding-Agenten (zunächst Claude Code), das die Entwicklung einer Anwendung von der fachlichen Idee bis zum Betrieb begleitet. Der Mensch führt als Projektleiter; ein Koordinator und spezialisierte Fachexperten arbeiten zu. Grundsatz: erst Dokumentation, dann Konfiguration, dann Code.

> **Stand:** Version 0.1 für Claude Code, in Erprobung. Die Anwenderdokumentation folgt.

Installation in Claude Code (im Projektordner):

```
/plugin install apptrellis --marketplace jonazarov/apptrellis
```

Alternativ im Terminal: `claude plugin marketplace add jonazarov/apptrellis`, dann `claude plugin install apptrellis@apptrellis --scope project`. Danach `/apptrellis:setup` aufrufen.

| Ordner | Inhalt |
|---|---|
| [`spec/`](spec/) | Spezifikation des Plugins: [Konzept](spec/concept.md), [KI-Umsetzung](spec/implementation.md), [Weiterentwicklung](spec/evolution.md), [Entscheidungen](spec/decisions.md) |
| [`plugin/`](plugin/) | Das Plugin: Befehle, Fachexperten, Regeln, Vorlagen, Hooks, Werkzeuge, Technologie-Skills |
| [`tests/`](tests/) | Unit-Tests der Hooks, Werkzeuge und Skripte; Prüffälle aus Fehlern liegen in `plugin/evals/` |
| [`docs/`](docs/) | Dokumentation deutsch und englisch; vorhanden: [Phasen-Schaubild](docs/de/phase-diagram.html) (deutsch) |

Änderungen entstehen zuerst in `spec/`, dann in `plugin/` und `docs/`. Das Änderungsprotokoll steht in [`plugin/CHANGELOG.md`](plugin/CHANGELOG.md).

Lizenz: [MIT](LICENSE)

---

<a id="english"></a>
## English

AppTrellis is a plugin for AI coding agents (Claude Code first) that guides the development of an application from the business idea to operation. A human leads as project lead; a coordinator and specialised expert agents assist. Principle: documentation first, configuration second, code third.

> **Status:** version 0.1 for Claude Code, in trial. User documentation will follow.

Install in Claude Code (inside the project folder):

```
/plugin install apptrellis --marketplace jonazarov/apptrellis
```

Then run `/apptrellis:setup`.

The change log is in [`plugin/CHANGELOG.md`](plugin/CHANGELOG.md). The specification in `spec/` is written in German; user documentation in `docs/` will be available in German and English.

License: [MIT](LICENSE)
