# Contributing to SWE Assistant

Thank you for considering contributing. This document describes how to propose new skills, refine existing ones, fold sources from the reading list, and translate the content.

## Scope of Contributions

Contributions of greatest value:

1. **New skills** for recurring engineering situations not yet covered.
2. **Source integration** — reading items from [`READING-LIST.md`](./research/READING-LIST.md), folding the insights into the relevant skills, and updating the status accordingly.
3. **Trigger-description refinements** based on real-world use of the plugin — cases where a skill should have activated and did not, or activated when it should not have.
4. **Translation** of skills into other languages.
5. **Bug fixes** in skill bodies (broken links, factual errors, outdated references).

Out of scope for this repository:

- Skills unrelated to software engineering practice (this is a focused project).
- AI-generated skill bodies without human review and source attribution.
- Promotional content for specific products, vendors, or services.

## Skill Design Principles

All new skills must adhere to the six principles stated in the main [`README.md`](./README.md):

1. **Prompt the thinking, do not replace it.**
2. **Trigger on situations, not on topics.**
3. **Synthesize sources, do not enshrine them.**
4. **Cite the literature that shaped the skill.**
5. **Paraphrase, do not reproduce.**

A skill that does not follow these principles will not be merged.

## Skill File Format

Each skill lives in `plugins/swe-assistant/skills/<skill-name>/SKILL.md`. The required structure:

```markdown
---
name: skill-name-in-kebab-case
description: One paragraph (see length guidance below) describing when this skill
  should trigger — specific situations, example phrases the user might use,
  and explicit do-not-trigger cases.
---

# skill-name

## Source

[Citations to the works that inform this skill — books, articles, talks,
or "common practice with attribution".]

## Pillars this skill strengthens

[Which of the four pillars from `OBJECTIVES.md` this skill primarily and
secondarily strengthens.]

## What this skill is for

[Brief description of the situation the skill addresses.]

## The core mindset (lead with this)

[The single most important framing the skill should establish before
giving any tactics.]

## How to run

[Step-by-step coaching protocol: Step 1 — Frame; Step 2 — Diagnose; ...]

## Output style

[Tone, formatting, length guidance for skill activations.]

## When NOT to use this skill

[Explicit out-of-scope cases, with routes to other skills where
appropriate.]
```

### Description length

**200 characters per description, 10,000 for all of them together.** `scripts/check-descriptions.py` enforces both, and CI runs it on every pull request.

The limit comes from measurement, not taste. Claude Code shows Claude a listing of every installed skill with its description, capped at a share of the context window (1% by default). When the listing is over the cap, the least-used skills lose their description and arrive as a bare name, which Claude rarely chooses on its own. On 2026-12-14 the cap measured about 30,000 characters on a working Mac, and this plugin's 50 descriptions totalled about 36,000: 40 of 50 skills reached Claude as a name only. At about 150 characters each, the whole plugin takes about a quarter of the default listing and leaves room for the user's other plugins.

If a skill can't be described in 200 characters, its scope is probably too broad.

### Description guidelines

The `description` field is how Claude decides to use a skill. It reads the listing every turn, so the description has one job: let Claude recognise the moment.

- **Lead with the moment**: "Use when…", "Use before…", "Use during…". Write it so it also covers Claude deciding on the user's behalf, not only the user asking.
- **Name the concrete situations**, not the topic ("adding a column, backfill, renaming a column", not "databases").
- **At most one "not for" clause**, and only for the nearest neighbour that would otherwise win. Full routing belongs in the body's *When NOT to use this skill* section, which Claude reads once the skill is loaded.
- **No `: ` inside the text.** The front matter is unquoted YAML.
- Avoid generic language ("helps with code"). Specificity is what makes the match.

Verify a new description by drafting 5–10 realistic prompts and checking that it would be chosen for the matching ones and not for the others.

## Source Attribution

Every claim, framework, or technique in a skill body must trace to a cited source. Acceptable sources:

- Books and articles, cited inline with author, title, and (where relevant) year.
- Widely-attested industry practice, labeled as such (*"informed by common SRE practice"*).
- The contributor's own experience, labeled as such.

Unattributed paraphrasing of book content is unacceptable. If you read something that changes how a skill should work, fold the insight into the skill body **and** add the source to the skill's `## Source` section **and** update the entry in [`READING-LIST.md`](./research/READING-LIST.md) to status **Folded**.

