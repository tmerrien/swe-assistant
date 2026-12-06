# SWE Assistant

**Engineering judgment for Claude Code, at the moment a decision gets made.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21982920.svg)](https://doi.org/10.5281/zenodo.21982920)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Skills: 50](https://img.shields.io/badge/skills-50-blue.svg)](#skills)
[![Plugin: Claude](https://img.shields.io/badge/plugin-Claude-purple.svg)](https://code.claude.com/docs/en/plugins/overview)

AI writes the migration, the endpoint, the release script. What it doesn't do on its own is stop and ask the questions a senior engineer would ask first: *who else reads this table? Does this change break existing clients? What's the way back if the rollout goes wrong?*

SWE Assistant is a Claude Code plugin of **50 skills drawn from established engineering literature**. Claude reaches for one when you, or Claude on your behalf, are about to commit to a direction: a schema change, an API break, a release, a new dependency, an interface decision, a design review. The skill brings the frame, the checklist and the right question into that moment. It coaches the thinking rather than replacing it.

```text
You:     Add a region column to accounts and backfill it from the address table.

Claude:  Using swe-assistant:evolvable-data, since this is a schema change with a backfill.
         Before I write it: does anything outside this service read `accounts`?
         If so, this should go expand-and-contract (add the column, backfill in batches,
         switch reads, then enforce NOT NULL) rather than one migration...
```
<sub>Illustrative. The wording varies; naming the skill and why is part of the protocol.</sub>

## Install

In Claude Code:

```
/plugin marketplace add tmerrien/swe-assistant
/plugin install swe-assistant@swe-assistant
```

**Then turn on auto-update.** Claude Code auto-updates official marketplaces only. Third-party ones like this stay on the version you installed until you update them. Open `/plugin` → **Marketplaces** → `swe-assistant` → enable auto-update. Without it, fixes never reach you.

Run `/reload-plugins` (or start a new session), then try one of these:

```
I need to rename the user_name column to username in production. How should I do it?
Should we add Kafka for this, or is there something we already run that would do?
I'm on call for the first time next week. What should I set up before it starts?
```

Each should bring in a skill (`evolvable-data`, `choose-boring-technology`, `on-call-shift`), and Claude should say which one and why.

<details>
<summary><b>Claude desktop, manual install, and troubleshooting</b></summary>

**Claude desktop:** Organization settings → Plugins → **Add plugins** → **Add marketplace from GitHub** → `tmerrien/swe-assistant`, then install `swe-assistant`. On organization accounts this setting may be admin-only.

**Manual install (skills only, no hooks):** copy `plugins/swe-assistant/skills/*` into `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`) and restart Claude.

**A skill never fires.** With many plugins installed, Claude Code's skill listing can overflow. It's capped at 1% of the context window, and the least-used skills lose their descriptions first. Run `/doctor` or `/context` to check, and raise `"skillListingBudgetFraction"` (for example to `0.03`) in `~/.claude/settings.json` if swe-assistant descriptions are being cut.

**The hooks don't run.** They need Python 3 as `py`, `python3` or `python`. On Windows, the Microsoft Store alias stubs aren't real interpreters. See the [hooks README](./plugins/swe-assistant/hooks/README.md#requirements). Without Python every skill still works; you lose the session protocol and the logs.

**Still on an old version.** Run `/plugin marketplace update swe-assistant`, then `/reload-plugins`, and check the version in `/plugin`.

</details>

## How it works

- **Skills** are Markdown files Claude can load. Each one describes a situation, gives a frame drawn from named sources and a short protocol, and says when *not* to use it. You can read any of them directly; they're useful without an AI.
- **A session protocol** tells Claude *when* to reach for one: at decision points, when you're weighing options or unsure, and when you ask for a review. Not on routine execution. It's delivered at session start, after compaction, and periodically in long sessions, so a session you keep open for weeks gets it too.
- **You can call any skill by name:** `/swe-assistant:design-doc`, `/swe-assistant:growth-self-check`. The career and growth skills are mostly used this way, because nobody announces "I'm hitting a growth obstacle" mid-task.
- **Nothing leaves your machine.** The hooks log skill usage to `~/.claude/swe-assistant/` so you can see what fired. Your prompt text is recorded only if you opt in. Details are in the [hooks README](./plugins/swe-assistant/hooks/README.md).

## Skills

Grouped by the moment they're for.

**Deciding what to build, and how**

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

**Changing contracts and data**

| Skill | When |
|---|---|
| [`evolvable-apis`](./plugins/swe-assistant/skills/evolvable-apis/SKILL.md) | Changing an API that has callers; breaking changes, versioning, deprecation |
| [`evolvable-data`](./plugins/swe-assistant/skills/evolvable-data/SKILL.md) | Schema changes, migrations, backfills, adding personal data |
| [`configuration`](./plugins/swe-assistant/skills/configuration/SKILL.md) | Where settings live, defaults, validation at startup |
| [`dependency-management`](./plugins/swe-assistant/skills/dependency-management/SKILL.md) | Adding or pinning a library, version conflicts, licences |
| [`idempotency`](./plugins/swe-assistant/skills/idempotency/SKILL.md) | An operation that may run twice: retries, webhooks, queue replays |

**Writing code that holds up**

| Skill | When |
|---|---|
| [`defensive-programming`](./plugins/swe-assistant/skills/defensive-programming/SKILL.md) | Hardening code: nulls, types, exceptions, resource cleanup |
| [`input-validation`](./plugins/swe-assistant/skills/input-validation/SKILL.md) | Anything from outside the trust boundary |
| [`retry-and-backoff`](./plugins/swe-assistant/skills/retry-and-backoff/SKILL.md) | Retrying calls that fail transiently |
| [`changing-legacy-code`](./plugins/swe-assistant/skills/changing-legacy-code/SKILL.md) | Touching code that's untested, unfamiliar or frightening |
| [`writing-tests`](./plugins/swe-assistant/skills/writing-tests/SKILL.md) | What to test, how much, which kind |
| [`mocking`](./plugins/swe-assistant/skills/mocking/SKILL.md) | Whether and how to mock a dependency |
| [`test-determinism`](./plugins/swe-assistant/skills/test-determinism/SKILL.md) | A flaky test |

**Shipping**

| Skill | When |
|---|---|
| [`commit-and-pr-hygiene`](./plugins/swe-assistant/skills/commit-and-pr-hygiene/SKILL.md) | Commits and PRs a reviewer can follow |
| [`build-and-package`](./plugins/swe-assistant/skills/build-and-package/SKILL.md) | Build pipelines, reproducibility, what goes in a package |
| [`release-hygiene`](./plugins/swe-assistant/skills/release-hygiene/SKILL.md) | Cutting a release, changelogs, cadence, never re-publishing a version |
| [`deployment-discipline`](./plugins/swe-assistant/skills/deployment-discipline/SKILL.md) | Automated, atomic, independently deployable services |
| [`progressive-rollout`](./plugins/swe-assistant/skills/progressive-rollout/SKILL.md) | Flags, canaries, dark launches, the way back |

**Running it in production**

| Skill | When |
|---|---|
| [`incident-response`](./plugins/swe-assistant/skills/incident-response/SKILL.md) | Something is broken now, or the postmortem after |
| [`on-call-shift`](./plugins/swe-assistant/skills/on-call-shift/SKILL.md) | Holding the pager when nothing is on fire |
| [`operator-playbook`](./plugins/swe-assistant/skills/operator-playbook/SKILL.md) | Owning what happens after merge: pipeline, observability, alerting |
| [`operational-tools`](./plugins/swe-assistant/skills/operational-tools/SKILL.md) | Admin and recovery tools, and guardrails that survive habit |
| [`logging`](./plugins/swe-assistant/skills/logging/SKILL.md) | Levels, structure, what never to log |
| [`metrics`](./plugins/swe-assistant/skills/metrics/SKILL.md) | Counter, gauge or histogram; SLOs; task success |
| [`tracing`](./plugins/swe-assistant/skills/tracing/SKILL.md) | Following a request across services |

**Interfaces people use**

| Skill | When |
|---|---|
| [`interface-decisions`](./plugins/swe-assistant/skills/interface-decisions/SKILL.md) | Building or changing a screen, form or flow |
| [`interface-tradeoffs`](./plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md) | A contested call (minimal or rich, familiar or distinctive), or whether to interrupt the user |
| [`interface-copy`](./plugins/swe-assistant/skills/interface-copy/SKILL.md) | Labels, errors, empty states: the words in the product |
| [`rationing-attention`](./plugins/swe-assistant/skills/rationing-attention/SKILL.md) | Everything looks equally important, on a screen, in logs or in alerts |
| [`first-run-experience`](./plugins/swe-assistant/skills/first-run-experience/SKILL.md) | READMEs, quickstarts, the first thing a newcomer meets |
| [`design-ethics`](./plugins/swe-assistant/skills/design-ethics/SKILL.md) | A design that may work against the person using it |

**Working with people**

| Skill | When |
|---|---|
| [`code-review`](./plugins/swe-assistant/skills/code-review/SKILL.md) | Giving, receiving or preparing for a review |
| [`asking-for-help`](./plugins/swe-assistant/skills/asking-for-help/SKILL.md) | Stuck, and deciding whether and how to ask |
| [`agile-planning`](./plugins/swe-assistant/skills/agile-planning/SKILL.md) | Stories, estimates, spikes, sprint planning, appetite under a deadline |
| [`team-rituals`](./plugins/swe-assistant/skills/team-rituals/SKILL.md) | Standups, reviews and retros that change something |
| [`working-with-managers`](./plugins/swe-assistant/skills/working-with-managers/SKILL.md) | 1:1s, status updates, OKRs, self-reviews |

**Your own growth.** Usually called by name: `/swe-assistant:<skill>`.

| Skill | When |
|---|---|
| [`new-team-onboarding`](./plugins/swe-assistant/skills/new-team-onboarding/SKILL.md) | Starting at a new company or team |
| [`ramp-up-playbook`](./plugins/swe-assistant/skills/ramp-up-playbook/SKILL.md) | Past the first weeks, not yet fully productive |
| [`contributor-playbook`](./plugins/swe-assistant/skills/contributor-playbook/SKILL.md) | Owning your first features end to end |
| [`owner-playbook`](./plugins/swe-assistant/skills/owner-playbook/SKILL.md) | Driving projects and thinking about the system |
| [`growth-self-check`](./plugins/swe-assistant/skills/growth-self-check/SKILL.md) | Before a review or a 1:1: am I actually growing? |
| [`growth-obstacles`](./plugins/swe-assistant/skills/growth-obstacles/SKILL.md) | Impostor feelings, or confidence running ahead of the evidence |
| [`learning-toolkit`](./plugins/swe-assistant/skills/learning-toolkit/SKILL.md) | Deliberately learning a codebase, tool or domain |

## What it's built on

Every skill names the sources it draws on, and paraphrases rather than reproduces them. The backbone is Riccomini & Ryaboy's *The Missing Readme* (2021). Major contributors include Feathers on legacy code, Ousterhout and Hickey on complexity, Kleppmann on schema evolution, McKinley on boring technology, and Pereyra's *Universal Principles of UX* for the interface skills. Where that book cites research, the research was checked first. The full source tracker, showing what has been read and where it was folded in, is [`research/READING-LIST.md`](./research/READING-LIST.md).

Six principles govern every skill ([`docs/METHODOLOGY.md`](./docs/METHODOLOGY.md)):

1. **Prompt the thinking, don't replace it.**
2. **Trigger on situations, not topics.**
3. **Synthesize sources; don't enshrine any one of them.**
4. **Cite what shaped the skill.**
5. **Paraphrase, don't reproduce.**
6. **Preserve productive disagreement.** Where good engineers genuinely disagree, the skill carries both positions and the condition that decides between them.

**Honest limits.** There is no empirical evidence yet that these skills improve outcomes, and the skill set is one author's reading. [`docs/LIMITATIONS.md`](./docs/LIMITATIONS.md) lists what isn't established. The plugin's own usage is measured, misses are logged in [`research/MISFIRE-LOG.md`](./research/MISFIRE-LOG.md), and the [changelog](./CHANGELOG.md) records what that evidence changed.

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

## For educators and researchers

The project is also a **method** for packaging engineering practice as situation-triggered AI coaching, with this plugin as one worked example. Fork it, disagree with it, and build your own from your own sources.

- [`docs/METHODOLOGY.md`](./docs/METHODOLOGY.md): the construction method, specified so others can apply it
- [`docs/THEORETICAL-FOUNDATIONS.md`](./docs/THEORETICAL-FOUNDATIONS.md): competence stages, deliberate practice, scaffolding, cognitive load
- [`docs/FOR-EDUCATORS.md`](./docs/FOR-EDUCATORS.md): course integrations, assignments, discussion prompts
- [`docs/OBJECTIVES.md`](./docs/OBJECTIVES.md) and [`docs/JOURNEY.md`](./docs/JOURNEY.md): the four-pillar competence model and the five-stage career map the skills are tagged against

## Repository layout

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

## Contributing

Issues and pull requests are welcome: new skills for uncovered situations, sources folded into existing skills, and especially **reports of a skill that should have fired and didn't, or fired when it shouldn't have**. See [`CONTRIBUTING.md`](./CONTRIBUTING.md).

## Cite

Machine-readable citation: [`CITATION.cff`](./CITATION.cff), which GitHub shows as *Cite this repository*. Each release is archived on Zenodo, and the DOI above always resolves to the latest.

> Merrien, T. (2026). *SWE Assistant* [Software]. Zenodo. https://doi.org/10.5281/zenodo.21982920

For attribution in derived works: *Based on SWE Assistant by T. Merrien (CC BY 4.0). https://github.com/tmerrien/swe-assistant*

## License

[CC BY 4.0](./LICENSE). Share and adapt for any purpose, including commercial use, with attribution. **The project name artwork (banners, social preview, `assets/brand/`) is excluded:** it stays © Tanguy Merrien and may set the name in third-party fonts that aren't licensed for reuse. See [`LICENSE`](./LICENSE). The ideas paraphrased in the skills remain the intellectual property of their authors and are credited inline; forks must keep those attributions.

Maintained by Tanguy Merrien (`tmerrien@outlook.com`).
