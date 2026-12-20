# Hooks

Claude Code hooks that ship **as part of the plugin**. `hooks.json` is auto-loaded when the plugin is installed. You don't edit `settings.json` or run a separate install step.

The 50 skills work without these hooks. What the hooks add is the judgment at the moment it's needed, whether or not Claude opens a skill, and the evidence to tell whether that is working.

| File | Event | What it does |
|---|---|---|
| `../scripts/swe-session-start.py` | `SessionStart` (every source, including after compaction) | Puts the judgment card and its rule in context, and logs the session start |
| `../scripts/swe-skill-router.py` | `UserPromptSubmit` | Re-delivers the card in long-running sessions. When the user names swe-assistant in a message, tells Claude to invoke the fitting skill before answering. Runs the old keyword matcher in **shadow mode** (logs, injects nothing) |
| `../scripts/swe-action-triggers.py` | `PreToolUse` (matcher `Write\|Edit\|MultiEdit\|Bash`) | When Claude is about to act on a decision (write an ADR, open a PR, cut a release, run a migration), names the matching skill |
| `../scripts/swe-skill-invocations.py` | `PostToolUse` (matcher `Skill`) | Records which skill was actually invoked |
| `reviewer.optional.json` | `Stop` | **Not loaded by default.** An end-of-turn check you can opt into; see below |

## The card and the rule

[`../card.md`](../card.md) has one line for each of the 50 skills: the moment, the question a senior engineer would ask at it, and the skill that goes deeper. For example:

> Schema, migration or backfill: who else reads this data, and can each step roll back on its own? → evolvable-data

The session-start hook injects the whole card (about 7,000 characters) with a short rule: look at what you need first, apply the matching question before committing to a direction, and load the skill when there's a reasonable chance it applies. A skill loaded unnecessarily costs little; a missed one is what the plugin exists to prevent.

The card is there so the judgment doesn't depend on two things that kept failing:

- **Claude Code's skill listing.** It has a budget shared with every other plugin and connector. In real working sessions about half of this plugin's descriptions were crowded out even after they were cut to 200 characters. The card is hook context, not listing, so nothing crowds it out.
- **Claude choosing to open a skill.** With the question itself in context, the judgment can show up in the work even when no skill loads. The skill is the deeper layer, not the only one.

A single continuous session only sees `SessionStart` on resume or compaction. So the prompt hook also delivers the card on the first prompt of any session that never received it, and again every 50 prompts.

`SWE_ASSISTANT_MODE` selects what is injected: `card` (default), `rule` (the rule without the card), or `legacy` (the 0.3.0 to 0.4.0 protocol). It exists so [`scripts/eval`](../../../scripts/eval/) can compare them.

`scripts/check-card.py` fails CI if a skill has no line on the card, or if the injected text nears the 10,000 characters past which Claude Code hands Claude a preview and a file path.

## Action triggers

Some decisions never appear in what the user types. Claude makes them while it works: it writes the ADR, cuts the release, changes the schema. The tool call shows them. `swe-action-triggers.py` matches the file path or shell command against a short table and adds one line naming the skill:

| About to | Skill named |
|---|---|
| Write under `adr/`, `rfcs/`, `decisions/`, or a file named `ADR-…`/`RFC-…` | `design-doc` |
| Write a migration, `schema.prisma`, `schema.sql`, Firestore rules or indexes; run a migration command | `evolvable-data` |
| Write an OpenAPI or Swagger spec, or a `.proto` file | `evolvable-apis` |
| Write a `README`, quickstart or install guide | `first-run-experience` |
| Run `gh pr create` | `commit-and-pr-hygiene` |
| Tag a version, `gh release create`, publish a package, `eas submit` | `release-hygiene` |
| Run `eas update` | `progressive-rollout` |
| Deploy (`firebase`, `vercel`, `gcloud`, `kubectl apply`, `helm`, `terraform apply`…) | `deployment-discipline` |
| Add a new package with npm, pnpm, yarn, pip, poetry, cargo, go… | `dependency-management` |

It is narrow on purpose. Each row is a decision by construction, not a keyword that might be one. Installing what's already declared (`npm install`, `pip install -r …`) doesn't count.

It never blocks and never touches the permission flow; the tool call goes ahead, and Claude reads the line with the result. It speaks once per session per skill (again after a compaction), stays silent if that skill was already invoked, and never fires inside a subagent. `SWE_ASSISTANT_TRIGGERS=0` turns it off.

## The optional reviewer

`reviewer.optional.json` is a `Stop` hook of type `prompt`: when Claude finishes a turn, a small model reads the final message and, if it committed to a design, schema, API, release or interface decision without naming a swe-assistant skill, sends Claude back once to load one and check.

It is **off by default** because its false-alarm rate hasn't been measured, and a false alarm costs a turn. To try it, merge its `hooks` block into `~/.claude/settings.json`, or measure it first with `./scripts/eval/run.py --variants full,reviewer`.

### Why not a router

