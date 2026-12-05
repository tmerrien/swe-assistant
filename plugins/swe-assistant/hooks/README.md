# Hooks

Claude Code hooks that ship **as part of the plugin**. `hooks.json` is auto-loaded when the plugin is installed — no `settings.json` editing, no separate install step.

All three hooks are optional in the sense that matters: the 50 skills work without them. What they add is a standing protocol for *when* to reach for a skill, and the evidence to tell whether it works.

| File | Event | What it does |
|---|---|---|
| `../scripts/swe-session-start.py` | `SessionStart` (all sources, including after compaction) | Gives Claude one protocol for when to use a skill, and logs the session start |
| `../scripts/swe-skill-router.py` | `UserPromptSubmit` | **Shadow mode since 0.3.0:** matches and logs, injects no suggestions. Also delivers the protocol to long-running sessions: on the first prompt of a session that never received it, and every 50 prompts after |
| `../scripts/swe-skill-invocations.py` | `PostToolUse` (matcher `Skill`) | Records which skill was actually invoked |

All write to `~/.claude/swe-assistant/events-<host>.jsonl`, one file per machine. Override the directory with `SWE_ASSISTANT_LOG_DIR`. To triage several machines together, point every machine at the same synced folder (OneDrive, iCloud): each still writes its own file, so the sync client never has to merge concurrent appends, and `misfire-report.py` reads every `events*.jsonl` in the directory, including the pre-0.2.6 `events.jsonl`.

Invoke events made inside a subagent carry `agent_id` and `agent_type`. They share the parent's `session_id`, so the report drops them from routing windows; otherwise they read as false under-fires.

## `swe-skill-router.py`

A `UserPromptSubmit` hook that pattern-matches the user's prompt against every skill in this repository and injects the names of the ones that plausibly apply.

> **0.3.0: the router no longer suggests anything.** The December 2026 review measured it on four months of real use. It fired on 37% of prompts, and a suggested skill was used 1.5% of the time. Most prompts carry no topic ("yes", "do both"), and the moments this plugin exists for are marked by *situation* (a decision, doubt, a review), not vocabulary. An offline evaluation on 120 hand-labelled prompts found BM25, TF-IDF and embedding matching no better than regex. Skill choice now rests on Claude Code's native skill listing plus the session-start protocol, which sees the whole conversation. The router still runs in **shadow mode** so the misfire loop keeps its evidence; set `SWE_ASSISTANT_ROUTER=suggest` to restore injection for comparison. The sections below describe the original design and are kept for the record.
>
> **Correction.** Earlier versions of this README and of `docs/METHODOLOGY.md` said the runtime performs a *semantic match* against skill descriptions. It doesn't. Claude Code puts a listing of skill names and descriptions in context, and the model decides whether to call the Skill tool. The listing has a budget of 1% of the context window; when it overflows, descriptions of the **least-invoked** skills are dropped first, which can keep an unused skill unused. Check it with `/doctor`, `/context` and `/skill-doctor`.

### What problem it solves

Skills in this plugin are triggered by the runtime's semantic match against each skill's `description` field. That match is good but not exhaustive — it can miss situations that are described obliquely, and it competes for attention with everything else in the context.

The router is a **cheap regex floor** underneath that semantic match. It does not decide anything; it surfaces candidate skill names so they are visible at the moment the user's situation arises.

### Design stance: it is tuned to over-fire

This is deliberate, and it is the opposite of how most routers are tuned.

A skill that fires when it shouldn't costs one visible false positive, which the user can see and correct. A skill that *silently* fails to fire costs the user the help they needed, and produces **no signal at all** that anything went wrong. The asymmetry favours over-firing, so the patterns are broad and the injected text tells the model to skip a suggestion in one clause if it plainly does not fit.

### Context echoes are suppressed

When a prompt has no topic of its own ("yes", "do both"), the router falls back to the last few human turns. Before 0.2.6, a skill matched once was re-suggested on every continuation after it: one match became five. The fallback now skips any skill already suggested in the same session, read back from this machine's event log, and records the skipped names as `echo_suppressed` on the route event. A fresh mention in the prompt itself is never suppressed.