## Submission Process

1. **For new skills:** open a GitHub issue first with the proposed skill name, the situation it addresses, and the source(s) that inform it. This gives space for discussion before significant writing effort.
2. **For refinements and folds:** open a pull request directly. Reference the source materials in the PR description.
3. **PR contents:** the SKILL.md (or other file change), an updated skills table row in the main `README.md` if relevant, and an updated entry in `READING-LIST.md` if a source was folded.
4. **Review:** the maintainer (or designated reviewers) will check that the contribution adheres to the design principles, that sources are properly attributed, and that the trigger description is sound. Expect at least one round of revision on substantive contributions.
5. **License:** by submitting a contribution, you agree that it will be licensed under CC BY 4.0, in line with the rest of the repository.

## Local Development

### Setting up on a new machine

Everything this repository needs is tracked in it, with three exceptions that cannot be — they are machine state, not project state.

1. **Git author identity.** Git deliberately refuses to let a repository set this, so it never travels with a clone. Without it the first commit fails with *"Author identity unknown."*

   ```bash
   git config user.name "Your Name" && git config user.email "you@example.com"
   ```

2. **Python 3**, for the hooks and the maintenance scripts. It must be a real interpreter on `PATH` as `py`, `python3`, or `python`. **On Windows, `python` and `python3` are frequently Microsoft Store alias stubs** that print an install advert and exit 49 — a real install is needed, and after installing it you must sign out and back in, because a relaunched app inherits the environment of the process that started it rather than the updated `PATH`.

3. **The plugin install itself**, if you want to exercise the skills rather than only edit them — `/plugin marketplace add tmerrien/swe-assistant`, then install, then use the sync script below for local edits.

Confirm the first two took:

```bash
python scripts/bump-version.py --show && python scripts/misfire-report.py --verify
```

The routing event log at `~/.claude/swe-assistant/` is also machine-local, and deliberately so — it is your own prompt-routing data. It does not travel between machines, so misfire evidence gathered on one machine is not visible on another.

### Iterating on a skill

Skills are normally installed from GitHub, which means an edit to a `SKILL.md` in your working copy has no effect on your running Claude until it is committed, pushed, and the marketplace is updated. That round-trip is fine for occasional changes and is the more faithful test — what loads is what users actually get.

When iterating on a skill's content or trigger description, that round-trip gets in the way. Two supported options:

**Claude Code CLI** — the documented approach. Loads live from the filesystem and shadows the installed plugin for that session:

```bash
claude --plugin-dir /path/to/swe-assistant/plugins/swe-assistant
```

Then `/reload-plugins` inside the session picks up further edits without restarting.

**Claude desktop** — the `--plugin-dir` flag is not available. Use the sync script instead, which copies the local plugin into Claude's plugin cache:

```bash
./scripts/sync-to-claude.sh
```

Then run `/reload-plugins` in Claude. The script mirrors `skills/`, `hooks/`, and `scripts/` exactly (including deletions), warns if the repository has uncommitted or unpushed changes — so you know when the loaded skills differ from the published ones — and writes a real directory rather than a symlink, so a later `/plugin marketplace update` simply restores the published version instead of breaking in a way that is hard to diagnose. It also flags a pre-plugin router left in `~/.claude/hooks`, which would now double-fire.

It falls back to `cp` when `rsync` is unavailable, which is the default state of Git Bash on Windows.

Re-run the script after every edit; it is not a live mount.

## Style Conventions

- Skill file and folder names: kebab-case, lowercase, hyphens only.
- Markdown: standard CommonMark, with no skill-internal HTML.
- Citations: prefer inline citations in the skill body, plus a consolidated `## Source` section at the top.
- Voice: instructive and coaching-oriented, in the second person ("you") when addressing the user, in the third person when describing the skill's design rationale.
- Avoid jargon without definition. If a term is used (OKR, SRE, RFC), define it on first use or link to its definition.

## Code of Conduct

This project follows the [Contributor Covenant](https://www.contributor-covenant.org/) version 2.1. By contributing, you agree to abide by its terms. See [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md).

## Contact

For questions about contributing, open an issue on the GitHub repository or contact the maintainer at `tmerrien@outlook.com`.
