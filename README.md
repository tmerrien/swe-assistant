<h1><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/brand/banner-dark.svg"><img src="./assets/brand/banner.svg" alt="SWE Assistant" width="100%"></picture></h1>

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-85CED1.svg?labelColor=12343A)](./LICENSE)
[![Skills: 50](https://img.shields.io/badge/skills-50-85CED1.svg?labelColor=12343A)](#skills)

A Claude Code plugin of **50 skills from the software engineering literature**. When you, or Claude on your behalf, are about to commit to a decision, Claude brings in the right one and asks what a senior engineer would ask first.

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/brand/about-to-dark.svg"><img src="./assets/brand/about-to.svg" alt="You're about to rename a column, break an API, add a dependency, cut a release, build a form or rewrite a module. Claude brings the matching skill: evolvable-data, evolvable-apis, dependency-management, release-hygiene, interface-decisions, change-discipline." width="100%"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/brand/example-dark.svg"><img src="./assets/brand/example.svg" alt="Example: you ask for a schema change with a backfill; Claude names the evolvable-data skill and asks whether anything outside the service reads the table before writing it." width="100%"></picture>

<sub>Illustrative. The wording varies.</sub>

<h2 id="install"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/brand/h-install-dark.svg"><img src="./assets/brand/h-install.svg" alt="Install" height="26"></picture></h2>

```
/plugin marketplace add tmerrien/swe-assistant
/plugin install swe-assistant@swe-assistant
```

**Turn on auto-update:** `/plugin` → **Marketplaces** → `swe-assistant`. Third-party marketplaces don't update on their own.

Then `/reload-plugins` and try:

```
I need to rename the user_name column to username in production. How should I do it?
```

Claude should name the skill it used (`evolvable-data`) and why.

<details>
<summary><b>Claude desktop, manual install, and troubleshooting</b></summary>

**Claude desktop:** Organization settings → Plugins → **Add plugins** → **Add marketplace from GitHub** → `tmerrien/swe-assistant`, then install `swe-assistant`. On organization accounts this setting may be admin-only.

**Manual install (skills only, no hooks):** copy `plugins/swe-assistant/skills/*` into `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`) and restart Claude.

**A skill never fires.** With many plugins installed, Claude Code's skill listing can overflow. It's capped at 1% of the context window, and the least-used skills lose their descriptions first. Run `/doctor` or `/context` to check, and raise `"skillListingBudgetFraction"` (for example to `0.015`) in `~/.claude/settings.json` if swe-assistant descriptions are being cut. Naming the plugin in a message ("what would swe-assistant say?") always brings in a skill.

**Install it once.** If the plugin is on your Claude account (desktop or claude.ai) *and* installed from this marketplace, two copies load and compete for the same listing space. Keep one, and set the other to `false` under `enabledPlugins` in `~/.claude/settings.json`.

**The hooks don't run.** They need Python 3 as `py`, `python3` or `python`. On Windows, the Microsoft Store alias stubs aren't real interpreters. See the [hooks README](./plugins/swe-assistant/hooks/README.md#requirements). Without Python every skill still works; you lose the judgment card, the action triggers and the logs.

**Still on an old version.** Run `/plugin marketplace update swe-assistant`, then `/reload-plugins`, and check the version in `/plugin`. In the Claude desktop app, Claude Code's own auto-updater is off (`DISABLE_AUTOUPDATER`), which also stops plugin auto-update for marketplace installs. Add `"FORCE_AUTOUPDATE_PLUGINS": "1"` to the `env` block of `~/.claude/settings.json`, with auto-update turned on for this marketplace, to get updates back.

</details>

<h2 id="how-it-works"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/brand/h-how-it-works-dark.svg"><img src="./assets/brand/h-how-it-works.svg" alt="How it works" height="26"></picture></h2>

- **Skills** are Markdown files: a situation, a frame from named sources, a short protocol, and when *not* to use it. Readable without an AI.
- **A judgment card** is in every session: one line per skill with the question a senior engineer would ask at that moment. It's there even when no skill loads.
- **Action triggers** name the right skill when Claude is about to write an ADR, open a PR, cut a release or run a migration.
- **Call any skill by name:** `/swe-assistant:design-doc`. Career skills are mostly used this way.
- **Nothing leaves your machine.** Usage logs stay in `~/.claude/swe-assistant/`; prompt text only if you opt in. See the [hooks README](./plugins/swe-assistant/hooks/README.md).

<h2 id="skills"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/brand/h-skills-dark.svg"><img src="./assets/brand/h-skills.svg" alt="Skills" height="26"></picture></h2>

Grouped by the moment they're for.

<p>
<a href="#deciding"><img src="./assets/brand/tile-deciding.svg" alt="Deciding" width="49%"></a>
<a href="#contracts"><img src="./assets/brand/tile-contracts.svg" alt="Contracts and data" width="49%"></a>
<a href="#code"><img src="./assets/brand/tile-code.svg" alt="Solid code" width="49%"></a>
<a href="#shipping"><img src="./assets/brand/tile-shipping.svg" alt="Shipping" width="49%"></a>
<a href="#production"><img src="./assets/brand/tile-production.svg" alt="Production" width="49%"></a>
<a href="#interfaces"><img src="./assets/brand/tile-interfaces.svg" alt="Interfaces" width="49%"></a>
<a href="#people"><img src="./assets/brand/tile-people.svg" alt="People" width="49%"></a>
<a href="#growth"><img src="./assets/brand/tile-growth.svg" alt="Growth" width="49%"></a>
</p>

<a name="deciding"></a>

<details>
<summary><b>Deciding what to build, and how</b> · 8 skills</summary>

| Skill | When |
|---|---|
| [`technical-design-process`](./plugins/swe-assistant/skills/technical-design-process/SKILL.md) | Working out *what* to build: an ambiguous project, the real problem, prior art, whether to prototype |
| [`design-doc`](./plugins/swe-assistant/skills/design-doc/SKILL.md) | Writing or reviewing a design doc, RFC or ADR |
| [`managing-complexity`](./plugins/swe-assistant/skills/managing-complexity/SKILL.md) | An abstraction, a boundary, flexibility you don't need yet, a change that rippled too far |
| [`choose-boring-technology`](./plugins/swe-assistant/skills/choose-boring-technology/SKILL.md) | Adding a language, framework, database or tool to the stack |
| [`change-discipline`](./plugins/swe-assistant/skills/change-discipline/SKILL.md) | A rewrite, a fork, a migration off something that works, bypassing a standard |
| [`technical-debt`](./plugins/swe-assistant/skills/technical-debt/SKILL.md) | Naming, prioritising or proposing payoff of specific debt |
| [`software-entropy`](./plugins/swe-assistant/skills/software-entropy/SKILL.md) | "This codebase is a mess", before it turns into blame |
| [`stress-test-understanding`](./plugins/swe-assistant/skills/stress-test-understanding/SKILL.md) | Poking holes in your own plan or mental model before you defend it |

</details>

<a name="contracts"></a>

<details>
<summary><b>Changing contracts and data</b> · 5 skills</summary>

| Skill | When |
|---|---|
| [`evolvable-apis`](./plugins/swe-assistant/skills/evolvable-apis/SKILL.md) | Changing an API that has callers; breaking changes, versioning, deprecation |
| [`evolvable-data`](./plugins/swe-assistant/skills/evolvable-data/SKILL.md) | Schema changes, migrations, backfills, adding personal data |
| [`configuration`](./plugins/swe-assistant/skills/configuration/SKILL.md) | Where settings live, defaults, validation at startup |
| [`dependency-management`](./plugins/swe-assistant/skills/dependency-management/SKILL.md) | Adding or pinning a library, version conflicts, licences |
| [`idempotency`](./plugins/swe-assistant/skills/idempotency/SKILL.md) | An operation that may run twice: retries, webhooks, queue replays |

</details>

<a name="code"></a>

<details>
<summary><b>Writing code that holds up</b> · 7 skills</summary>

| Skill | When |
|---|---|
| [`defensive-programming`](./plugins/swe-assistant/skills/defensive-programming/SKILL.md) | Hardening code: nulls, types, exceptions, resource cleanup |
| [`input-validation`](./plugins/swe-assistant/skills/input-validation/SKILL.md) | Anything from outside the trust boundary |
| [`retry-and-backoff`](./plugins/swe-assistant/skills/retry-and-backoff/SKILL.md) | Retrying calls that fail transiently |
| [`changing-legacy-code`](./plugins/swe-assistant/skills/changing-legacy-code/SKILL.md) | Touching code that's untested, unfamiliar or frightening |
| [`writing-tests`](./plugins/swe-assistant/skills/writing-tests/SKILL.md) | What to test, how much, which kind |
| [`mocking`](./plugins/swe-assistant/skills/mocking/SKILL.md) | Whether and how to mock a dependency |
| [`test-determinism`](./plugins/swe-assistant/skills/test-determinism/SKILL.md) | A flaky test |

</details>

<a name="shipping"></a>

<details>
<summary><b>Shipping</b> · 5 skills</summary>

| Skill | When |
|---|---|
| [`commit-and-pr-hygiene`](./plugins/swe-assistant/skills/commit-and-pr-hygiene/SKILL.md) | Commits and PRs a reviewer can follow |
| [`build-and-package`](./plugins/swe-assistant/skills/build-and-package/SKILL.md) | Build pipelines, reproducibility, what goes in a package |
| [`release-hygiene`](./plugins/swe-assistant/skills/release-hygiene/SKILL.md) | Cutting a release, changelogs, cadence, never re-publishing a version |
| [`deployment-discipline`](./plugins/swe-assistant/skills/deployment-discipline/SKILL.md) | Automated, atomic, independently deployable services |
| [`progressive-rollout`](./plugins/swe-assistant/skills/progressive-rollout/SKILL.md) | Flags, canaries, dark launches, the way back |

</details>

<a name="production"></a>

<details>
<summary><b>Running it in production</b> · 7 skills</summary>

| Skill | When |
|---|---|
| [`incident-response`](./plugins/swe-assistant/skills/incident-response/SKILL.md) | Something is broken now, or the postmortem after |
| [`on-call-shift`](./plugins/swe-assistant/skills/on-call-shift/SKILL.md) | Holding the pager when nothing is on fire |
| [`operator-playbook`](./plugins/swe-assistant/skills/operator-playbook/SKILL.md) | Owning what happens after merge: pipeline, observability, alerting |
| [`operational-tools`](./plugins/swe-assistant/skills/operational-tools/SKILL.md) | Admin and recovery tools, and guardrails that survive habit |
| [`logging`](./plugins/swe-assistant/skills/logging/SKILL.md) | Levels, structure, what never to log |
| [`metrics`](./plugins/swe-assistant/skills/metrics/SKILL.md) | Counter, gauge or histogram; SLOs; task success |
| [`tracing`](./plugins/swe-assistant/skills/tracing/SKILL.md) | Following a request across services |

</details>

<a name="interfaces"></a>

<details>
<summary><b>Interfaces people use</b> · 6 skills</summary>

| Skill | When |
|---|---|
| [`interface-decisions`](./plugins/swe-assistant/skills/interface-decisions/SKILL.md) | Building or changing a screen, form or flow |
| [`interface-tradeoffs`](./plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md) | A contested call (minimal or rich, familiar or distinctive), or whether to interrupt the user |
| [`interface-copy`](./plugins/swe-assistant/skills/interface-copy/SKILL.md) | Labels, errors, empty states: the words in the product |
| [`rationing-attention`](./plugins/swe-assistant/skills/rationing-attention/SKILL.md) | Everything looks equally important, on a screen, in logs or in alerts |
| [`first-run-experience`](./plugins/swe-assistant/skills/first-run-experience/SKILL.md) | READMEs, quickstarts, the first thing a newcomer meets |
| [`design-ethics`](./plugins/swe-assistant/skills/design-ethics/SKILL.md) | A design that may work against the person using it |

</details>

<a name="people"></a>

<details>
<summary><b>Working with people</b> · 5 skills</summary>

| Skill | When |
|---|---|
| [`code-review`](./plugins/swe-assistant/skills/code-review/SKILL.md) | Giving, receiving or preparing for a review |
| [`asking-for-help`](./plugins/swe-assistant/skills/asking-for-help/SKILL.md) | Stuck, and deciding whether and how to ask |
| [`agile-planning`](./plugins/swe-assistant/skills/agile-planning/SKILL.md) | Stories, estimates, spikes, sprint planning, appetite under a deadline |
| [`team-rituals`](./plugins/swe-assistant/skills/team-rituals/SKILL.md) | Standups, reviews and retros that change something |
| [`working-with-managers`](./plugins/swe-assistant/skills/working-with-managers/SKILL.md) | 1:1s, status updates, OKRs, self-reviews |

</details>

<a name="growth"></a>

<details>
<summary><b>Your own growth</b> · 7 skills</summary>

Usually called by name: `/swe-assistant:<skill>`.

| Skill | When |
|---|---|
| [`new-team-onboarding`](./plugins/swe-assistant/skills/new-team-onboarding/SKILL.md) | Starting at a new company or team |
| [`ramp-up-playbook`](./plugins/swe-assistant/skills/ramp-up-playbook/SKILL.md) | Past the first weeks, not yet fully productive |
| [`contributor-playbook`](./plugins/swe-assistant/skills/contributor-playbook/SKILL.md) | Owning your first features end to end |
| [`owner-playbook`](./plugins/swe-assistant/skills/owner-playbook/SKILL.md) | Driving projects and thinking about the system |
| [`growth-self-check`](./plugins/swe-assistant/skills/growth-self-check/SKILL.md) | Before a review or a 1:1: am I actually growing? |
| [`growth-obstacles`](./plugins/swe-assistant/skills/growth-obstacles/SKILL.md) | Impostor feelings, or confidence running ahead of the evidence |
| [`learning-toolkit`](./plugins/swe-assistant/skills/learning-toolkit/SKILL.md) | Deliberately learning a codebase, tool or domain |

</details>

<h2 id="built-on"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/brand/h-built-on-dark.svg"><img src="./assets/brand/h-built-on.svg" alt="Built on" height="26"></picture></h2>

Every skill names its sources and paraphrases them. The backbone is Riccomini & Ryaboy's *The Missing Readme*, with Feathers, Ousterhout, Hickey, Kleppmann, McKinley and Pereyra's *Universal Principles of UX*. The method is in [`docs/METHODOLOGY.md`](./docs/METHODOLOGY.md); the reading tracker is [`research/READING-LIST.md`](./research/READING-LIST.md).

**Honest limits.** There's no empirical evidence yet that these skills improve outcomes, and the set is one author's reading. See [`docs/LIMITATIONS.md`](./docs/LIMITATIONS.md) and the [misfire log](./research/MISFIRE-LOG.md).

<details>
<summary><b>Primary sources</b></summary>

**Structure of the project**

- Riccomini, C., & Ryaboy, D. (2021). *The Missing Readme: A Guide for the New Software Engineer*. No Starch Press. The four-pillar competence model, the five-stage journey, and most individual skill frameworks.
- Broadwell, M. M. (1969). *Teaching for Learning*. The four stages of competence behind the project's design goal.
- Wood, D., Bruner, J. S., & Ross, G. (1976). The role of tutoring in problem solving. *Journal of Child Psychology and Psychiatry*, 17(2). Scaffolding theory, including *marking critical features*.

**Individual skills**

- Feathers, M. C. (2004). *Working Effectively with Legacy Code*. Prentice Hall. `changing-legacy-code`.
- Fowler, M. *Technical Debt Quadrant*. https://martinfowler.com/bliki/TechnicalDebtQuadrant.html. `technical-debt`.
- Beams, C. *How to Write a Git Commit Message*. https://chris.beams.io/posts/git-commit/. `commit-and-pr-hygiene`.
- Horowitz, B. (2014). *The Hard Thing About Hard Things*. Harper Business. The "10× better" rule in `change-discipline` and `choose-boring-technology`.
- McKinley, D. *Choose Boring Technology*. http://boringtechnology.club/. Innovation tokens in `choose-boring-technology`.
- Ousterhout, J. (2018). *A Philosophy of Software Design*. Yaknyam Press. Complexity in `managing-complexity`.
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly. Schema evolution in `evolvable-apis` and `evolvable-data`.
- Beck, K., et al. (2001). *The Agile Manifesto*. https://agilemanifesto.org. `agile-planning` and `team-rituals`.
- Pereyra, I. *Universal Principles of UX*. Rockport. The interface skills; notes in [`research/notes/`](./research/notes/universal-principles-of-ux.md).
- Chi, M. T. H., et al. (1989). Self-explanations. *Cognitive Science*, 13(2); Flavell, J. H. (1979). Metacognition and cognitive monitoring. *American Psychologist*, 34(10). `stress-test-understanding`.

</details>

<h2 id="more"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/brand/h-more-dark.svg"><img src="./assets/brand/h-more.svg" alt="More" height="26"></picture></h2>

<details>
<summary><b>For educators and researchers</b></summary>

The project is also a **method** for packaging engineering practice as situation-triggered AI coaching. Fork it, disagree with it, build your own.

- [`docs/METHODOLOGY.md`](./docs/METHODOLOGY.md): the construction method and its six principles
- [`docs/THEORETICAL-FOUNDATIONS.md`](./docs/THEORETICAL-FOUNDATIONS.md): competence stages, deliberate practice, scaffolding, cognitive load
- [`docs/FOR-EDUCATORS.md`](./docs/FOR-EDUCATORS.md): course integrations, assignments, discussion prompts
- [`docs/OBJECTIVES.md`](./docs/OBJECTIVES.md) and [`docs/JOURNEY.md`](./docs/JOURNEY.md): the competence model and career map the skills are tagged against

</details>

<details>
<summary><b>Repository layout</b></summary>

```
.claude-plugin/marketplace.json     marketplace manifest
plugins/swe-assistant/              the plugin
  skills/<name>/SKILL.md            one directory per skill
  hooks/                            hook registration and README
  scripts/                          session protocol, prompt hook, invocation logger
docs/                               methodology, foundations, limitations, educators, framework
research/                           reading list, misfire log, reading notes
scripts/                            maintainer tools: misfire report, version bump, trigger ratchet, local sync
.github/workflows/                  checks on every PR; automatic release, tag and Zenodo archive on merge
```

</details>

<details>
<summary><b>Cite</b></summary>

Machine-readable: [`CITATION.cff`](./CITATION.cff) (*Cite this repository* on GitHub). Each release is archived on Zenodo; [this DOI](https://doi.org/10.5281/zenodo.21982920) always resolves to the latest.

> Merrien, T. (2026). *SWE Assistant* [Software]. Zenodo. https://doi.org/10.5281/zenodo.21982920

For derived works: *Based on SWE Assistant by T. Merrien (CC BY 4.0). https://github.com/tmerrien/swe-assistant*

</details>

**Contributing.** Issues and PRs welcome, especially a skill that should have fired and didn't, or fired when it shouldn't have. See [`CONTRIBUTING.md`](./CONTRIBUTING.md).

<h2 id="license"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/brand/h-license-dark.svg"><img src="./assets/brand/h-license.svg" alt="License" height="26"></picture></h2>

[CC BY 4.0](./LICENSE): share and adapt, including commercially, with attribution. **The name artwork (banners, social preview, `assets/brand/`) is excluded** and stays © Tanguy Merrien; it uses a third-party font that isn't licensed for reuse. Ideas paraphrased in the skills belong to their authors and are credited inline; forks must keep those credits.

Maintained by Tanguy Merrien (`tmerrien@outlook.com`).