Treat the router's output as **a floor, not a ceiling.** If a skill applies and the router did not name it, it should still be invoked.

### Pattern maintenance — the two bugs that keep recurring

Both have been introduced and fixed more than once. Check for them when adding patterns:

1. **Trailing `\b` after a stem.** `backward.?compat\b` fails on *"backward compatible"*, because `\b` cannot match between `t` and `i`. Use `compat\w*` instead of `compat\b` whenever the pattern ends on a word stem.

2. **Rigid adjacency in multi-word patterns.** `everything\s+looks\s+important` fails on *"everything on this dashboard looks equally important"*. Real prompts put words in the middle. Use a bounded gap — `everything.{0,30}?\b(looks|is)\s+important` — and allow both orderings when either reads naturally.

**Always test a new pattern against a sentence you did not write it from.** Both bugs above survived review because they were tested against their own source phrasing.

## Event capture

The design stance above has a gap it cannot close on its own: the router says what it *thinks* applies, and nothing recorded what actually happened next. A silent non-fire produced "no signal at all" — which is exactly why misfires only got written down when someone remembered to write them down.

The two hooks close that. The router logs every prompt it routed, **including the ones it matched nothing on**; the `PostToolUse` hook logs every skill invocation. Within a session, one routing decision plus the skills invoked before the next routing decision is a window, and disagreement inside that window is a misfire candidate:

- **invoked but not suggested** → the router missed it (under-fire). Previously invisible; now the highest-signal row in the report.
- **suggested but nothing used** → possible over-fire. Noisy by design, since most prompts legitimately need no skill.

Read the candidates with `scripts/misfire-report.py` in the repository root. That tool finds candidates; it does not diagnose them — diagnosis still goes in `MISFIRE-LOG.md` by hand, because the useful part of an entry is the root cause, and no hook produces that.

### Prompt text is opt-in

Skill names, counts, and timestamps are always recorded. The **user's prompt text is not**, unless `SWE_ASSISTANT_LOG_PROMPTS=1` is set. An installed plugin should not write someone's words to disk uninvited; the maintainer opts in on their own machine, where diagnosing a bad pattern needs the actual sentence.

### Failure behaviour

Both scripts exit 0 unconditionally and swallow every logging error. A hook that breaks a prompt or a tool call is worse than no hook, and a gap in the log is the cheaper failure.

That safety has one consequence worth knowing: because the scripts always exit 0, the `python3 … || python …` fallback in `hooks.json` never runs the script twice. The fallback fires only when the interpreter itself is missing.

### Requirements

Python 3, on `PATH` as `py`, `python3`, or `python` — the command tries all three in that order. No third-party dependencies.

If none resolves, the skills continue to work; you lose only the session-start protocol and the logs.

**Two Windows failure modes, both observed:**

1. **Store alias stubs.** `python` and `python3` in `%LOCALAPPDATA%\Microsoft\WindowsApps` are Microsoft Store shortcuts, not interpreters. They print an install advert and exit 49. The `||` chain treats that nonzero exit as a miss and moves on, which is why the chain exists — but if the stubs are the *only* thing on `PATH`, every link fails. Disable them under **Settings → Apps → Advanced app settings → App execution aliases**.

2. **A stale inherited `PATH`.** Installing Python updates the registry `PATH`, but a running process keeps the environment it was started with — and relaunching Claude Code from the same Explorer session inherits that same stale copy. The symptom is confusing: a terminal finds Python perfectly while the hook cannot, because they have different environments. Sign out and back in (or reboot) so the new `PATH` actually propagates.

The second one is the nastier of the two, because every check you can run *from a terminal* passes. Confirm capture is actually running with:

```
./scripts/misfire-report.py --verify
```

That check exists specifically to catch the two silent failures: the hook never running, and the `PostToolUse` matcher going stale if the `Skill` tool is ever renamed.
