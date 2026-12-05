# SWE Assistant

A curated collection of Claude AI skills for software engineers, organized by recurring engineering situations and informed by established engineering literature.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21982920.svg)](https://doi.org/10.5281/zenodo.21982920)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Skills: 50](https://img.shields.io/badge/skills-50-blue.svg)](#skills)
[![Plugin: Claude](https://img.shields.io/badge/plugin-Claude-purple.svg)](https://docs.claude.com/en/docs/claude-code)

---

## Overview

This repository provides a working set of AI **skills** — situation-triggered coaching prompts — for software engineers in early and mid-career. Each skill activates when the user is in (or about to enter) a specific engineering situation, and surfaces a checklist, frame, or question drawn from established engineering practice rather than producing the work for the user.

**Intended audience:** computer science students, junior and mid-level software engineers, engineering educators, and curriculum designers.

**Scope.** This is a *coaching framework*, not a code-generation toolkit. It is written for engineers who **own outcomes end to end** rather than implement specified work, which is the ordinary condition at smaller companies — so interface and experience design is treated as part of software engineering rather than a separate discipline (see [`docs/LIMITATIONS.md`](./docs/LIMITATIONS.md), Section 8). The skills aim to make practitioners better at the underlying engineering work, not to perform that work for them. They will not write code, design systems, or compose documents on the user's behalf; they will prompt the user through frameworks for doing those things deliberately.

**Positioning.** The project offers two separable artifacts:

1. **A methodology** for packaging engineering wisdom as situation-triggered AI-coaching skills (documented in [`docs/METHODOLOGY.md`](./docs/METHODOLOGY.md)). The methodology is the primary intended contribution and is meant to be applied by other educators, researchers, and practitioners building their own skill sets from their own sources.
2. **A reference implementation** — the 50 skills currently in this repository — built from one author's reading of one set of source materials. These are presented as a worked example demonstrating what the methodology produces in practice. They are explicitly *not* offered as authoritative content. Faculty and other adopters are expected to disagree with specific skills, fork the implementation, replace content, and build alternative versions appropriate to their student populations.

**Format.** Each skill is a Markdown file with YAML frontmatter (Anthropic skills format), installable as a Claude plugin (Claude Code CLI or Claude Cowork desktop). The skills can also be read directly as standalone reference material, independent of any AI tool.

## Background

The design rests on three theoretical anchors, drawn from the engineering literature:

1. **A four-pillar model of engineering competence** — Technical Knowledge, Execution, Communication, Leadership — adapted from Riccomini and Ryaboy (*The Missing Readme*, 2021, Ch. 1). Every skill in this repository declares which pillar(s) it strengthens.
2. **A five-stage career progression** — Newcomer → Ramp-Up → Contributor → Operator → Owner — also adapted from Riccomini and Ryaboy. Skills are tagged with the stage(s) they most apply to.
3. **Broadwell's Four Stages of Competence** (unconscious incompetence → conscious incompetence → conscious competence → unconscious competence). The skills are designed to accelerate the climb from Stage 1 to Stage 3, where deliberate practice is teachable; Stage 4 (automaticity) is left to time on task.

Further theoretical references — including Fowler's Technical Debt Quadrant, Feathers' *Working Effectively with Legacy Code*, Beams' commit-message conventions, and others — are cited inline in the relevant skill bodies and tracked in [`READING-LIST.md`](./research/READING-LIST.md).

The broader theoretical grounding (deliberate practice, scaffolding theory, situated cognition, cognitive load theory, and the AI-augmented learning literature) is documented in [`docs/THEORETICAL-FOUNDATIONS.md`](./docs/THEORETICAL-FOUNDATIONS.md).

## Repository Contents

```
swe-assistant/
├── .claude-plugin/
│   └── marketplace.json            Marketplace manifest (lists the swe-assistant plugin)
├── README.md                       This file
├── OBJECTIVES.md                   Four-pillar competence rubric
├── JOURNEY.md                      Five-stage career-progression map
├── READING-LIST.md                 Source-material tracker (status: to read / read / folded)
├── LICENSE                         Creative Commons Attribution 4.0
├── CITATION.cff                    Machine-readable citation (GitHub renders as "Cite this repository")
├── CONTRIBUTING.md                 Contribution process and skill style conventions
├── CODE_OF_CONDUCT.md              Contributor Covenant 2.1
├── CHANGELOG.md                    Release history, and the versioning rules this repository follows
├── MISFIRE-LOG.md                  Diagnosed misfires: skills that over-fired, under-fired, or mis-routed
├── notes/                          Working reading notes; raw material for future skills, not skills themselves
├── scripts/
│   ├── sync-to-claude.sh           Sync the local plugin into Claude's cache
│   └── misfire-report.py           Turn captured routing events into misfire candidates for triage
├── docs/                           Academic and pedagogical documentation
│   ├── THEORETICAL-FOUNDATIONS.md  Educational and cognitive literature the methodology draws on
│   ├── METHODOLOGY.md              The skill-construction method, intended to be applied by others
│   ├── LIMITATIONS.md              Honest catalog of what this is, isn't, and doesn't yet establish
│   └── FOR-EDUCATORS.md            Practical guidance for course adoption, assignments, discussion
└── plugins/
    └── swe-assistant/              The plugin itself (one of many a marketplace could host)
        ├── .claude-plugin/
        │   └── plugin.json         Plugin manifest (Anthropic plugin format)
        ├── hooks/
        │   ├── hooks.json          Hook registration; auto-loaded on install, no settings.json edit
        │   └── README.md           Router design stance, pattern-maintenance gotchas, event capture
        ├── scripts/
        │   ├── swe-session-start.py      SessionStart; protocol for when to use a skill
        │   ├── swe-skill-router.py       UserPromptSubmit; shadow mode (logs, injects nothing)
        │   └── swe-skill-invocations.py  PostToolUse; records which skill actually ran
        └── skills/                 One subdirectory per skill, each containing SKILL.md
```

The repository is structured as a Claude **marketplace** that currently hosts a single **plugin** (also called `swe-assistant`). The marketplace lives at the repository root; the plugin lives under `plugins/swe-assistant/`. This is the canonical plugin layout used by Anthropic's [official plugin marketplace](https://github.com/anthropics/claude-plugins-official) and is supported by all current Claude Code versions. Top-level documentation (README, OBJECTIVES, JOURNEY, READING-LIST, docs/) is marketplace-level material that describes and contextualizes the plugin.

Each `SKILL.md` includes a description (which determines when the skill triggers in conversation), the source materials that inform it, the engineering pillar(s) it strengthens, and a structured coaching protocol.

## Skills

Skills are grouped below by the **primary pillar of competence** they strengthen, then sorted alphabetically within each group. Skills that strengthen multiple pillars are listed under the primary one; secondary pillars are noted in the *Pillar(s)* column. The grouping is offered for human navigation of this document only — at runtime the plugin auto-triggers skills based on user situation, not pillar.

### Technical Knowledge

| Skill | Stage(s) | Pillar(s) | Triggering situation |
|---|---|---|---|
| [`build-and-package`](./plugins/swe-assistant/skills/build-and-package/SKILL.md) | Any (Contributor+ most common) | Technical Knowledge, Execution | Designing or debugging a build pipeline; deciding what goes in a package, how to version it, and how to split resources for independent release lifecycles; CI hygiene |
| [`configuration`](./plugins/swe-assistant/skills/configuration/SKILL.md) | Any | Technical Knowledge, Execution | Designing or modifying application config — choosing format, setting defaults, validating at startup, config-as-code discipline |
| [`defensive-programming`](./plugins/swe-assistant/skills/defensive-programming/SKILL.md) | Any | Technical Knowledge, Execution | Writing or hardening code with safety and resilience in mind — null safety, immutability, types, exception design, resource cleanup |
| [`dependency-management`](./plugins/swe-assistant/skills/dependency-management/SKILL.md) | Any | Technical Knowledge, Execution | Adding, pinning, scoping, or debugging third-party dependencies — SemVer, transitive conflicts, vendoring vs. shading, license hygiene, circular-dependency protection |
| [`idempotency`](./plugins/swe-assistant/skills/idempotency/SKILL.md) | Any | Technical Knowledge, Execution | Designing an operation (API endpoint, handler, RPC) that can be safely retried — state-based checks, idempotency keys, dedup patterns |
| [`input-validation`](./plugins/swe-assistant/skills/input-validation/SKILL.md) | Any | Technical Knowledge, Execution | Handling external/user/network input — validating format/range/whitespace, escaping for downstream context, applying OWASP-anchored security thinking |
| [`learning-toolkit`](./plugins/swe-assistant/skills/learning-toolkit/SKILL.md) | Any | Technical Knowledge, Execution (meta) | Deliberately learning a codebase, system, tool, or domain |
| [`managing-complexity`](./plugins/swe-assistant/skills/managing-complexity/SKILL.md) | Any (Contributor+ most common) | Technical Knowledge, Execution | Making a structural decision — whether an abstraction earns its keep, where a boundary goes, why a change rippled; dependency/obscurity/inertia, YAGNI, least astonishment |
| [`logging`](./plugins/swe-assistant/skills/logging/SKILL.md) | Any | Technical Knowledge, Execution, Communication | Adding, structuring, or auditing logs — level choice, atomic messages, fast logging, redacting sensitive data |
| [`metrics`](./plugins/swe-assistant/skills/metrics/SKILL.md) | Any | Technical Knowledge, Execution | Choosing counter / gauge / histogram, picking what to measure, integrating a metrics library, watching for cardinality and sampling traps |
| [`mocking`](./plugins/swe-assistant/skills/mocking/SKILL.md) | Any | Technical Knowledge, Execution | Deciding whether and how to mock a dependency — alternatives to mocking, inline before shared, mocks as a coupling smell, keeping mocks honest |
| [`operational-tools`](./plugins/swe-assistant/skills/operational-tools/SKILL.md) | Any | Technical Knowledge, Execution, Communication | Designing or building operator-facing tools — CLIs, admin commands, recovery scripts, debug utilities — for SREs and on-call engineers |
| [`operator-playbook`](./plugins/swe-assistant/skills/operator-playbook/SKILL.md) | Operator | Technical Knowledge, Execution, Communication | Taking responsibility post-merge: delivery pipeline, observability, on-call preparation |
| [`retry-and-backoff`](./plugins/swe-assistant/skills/retry-and-backoff/SKILL.md) | Any | Technical Knowledge, Execution | Writing retry logic for remote calls — exponential backoff with jitter, thundering-herd avoidance, fail-fast-and-loudly |
| [`stress-test-understanding`](./plugins/swe-assistant/skills/stress-test-understanding/SKILL.md) | Any | Technical Knowledge (meta), Communication | Stress-testing one's own understanding of a concept, plan, or design via Socratic dialogue — force articulation, probe assumptions, counter-cases, calibrate what's known vs. still fuzzy |
| [`test-determinism`](./plugins/swe-assistant/skills/test-determinism/SKILL.md) | Any | Technical Knowledge, Execution | Diagnosing or preventing flaky tests — inject the clock, bind to port zero, isolate state, avoid sleeps, clean up no matter what |
| [`tracing`](./plugins/swe-assistant/skills/tracing/SKILL.md) | Any | Technical Knowledge, Execution | Adding distributed tracing, propagating context across service calls, setting up OpenTelemetry, debugging multi-service latency |
| [`writing-tests`](./plugins/swe-assistant/skills/writing-tests/SKILL.md) | Any | Technical Knowledge, Execution | Writing tests for code you own — choosing test type, treating tests as code, using a risk matrix instead of chasing coverage, working with QA |

### Execution

| Skill | Stage(s) | Pillar(s) | Triggering situation |
|---|---|---|---|
| [`agile-planning`](./plugins/swe-assistant/skills/agile-planning/SKILL.md) | Any | Execution, Communication | Estimating and planning inside an agile process — user stories, spikes, task breakdown, story points, backlog grooming, sprint capacity, roadmaps |
| [`changing-legacy-code`](./plugins/swe-assistant/skills/changing-legacy-code/SKILL.md) | Any | Execution, Technical Knowledge | About to modify unfamiliar, untested, or complex existing code |
| [`contributor-playbook`](./plugins/swe-assistant/skills/contributor-playbook/SKILL.md) | Contributor | Execution, Communication, Technical Knowledge | Trusted with larger work; owning a feature end-to-end; OKR / quarterly goals |
| [`deployment-discipline`](./plugins/swe-assistant/skills/deployment-discipline/SKILL.md) | Any (Contributor+ most common) | Execution, Technical Knowledge | Automating deploys, making them atomic (install-and-flip), and designing applications to deploy independently with backward/forward compatibility |
| [`incident-response`](./plugins/swe-assistant/skills/incident-response/SKILL.md) | Operator (any if on-call) | Execution, Communication, Technical Knowledge | An active production incident, or preparing for first on-call shift |
| [`new-team-onboarding`](./plugins/swe-assistant/skills/new-team-onboarding/SKILL.md) | Newcomer | Execution, Communication, Technical Knowledge | First weeks at a new company, team, or role |
| [`on-call-shift`](./plugins/swe-assistant/skills/on-call-shift/SKILL.md) | Operator (any if on-call) | Execution, Communication | Running an on-call shift when nothing is on fire — support queue triage, the P0–P4 ladder, SLI/SLO/SLA, handoffs, tracking work in tickets, avoiding burnout |
| [`owner-playbook`](./plugins/swe-assistant/skills/owner-playbook/SKILL.md) | Owner | Execution, Communication, Leadership | Driving a small project; balancing maintenance and new work; longer-term career planning |
| [`progressive-rollout`](./plugins/swe-assistant/skills/progressive-rollout/SKILL.md) | Any (Contributor+ most common) | Execution, Technical Knowledge | Deciding how to expose a deployed change — feature flags, circuit breakers, canary and blue/green ramps, dark launches — and monitoring rollouts against pre-declared SLIs |
| [`release-hygiene`](./plugins/swe-assistant/skills/release-hygiene/SKILL.md) | Any (Contributor+ most common) | Execution, Communication | Cutting a release, choosing a package repository, deciding release cadence, writing changelogs and release notes, keeping releases immutable, owning end-to-end publication |

| [`interface-decisions`](./plugins/swe-assistant/skills/interface-decisions/SKILL.md) | Any | Execution, Communication | Building or changing a user-facing surface — a screen, form, flow, or dashboard; sets the frame the other interface skills sit on |
### Communication

| Skill | Stage(s) | Pillar(s) | Triggering situation |
|---|---|---|---|
| [`working-with-managers`](./plugins/swe-assistant/skills/working-with-managers/SKILL.md) | Any | Communication, Leadership | The manager relationship — owning your 1:1, PPP status updates, writing OKRs as outcomes not tasks, assembling review evidence, giving feedback upward with SBI |
| [`asking-for-help`](./plugins/swe-assistant/skills/asking-for-help/SKILL.md) | Any | Communication, Execution | Drafting a question for a colleague; deciding whether and how to ask |
| [`code-review`](./plugins/swe-assistant/skills/code-review/SKILL.md) | Ramp-Up onward | Communication, Execution, Technical Knowledge | Giving or receiving feedback on a pull request |
| [`commit-and-pr-hygiene`](./plugins/swe-assistant/skills/commit-and-pr-hygiene/SKILL.md) | Any | Communication, Execution | Writing commit messages or preparing a pull request for review |
| [`evolvable-apis`](./plugins/swe-assistant/skills/evolvable-apis/SKILL.md) | Any (Contributor+ most common) | Technical Knowledge, Execution | Designing or changing an API that has callers — keeping the surface small, publishing a schema, classifying breaking changes, versioning deliberately |
| [`evolvable-data`](./plugins/swe-assistant/skills/evolvable-data/SKILL.md) | Any (Contributor+ most common) | Technical Knowledge, Execution | Changing stored data — schema migrations, backfills, expand-and-contract, explicit vs schemaless, protecting downstream consumers |
| [`design-doc`](./plugins/swe-assistant/skills/design-doc/SKILL.md) | Contributor onward | Communication, Execution, Technical Knowledge | Writing or reviewing a technical design document, RFC, or ADR |
| [`ramp-up-playbook`](./plugins/swe-assistant/skills/ramp-up-playbook/SKILL.md) | Ramp-Up | Communication, Execution, Technical Knowledge | Past first weeks but not yet productive — building codebase context and manager relationship |
| [`team-rituals`](./plugins/swe-assistant/skills/team-rituals/SKILL.md) | Any | Communication, Execution | Participating in or fixing the recurring meetings — standups as a status check, honest sprint reviews, retrospectives that actually change something |
| [`software-entropy`](./plugins/swe-assistant/skills/software-entropy/SKILL.md) | Any | Communication, Leadership | Frustration with code mess, before blame culture sets in |
| [`technical-design-process`](./plugins/swe-assistant/skills/technical-design-process/SKILL.md) | Contributor onward | Communication, Execution | Working out *what* to build — defining the problem with stakeholders, researching prior art, running throwaway prototypes, protecting deep-thinking time |
| [`technical-debt`](./plugins/swe-assistant/skills/technical-debt/SKILL.md) | Any (Contributor+ most common) | Communication, Leadership, Execution | Identifying, prioritizing, or proposing the payoff of specific technical debt |

| [`interface-copy`](./plugins/swe-assistant/skills/interface-copy/SKILL.md) | Any | Communication | Writing the words inside a product — button labels, error messages, empty states, confirmations, permission prompts |
| [`interface-tradeoffs`](./plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md) | Any | Communication, Technical Knowledge | A contested design call — minimal vs rich, familiar vs distinctive, fast vs deliberate; states both sides and names the deciding condition |
| [`rationing-attention`](./plugins/swe-assistant/skills/rationing-attention/SKILL.md) | Any | Communication, Execution | Deciding what to emphasize and what to let recede — a crowded screen, a log level scheme, an alert set, a document |
| [`first-run-experience`](./plugins/swe-assistant/skills/first-run-experience/SKILL.md) | Any | Communication, Execution | Designing the first encounter with something you ship — README, quickstart, setup instructions, CLI first run, or onboarding material for a new hire |
### Leadership

| Skill | Stage(s) | Pillar(s) | Triggering situation |
|---|---|---|---|
| [`change-discipline`](./plugins/swe-assistant/skills/change-discipline/SKILL.md) | Any | Leadership, Communication | Considering a rewrite, bypassing a standard, forking a library, or otherwise making a meaningful change to existing code, conventions, or stack |
| [`choose-boring-technology`](./plugins/swe-assistant/skills/choose-boring-technology/SKILL.md) | Any (Contributor+ most common) | Leadership, Technical Knowledge | Evaluating or proposing the adoption of a new technology — language, framework, database, library, tool |
| [`growth-obstacles`](./plugins/swe-assistant/skills/growth-obstacles/SKILL.md) | Any | Leadership, Communication (meta) | Expressing impostor-syndrome distortion, or showing potential Dunning-Kruger overconfidence |
| [`growth-self-check`](./plugins/swe-assistant/skills/growth-self-check/SKILL.md) | Any | Leadership, Communication (meta) | Reflecting on growth as an individual — prepping for a 1:1, performance review, promotion conversation, or development planning |

| [`design-ethics`](./plugins/swe-assistant/skills/design-ethics/SKILL.md) | Any | Leadership, Communication | A design that may work against the person using it — pre-checked boxes, obstructed cancellation, deceptive defaults; also fires unprompted |
## How to Use

### Direct reading

The skills can be read as standalone reference material — each `SKILL.md` is a self-contained Markdown document. Educators may use individual skills as discussion prompts, reading-group material, or supplementary content. No AI tool is required for this mode of use.

### As a Claude plugin

The intended primary mode of use is as an installed Claude plugin. Once installed, skills activate automatically when a user describes a matching situation in conversation with Claude.

This repository is structured as a Claude *marketplace* containing a single *plugin* (also called `swe-assistant`). Installation follows the standard marketplace-then-plugin pattern.

**Installation in Claude Code (CLI):**

Inside an active Claude Code session, run the following slash commands:

```
/plugin marketplace add tmerrien/swe-assistant
/plugin install swe-assistant@swe-assistant
```

Verify with `/plugins`, which opens an interactive list of installed plugins and the skills each provides.

**Installation in Claude desktop (Cowork):**

Open Organization settings → Plugins → **Add plugins** → choose **Add marketplace from GitHub**, then enter:

```
tmerrien/swe-assistant
```

Once the marketplace is added, install the `swe-assistant` plugin from it. The plugin-management UI path is currently gated to organization administrators in Cowork; if you do not see the relevant settings, the manual fallback below works on any account.

**Manual fallback (any platform):**

If the marketplace/plugin install path does not work for your version or environment, the plugin's `skills/` directory can be copied directly into your local Claude skills folder:

- **macOS / Linux:** copy `plugins/swe-assistant/skills/*` into `~/.claude/skills/` (each skill is its own subdirectory containing `SKILL.md`).
- **Windows:** copy `plugins/swe-assistant/skills/*` into `%USERPROFILE%\.claude\skills\`.

After copying, fully quit and relaunch Claude (closing the window is insufficient on macOS — use Cmd-Q).

**Verifying installation:**

In Claude Code, run `/plugins` to list installed plugins and their skills. In Cowork, the installed plugins appear in Organization settings → Plugins.

**A note on accuracy:**

Anthropic's plugin system has evolved rapidly during 2025–2026. The commands above reflect the documented install paths at the time of writing; if you find them inaccurate for your current Claude version, please open an issue on the repository so they can be updated. The manual fallback is the most version-independent path.

Once installed, no further action is required from the user. Skills activate based on the descriptions in their YAML frontmatter; users describe their situation in natural language and the appropriate skill (if any) is loaded automatically. A single skill may also be invoked manually with `/<skill-name>`.

**Bundled hooks (optional, no setup):**

The plugin ships three Claude Code hooks in [`plugins/swe-assistant/hooks/`](./plugins/swe-assistant/hooks), auto-loaded on install with no `settings.json` editing. One gives Claude a standing protocol at session start for *when* to reach for a skill (decision points, doubt, review); one records which skill actually ran; and the original keyword router now runs in shadow mode, logging without suggesting. See [the hooks README](./plugins/swe-assistant/hooks/README.md) for the design stance and what gets logged.

They require Python 3 on `PATH` as `python3` or `python`. **If Python is absent the skills all still work** — you lose only the session-start protocol and the logs. Note that `python`/`python3` on Windows are frequently Microsoft Store alias stubs rather than a real interpreter; a real install is needed for the hooks to run. The manual-copy fallback below installs skills only, without the hooks.

## For Researchers and Educators

Faculty members evaluating this project for course adoption, research use, or as a worked example of AI-mediated pedagogy should start with four documents in [`docs/`](./docs):

- **[`docs/THEORETICAL-FOUNDATIONS.md`](./docs/THEORETICAL-FOUNDATIONS.md)** — situates the methodology in the educational and cognitive literature: Broadwell's stages of competence, deliberate practice, scaffolding theory, situated cognition, cognitive load theory, and the emerging AI-augmented learning literature.
- **[`docs/METHODOLOGY.md`](./docs/METHODOLOGY.md)** — specifies the skill-construction method explicitly enough that others can apply it. This is the project's primary intended contribution.
- **[`docs/LIMITATIONS.md`](./docs/LIMITATIONS.md)** — honest catalog of what the project claims, what it does not claim, and what would be required to establish empirical support. Important reading before evaluation.
- **[`docs/FOR-EDUCATORS.md`](./docs/FOR-EDUCATORS.md)** — concrete pedagogical use: course-integration suggestions, sample assignments, discussion prompts, and paths for adapting the project to other contexts.

The current 50 skills are presented as one author's worked example, not as authoritative content. Faculty are explicitly invited to disagree with specific skills, fork the repository, replace content, and build alternative implementations appropriate to their student populations.

## Design Principles

The skills in this repository follow six principles. New contributions are expected to follow them as well.

1. **Prompt the thinking, do not replace it.** Skills surface checklists and questions, not finished answers. The user performs the engineering work; the skill provides scaffolding.
2. **Trigger on situations, not on topics.** A skill activates when the user is about to take a specific action, not when a topic is mentioned in passing.
3. **Synthesize sources, do not enshrine them.** Each skill's `Sources` section accumulates references over time as new materials inform the practice. No single source is treated as authoritative.
4. **Cite the literature that shaped the skill.** Every source that informed a skill is named inline, preserving the path back to the original work.
5. **Paraphrase, do not reproduce.** Skill bodies are operational ("do X, then Y"), not literary excerpts. Underlying source materials retain their own copyrights and are credited but not reproduced.
6. **Preserve productive disagreement.** Where competent practitioners genuinely disagree, a skill carries both positions and the conditions that decide between them, rather than picking a winner. This applies where the disagreement is real — not to questions that merely have two describable sides.

## How to Cite

If you reference, adapt, or build on this work, please cite it as follows:

> Merrien, T. (2026). *SWE Assistant: A curated collection of Claude AI skills for software engineers* (Version 0.1.0) [Software]. https://github.com/tmerrien/swe-assistant

A machine-readable citation is also available in [`CITATION.cff`](./CITATION.cff), which GitHub renders as a *Cite this repository* button at the top of the project page.

For inline attribution in derived works, the suggested string is:

> *Based on the SWE Assistant by T. Merrien (CC BY 4.0). https://github.com/tmerrien/swe-assistant*

## Contributing

Contributions are welcome. Areas of particular interest include:

- **New skills** for situations not yet covered, following the six design principles above.
- **Source integration** — folding wisdom from books on the [`READING-LIST.md`](./research/READING-LIST.md) into the relevant skills, updating Sources sections, and marking entries as **Folded**.
- **Trigger-description refinements** based on real-world use — cases where a skill should have activated and did not, or activated when it should not have.
- **Translation** of skills into other languages.

See [`CONTRIBUTING.md`](./CONTRIBUTING.md) for details on the contribution process, skill style conventions, and review expectations.

## License

This work is licensed under the **Creative Commons Attribution 4.0 International License** (CC BY 4.0). See [`LICENSE`](./LICENSE) for the full text.

You are free to share and adapt the material for any purpose, including academic and commercial use, provided that appropriate credit is given, a link to the license is provided, and changes are indicated.

The underlying ideas paraphrased in the skills (from *The Missing Readme*, *Working Effectively with Legacy Code*, Fowler's writing, Beams' article, and other cited works) remain the intellectual property of their respective authors and are not relicensed by this work. Forks and adaptations must preserve both this license and the inline source attributions within each skill body.

## Acknowledgements & Source Materials

This work is informed by, and gratefully acknowledges, the following primary sources. Each is credited inline in the skill bodies it shaped.

**Anchoring the project's structure:**

- Riccomini, C., & Ryaboy, D. (2021). *The Missing Readme: A Guide for the New Software Engineer*. No Starch Press. — Source of the four-pillar competence model, the five-stage journey, and the majority of individual skill frameworks.
- Broadwell, M. M. (1969). *Teaching for Learning*. — Source of the Four Stages of Competence framework underlying the project's central design goal.
- Wood, D., Bruner, J. S., & Ross, G. (1976). The role of tutoring in problem solving. *Journal of Child Psychology and Psychiatry*, 17(2). — Scaffolding theory, including the *marking critical features* function that grounds the Output Protocol's proactive-surfacing clause.

**Shaping individual skills:**

- Feathers, M. C. (2004). *Working Effectively with Legacy Code*. Prentice Hall. — The Legacy Code Change Algorithm and dependency-breaking techniques in `changing-legacy-code`.
- Fowler, M. *Technical Debt Quadrant*. https://martinfowler.com/bliki/TechnicalDebtQuadrant.html — Used in `technical-debt`.
- Beams, C. *How to Write a Git Commit Message*. https://chris.beams.io/posts/git-commit/ — The seven commit-message rules in `commit-and-pr-hygiene`.
- Horowitz, B. (2014). *The Hard Thing About Hard Things*. Harper Business. — The "10× better" decision rule used across `change-discipline` and `choose-boring-technology`.
- McKinley, D. *Choose Boring Technology*. http://boringtechnology.club/ — The innovation-tokens framework in `choose-boring-technology`.
- Ousterhout, J. (2018). *A Philosophy of Software Design*. Yaknyam Press. — The definition of complexity, and the dependency/obscurity decomposition, in `managing-complexity`.
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly. — The schema-evolution and compatibility framing shared by `evolvable-apis` and `evolvable-data`.
- Beck, K., et al. (2001). *The Agile Manifesto and its twelve principles*. https://agilemanifesto.org — Underlies `agile-planning` and `team-rituals`.
- Chi, M. T. H., et al. (1989). Self-explanations. *Cognitive Science*, 13(2); and Flavell, J. H. (1979). Metacognition and cognitive monitoring. *American Psychologist*, 34(10). — The self-explanation and metacognition research behind `stress-test-understanding`.

Additional sources are tracked in [`READING-LIST.md`](./research/READING-LIST.md), with status indicators showing which have been read and folded into the skills. The theoretical grounding for the methodology itself is set out in [`docs/THEORETICAL-FOUNDATIONS.md`](./docs/THEORETICAL-FOUNDATIONS.md).

## Maintainer

Tanguy Merrien — `tmerrien@outlook.com`

Issues and pull requests are welcome through the GitHub repository at https://github.com/tmerrien/swe-assistant.