Until 0.3.0, a regex router matched each prompt against keyword patterns and injected "consider skill X". The December 2026 review measured it on four months of real use:

- It fired on **37%** of prompts. A suggested skill was used **1.5%** of the time.
- Most prompts carry no topic at all ("yes", "do both"). The moments this plugin is for are marked by *situation* (a decision, doubt, a review), not vocabulary.
- An offline evaluation on 120 hand-labelled prompts found BM25, TF-IDF and embedding matching **no better than regex**.

0.3.0 replaced it with a restrictive protocol ("skills apply at decision points, not on execution turns"), which produced 1 invocation in 660 prompts. The design history and the outside evidence behind the card are in [`research/MISFIRE-LOG.md`](../../../research/MISFIRE-LOG.md) (2026-12-20) and [`CHANGELOG.md`](../../../CHANGELOG.md).

`SWE_ASSISTANT_ROUTER=suggest` restores the old injection, for comparison only.

### How skill selection actually works

Claude Code puts a **listing** of every installed skill's name and description in context, and the model decides whether to call the Skill tool. There is no separate semantic matcher. The listing has a budget of 1% of the context window. When it overflows, the descriptions of the **least-invoked** skills are dropped first, which can keep an unused skill unused. With many plugins installed, check `/doctor`, `/context` and `/skill-doctor`, and raise `skillListingBudgetFraction` if swe-assistant descriptions are being cut. The card above is what keeps the plugin working when they are.

## Event capture

Every hook appends one JSON line per event to `~/.claude/swe-assistant/events-<host>.jsonl`, one file per machine:

| Event | Written by | Records |
|---|---|---|
| `session_start` | session-start hook | the session, how it started (`startup`, `resume`, `compact`…) and the `mode` injected |
| `protocol_refresh` | prompt hook | a mid-session delivery of the card |
| `route` | prompt hook | what the shadow matcher *would* have suggested, whether it was in shadow mode, and `named: true` when the user named the plugin |
| `trigger` | action-trigger hook | an action trigger that spoke, and the skill it named |
| `invoke` | `PostToolUse` hook | every Skill call, from any plugin; subagent calls carry `agent_id` |

`scripts/misfire-report.py` in the repository root turns these into triage candidates: skills invoked, skills never invoked, and the shadow matcher's view for comparison. It finds candidates; diagnosis goes in `research/MISFIRE-LOG.md` by hand.

**Override the directory** with `SWE_ASSISTANT_LOG_DIR`. To triage several machines together, point them all at one synced folder. Each still writes its own file, so the sync client never merges concurrent appends.

### Prompt text is opt-in

Skill names, counts and timestamps are always recorded. **Your prompt text is not**, unless you set `SWE_ASSISTANT_LOG_PROMPTS=1`. Set it under `env` in `~/.claude/settings.json`, not in your shell profile, because the hooks run in Claude Code's environment.

### Failure behaviour

Every script exits 0 unconditionally and swallows every error. A hook that breaks a prompt, a tool call or a session start is worse than no hook, and a gap in the log is the cheaper failure. Because the scripts always exit 0, the `py -3 … || python3 … || python …` chain in `hooks.json` never runs a script twice. It moves on only when an interpreter is missing.

## Requirements

Python 3, on `PATH` as `py`, `python3` or `python`. No third-party dependencies. Without it, the skills still work; you lose the card, the action triggers and the logs.

**Two Windows failure modes, both observed:**

1. **Store alias stubs.** `python` and `python3` in `%LOCALAPPDATA%\Microsoft\WindowsApps` are Microsoft Store shortcuts, not interpreters. They print an install advert and exit 49. If the stubs are the only thing on `PATH`, every link in the chain fails. Disable them under **Settings → Apps → Advanced app settings → App execution aliases**.
2. **A stale inherited `PATH`.** Installing Python updates the registry `PATH`, but a running process keeps the environment it started with, and relaunching Claude Code from the same Explorer session inherits the stale copy. A terminal finds Python while the hook can't. Sign out and back in.

## Measuring a change

[`scripts/eval/run.py`](../../../scripts/eval/run.py) replays a fixed set of prompts through `claude -p` under each mode and reports, per variant, how often an expected skill loaded, how often the wrong one did, false alarms on prompts that need none, and whether the answer shows the judgment at all. Run it before believing that a wording change helped. `scripts/eval/cases-from-log.py` builds a private case file from your own logged prompts.

Confirm capture is actually running with:

```
./scripts/misfire-report.py --verify
```

## Maintaining the shadow matcher

The patterns in `swe-skill-router.py` no longer drive behaviour. They're kept so the report can compare what a keyword matcher would have suggested against what Claude actually invoked. If you edit them, two bugs recur: a trailing `\b` after a word stem (`compat\b` fails on "compatible"; use `compat\w*`), and rigid adjacency in multi-word patterns (allow a bounded gap such as `.{0,30}?`). Test every pattern against a sentence you didn't write it from.
