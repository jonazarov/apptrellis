# AppTrellis

[Deutsch](README.md) · **English**

AppTrellis is a plugin for AI coding agents (Claude Code first) that guides the development of an application from the first idea to operation. A human leads as project lead; a coordinator and specialised experts do the work. Principle: documentation first, configuration second, code third.

> **Status:** version 0.4 for Claude Code, in trial.
>
> **Language:** the plugin currently talks to you in German, and the documents it produces are German. Commands, expert names, file names and folder names are English.

**Contents:** [The idea](#the-idea) · [The vision](#the-vision) · [Phase model](#phase-model) · [Installation and first steps](#installation-and-first-steps) · [Repository layout](#repository-layout)

## The idea

AppTrellis is a set of experts, commands and rules for AI-assisted application development. The name combines "app" with "trellis": applications grow in an orderly way along a framework.

The promise: from the first idea through functional and technical design to production from a single source, and consistent and maintainable ever after.

AppTrellis is an attempt to combine two things that usually exclude each other:

| | Vibe coding | Classic development | AppTrellis |
|---|---|---|---|
| Speed | high | low | high: the AI writes specification, configuration and code |
| Reliability | luck | high, through process and experience | high, through the way it is built |

Consistency and reliability are not achieved by aligning things afterwards, but by design:

* **Documentation before configuration before code.** Before a single line of code is written, the functional specification (WHAT) and the technical design (HOW) exist and have been approved by you.
* **Every element is built once.** Tables, forms and dialogs are components from a catalog; modules only configure them. The same applies to permissions: one access model, enforced in one place.
* **Rules are technically enforced.** Hooks prevent, for example, code without an approved design, secrets in the repo, or real personal data in tests.
* **The human decides.** Approvals, merge and release happen only after your explicit confirmation. No agent has access to the production server.

## The vision

You face the AI in two alternating roles: as the **customer** who brings ideas and requirements, and as the **project lead** who commissions, decides and approves. A virtual team does the work:

| Who | Role |
|---|---|
| You | Customer and project lead. The human is always responsible, never the agent. |
| Coordinator | The agent you talk to. It leads the conversation, reads the documented state and commissions the experts. |
| Experts | Subagents with a fixed role, for example requirements engineer, solution architect, UI designer, developer, tester, independent reviewer. Each has the model, prompts, skills and tools that fit its task. |

The approach is **documentation-based** and not tied to a chat history. Whatever emerges in the conversations is documented as an artifact in the Git repo: specifications, mockups, configuration, decisions, open questions. Every new expert starts with an empty context and builds on that state. So does a new session the next day, and so do human colleagues who join the project later.

Details are in the [concept](spec/concept.md); how it is implemented technically is defined in the [AI implementation](spec/implementation.md) (both in German).

## Phase model

[![Phase diagram: phases 0 to 7 with maturity decision, loop and cross-cutting topics](docs/en/phase-diagram.svg)](https://jonazarov.github.io/apptrellis/en/phase-diagram.html)

**[▶ Open the interactive diagram](https://jonazarov.github.io/apptrellis/en/phase-diagram.html)**: click a phase to see its steps, rules and results. (Source: [`docs/en/phase-diagram.html`](docs/en/phase-diagram.html))

| Phase | Name | Result | Command |
|---|---|---|---|
| 0 | Classification and setup | Classification, project configuration, repo set up | `/apptrellis:setup` |
| 1 | Functional idea | Functional specification: WHAT the application should do | `/apptrellis:idea` |
| 2 | Technical design | Technology recommendation, technical specification, mockups of all screens: HOW it is built | `/apptrellis:design` |
| 3 | Prototype | Demonstrable state with sample data (skipped depending on project class) | `/apptrellis:prototype` |
| 4 | Implementation | Code and tests according to the approved design | `/apptrellis:build` |
| – | Maturity decision | On to acceptance, another loop, or stop | `/apptrellis:decide` |
| 5 | Acceptance and release | Accepted state, live in production | `/apptrellis:accept` |
| 6 | Operation and maintenance | Continuously maintained application: bugs, changes, new requirements | `/apptrellis:change` |
| 7 | Retirement (optional) | Replaced application, archived data | `/apptrellis:change` |

Phases 1 to 4 form a loop and can be run several times until the maturity decision. How much process a project gets depends on its **project class**: H (Hobby), T (Tool) or E (Enterprise). A hobby project, for example, skips the prototype and gets by with a brief specification; an enterprise project receives an independent review before every approval.

## Installation and first steps

Organised by platform. Claude Code is currently implemented; an adapter for Codex is planned ([`spec/platforms.md`](spec/platforms.md)).

### Claude Code

**Prerequisites**

| Program | Purpose |
|---|---|
| [Claude Code](https://code.claude.com/docs) | Terminal, desktop app or IDE extension, in a local session |
| Git | Every project is a Git repo. On Windows: Git for Windows with Git Bash, because the hooks start in Bash |
| Python 3.10 or later with PyYAML | Hooks and tools of the plugin. Without Python the hooks block protected write and shell actions |
| GitHub CLI (optional) | Only for commands that open a pull request |

`/apptrellis:setup` checks these programs and tells you how to install what is missing.

**1. Create the project repo**

Create an empty folder with a Git repo for your application and open it in Claude Code:

```
git init my-application
```

**2. Install the plugin**

In Claude Code, inside the project folder:

```
/plugin marketplace add jonazarov/apptrellis
```

```
/plugin install apptrellis@apptrellis
```

Or in the terminal:

```
claude plugin marketplace add jonazarov/apptrellis
```

```
claude plugin install apptrellis@apptrellis --scope project
```

Then run `/reload-plugins` or start a new session. In the desktop app and in VS Code you can also install the plugin through the plugin manager (`/plugins`).

The installation applies per clone. Anyone who clones the repo later installs the plugin once themselves; the marketplace entry is then already in `.claude/settings.json`.

**3. Classify the project: `/apptrellis:setup`**

The coordinator asks about purpose, target group, cost frame, project class, protection level of the data and a possible predecessor. This produces:

* `apptrellis.yaml`: the project configuration. It defines for each process element how thoroughly the work is done, and can be overridden per element.
* the documentation structure under `docs/`, plus `CLAUDE.md` and `.claude/settings.json`.

**4. Work phase by phase**

Call the command from the [table above](#phase-model) for each phase, starting with `/apptrellis:idea`. Every phase command opens with a short orientation (where are we, what is the goal?), asks for your session goal and ends by suggesting suitable follow-up commands. You receive the results as documents in the repo.

Available in every phase:

| Command | Effect |
|---|---|
| `/apptrellis:approve` | View the review report and approval summary for a phase step, raise objections or approve. Experts only build on approved states. |
| `/apptrellis:status` | Show the current state: phase, project configuration, open questions, approval state per phase step. This is also how a new session or another person picks up the work. |
| `/apptrellis:configure` | Show and change the project configuration. |
| `/apptrellis:anonymize` | Anonymise screenshots and data from `raw/` before they enter the repo. |
| `/apptrellis:sync` | Align the project with a newer version of AppTrellis or of a rulebook; catches up on what a new version requires of existing projects. |

All commands and what they do: [AI implementation, section 3.3](spec/implementation.md#33-befehle-skills) (German).

**Approvals**

Approval is given per phase step, not per file: for example the functional specification, the foundations of the design, the component mockups, the modules, the screen mockups and finally the design as a whole. The state is kept in `docs/00-project/approvals.yaml`.

* Questions and review findings are settled and worked in first; after that you approve the step once.
* If a file of the step changes after approval, the step counts as changed. The next approval summary then shows only what changed.
* Code is written only once the functional specification and the design are approved and unchanged since.
* You receive the mockups of all screens as an overview first (`docs/02-technical/mockups/index.html`). You then decide whether you review them yourself or an expert does.

**Good to know**

* You can end a session at any time. The state lives in the files, not in the chat.
* Real personal data belongs only in the `raw/` folder, which is excluded from Git.
* Merge and release tag happen only after your explicit confirmation.
* After the first release, every change is made on its own branch `change/<CHG-ID>`, created by `/apptrellis:change`; `main` shows the released state.
* You run the data migration with real data yourself, outside the agents. `/apptrellis:migrate` names the environment your organisation has approved for real data, or asks for it.
* Plugins are supported in local sessions, not in WSL sessions; in SSH sessions the plugin's hooks may not run.
* Updating: `claude plugin marketplace update apptrellis`, then `claude plugin update apptrellis@apptrellis`. What existing projects need to catch up on after a new version is listed in [`plugin/CHANGELOG.md`](plugin/CHANGELOG.md); `/apptrellis:sync` evaluates it.

## Repository layout

| Folder | Contents |
|---|---|
| [`spec/`](spec/) | Specification of the plugin (German): [concept](spec/concept.md), [AI implementation](spec/implementation.md), [platforms](spec/platforms.md), [evolution](spec/evolution.md), [decisions](spec/decisions.md) |
| [`plugin/`](plugin/) | The plugin: commands, experts, rules, templates, hooks, tools, technology skills |
| [`tests/`](tests/) | Unit tests of hooks, tools and scripts; test cases derived from failures live in `plugin/evals/` |
| [`docs/`](docs/) | Documentation in German and English: phase diagram ([German](docs/de/phase-diagram.html), [English](docs/en/phase-diagram.html)) |

AppTrellis itself is developed documentation first: changes start in `spec/`, then go to `plugin/` and `docs/`. The change log is in [`plugin/CHANGELOG.md`](plugin/CHANGELOG.md).

License: [MIT](LICENSE)
