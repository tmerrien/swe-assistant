# Hooks

Claude Code hooks that ship **as part of the plugin**. `hooks.json` is auto-loaded when the plugin is installed. You don't edit `settings.json` or run a separate install step.

The 50 skills work without these hooks. What the hooks add is a standing rule for *when* Claude should reach for a skill, and the evidence to tell whether that rule is working.

| File | Event | What it does |
|---|---|---|
| `../scripts/swe-session-start.py` | `SessionStart` (every source, including after compaction) | Gives Claude the protocol, and logs the session start |
| `../scripts/swe-skill-router.py` | `UserPromptSubmit` | Delivers the protocol to long-running sessions. When the user names swe-assistant in a message, tells Claude to invoke the fitting skill before answering. Runs the old keyword matcher in **shadow mode** (logs, injects nothing) |
| `../scripts/swe-skill-invocations.py` | `PostToolUse` (matcher `Skill`) | Records which skill was actually invoked |

## The protocol

Once per session, Claude is told which **situations** call for a swe-assistant skill:

- committing to a design, schema, API or contract, release or rollout, interface, or a plan that affects other people;
- you weighing options or voicing doubt;
- a request to review a plan or design.

It's also told when *not* to: routine execution such as applying an agreed change, running commands, or answering a factual question. Claude uses at most one skill per decision and says in one clause which one and why. The full text lives in `swe-session-start.py`.

A single continuous session only sees `SessionStart` on resume or compaction. So the prompt hook also delivers the protocol on the first prompt of any session that never received it, and again every 50 prompts. That keeps it near the recent end of a very long context.

### Why a protocol and not a router

Until 0.3.0, a regex router matched each prompt against keyword patterns and injected "consider skill X". The December 2026 review measured it on four months of real use:

- It fired on **37%** of prompts. A suggested skill was used **1.5%** of the time.
- Most prompts carry no topic at all ("yes", "do both"). The moments this plugin is for are marked by *situation* (a decision, doubt, a review), not vocabulary.
- An offline evaluation on 120 hand-labelled prompts found BM25, TF-IDF and embedding matching **no better than regex**.

The model, unlike a hook, sees the whole conversation. Published controlled tests of a session-start protocol raised skill firing on indirectly phrased requests from 15% to 62%. The design history is in [`CHANGELOG.md`](../../../CHANGELOG.md) and [`research/MISFIRE-LOG.md`](../../../research/MISFIRE-LOG.md).

`SWE_ASSISTANT_ROUTER=suggest` restores the old injection, for comparison only.

### How skill selection actually works

Claude Code puts a **listing** of every installed skill's name and description in context, and the model decides whether to call the Skill tool. There is no separate semantic matcher. The listing has a budget of 1% of the context window. When it overflows, the descriptions of the **least-invoked** skills are dropped first, which can keep an unused skill unused. With many plugins installed, check `/doctor`, `/context` and `/skill-doctor`, and raise `skillListingBudgetFraction` if swe-assistant descriptions are being cut.

## Event capture

Every hook appends one JSON line per event to `~/.claude/swe-assistant/events-<host>.jsonl`, one file per machine:

| Event | Written by | Records |
|---|---|---|
| `session_start` | session-start hook | the session and how it started (`startup`, `resume`, `compact`…) |
| `protocol_refresh` | prompt hook | a mid-session delivery of the protocol |
| `route` | prompt hook | what the shadow matcher *would* have suggested, whether it was in shadow mode, and `named: true` when the user named the plugin |
| `invoke` | `PostToolUse` hook | every Skill call, from any plugin; subagent calls carry `agent_id` |

`scripts/misfire-report.py` in the repository root turns these into triage candidates: skills invoked, skills never invoked, and the shadow matcher's view for comparison. It finds candidates; diagnosis goes in `research/MISFIRE-LOG.md` by hand.

**Override the directory** with `SWE_ASSISTANT_LOG_DIR`. To triage several machines together, point them all at one synced folder. Each still writes its own file, so the sync client never merges concurrent appends.

### Prompt text is opt-in

Skill names, counts and timestamps are always recorded. **Your prompt text is not**, unless you set `SWE_ASSISTANT_LOG_PROMPTS=1`. Set it under `env` in `~/.claude/settings.json`, not in your shell profile, because the hooks run in Claude Code's environment.

### Failure behaviour

Every script exits 0 unconditionally and swallows every error. A hook that breaks a prompt, a tool call or a session start is worse than no hook, and a gap in the log is the cheaper failure. Because the scripts always exit 0, the `py -3 … || python3 … || python …` chain in `hooks.json` never runs a script twice. It moves on only when an interpreter is missing.

## Requirements

Python 3, on `PATH` as `py`, `python3` or `python`. No third-party dependencies. Without it, the skills still work; you lose the protocol and the logs.

**Two Windows failure modes, both observed:**

1. **Store alias stubs.** `python` and `python3` in `%LOCALAPPDATA%\Microsoft\WindowsApps` are Microsoft Store shortcuts, not interpreters. They print an install advert and exit 49. If the stubs are the only thing on `PATH`, every link in the chain fails. Disable them under **Settings → Apps → Advanced app settings → App execution aliases**.
2. **A stale inherited `PATH`.** Installing Python updates the registry `PATH`, but a running process keeps the environment it started with, and relaunching Claude Code from the same Explorer session inherits the stale copy. A terminal finds Python while the hook can't. Sign out and back in.

Confirm capture is actually running with:

```
./scripts/misfire-report.py --verify
```

## Maintaining the shadow matcher

The patterns in `swe-skill-router.py` no longer drive behaviour. They're kept so the report can compare what a keyword matcher would have suggested against what Claude actually invoked. If you edit them, two bugs recur: a trailing `\b` after a word stem (`compat\b` fails on "compatible"; use `compat\w*`), and rigid adjacency in multi-word patterns (allow a bounded gap such as `.{0,30}?`). Test every pattern against a sentence you didn't write it from.
