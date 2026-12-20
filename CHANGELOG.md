# Changelog

Notable changes to the `swe-assistant` plugin. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

**Not every released version appears below, and that is deliberate.** Releases
are cut automatically — any push touching `plugins/swe-assistant/` bumps and
tags itself — so versions are produced faster than prose is worth writing. A
description tweak does not merit a paragraph, and inventing one for every patch
is how a changelog turns into a commit log nobody reads.

Entries here cover releases worth describing. **The complete record is the tags
and the git history**, which are exhaustive by construction; this file is the
edited version. If a version is missing below, `git log v0.2.0..v0.2.1` is the
authoritative answer to what changed in it.

## Versioning rules for this repository

The `version` field in `plugins/swe-assistant/.claude-plugin/plugin.json` is not
decoration. Claude Code resolves a plugin's version from the first of
`plugin.json` → the marketplace entry → the git commit SHA, and uses the result
as the cache key that decides whether an update is available. **If the version
does not move, installed users receive nothing**, however many commits land.

**This is enforced rather than remembered**, because remembering is what failed
the first time. [`.github/workflows/release.yml`](.github/workflows/release.yml)
runs on any push touching `plugins/swe-assistant/`, calls
[`scripts/bump-version.py`](./scripts/bump-version.py) to move all three version
fields together, then commits and tags. Reading notes, `docs/`, `READING-LIST.md`,
and `MISFIRE-LOG.md` sit outside that path and never cut a release.

- **Patch** — the default. Skill content revised, router patterns tuned, docs
  corrected.
- **Minor** — skills added, or the plugin gains a component or a requirement.
  Opt in with `[minor]` in the commit message.
- **Major** — a skill removed or renamed, which breaks `/<skill-name>`, the
  router's `PATTERNS` keys, and anyone's habits. Opt in with `[major]`.

Major and minor stay manual because only the author knows whether a rename
happened; patch is safe to assume. `./scripts/bump-version.py --check` fails
when a committed plugin change has no bump behind it — note it compares against
the last tag, so uncommitted work is invisible to it.

Three files carry a version, and they mean different things:

| File | Meaning | When it moves |
|---|---|---|
| `plugins/swe-assistant/.claude-plugin/plugin.json` | What ships. The update gate. | Every plugin change, per the rules above |
| `.claude-plugin/marketplace.json` | The catalog's own version | When the catalog changes. Kept aligned here because this marketplace hosts one plugin and divergence would only confuse |
| `CITATION.cff` | The citable release | At each tagged release, with `date-released` |

---

## [0.5.0] — 2026-12-20

The judgment no longer depends on Claude choosing to open a skill.

- **Judgment card.** `card.md` has one line per skill: the moment, the question to ask at it, and the skill that goes deeper. The session-start hook injects it (about 7,000 characters) at start, after compaction, and every 50 prompts. It is hook context, so other plugins cannot crowd it out of the skill listing.
- **Permissive rule.** Replaces the 0.3.0 protocol, which told Claude skills apply "at decision points, not on execution turns" and produced 1 invocation in 660 prompts.
- **Action triggers.** A `PreToolUse` hook names the matching skill when Claude writes an ADR, a migration or an API spec, opens a PR, cuts a release, deploys, or adds a dependency. It never blocks.
- **Optional end-of-turn reviewer**, off by default until its false-alarm rate is measured.
- **`scripts/eval`**: replays test prompts through `claude -p` under each mode and scores hits, wrong picks, false alarms and whether the judgment shows in the answer.

Why, and the outside evidence: `research/MISFIRE-LOG.md`, 2026-12-20. Not yet measured on this plugin; run `scripts/eval/run.py` before trusting it.

## [0.4.0] — 2026-12-14

All 50 descriptions cut to at most 200 characters (36,048 → 7,392 in total) so they fit Claude Code's skill listing; naming the plugin in a message now always triggers a skill. Usage rose from 0.15 to 0.70 invocations per 100 prompts.

## [0.3.2] — 2026-12-05

**Documentation redesign, aimed at people who'd use the plugin rather than people evaluating it.**

- **README rewritten** around a first-time user: what it does in two sentences and an example, install, **turn on auto-update** (third-party marketplaces don't auto-update by default, which kept one maintainer machine on 0.2.4 for three months), three prompts to try, how it works, and the 50 skills grouped by the moment they're for rather than by competence pillar. The methodology and academic positioning moved down and out to `docs/`. Fixes four skill-table rows that rendered as stray text, two skills filed under the wrong pillar, and a citation pinned to 0.1.0.
- **Files reorganised.** `OBJECTIVES.md` and `JOURNEY.md` join `docs/` (they're the framework). `READING-LIST.md`, `MISFIRE-LOG.md` and `notes/` move to `research/` (they're working material). Every link was recomputed; the link check reports none broken.
- **Hooks README rewritten** around the session protocol. The router design history is condensed to its rationale.
- **Plugin and marketplace descriptions** now say what the plugin does at decision points, with keywords people search for (`claude-code`, `agent-skills`, `engineering-judgment`) in place of `junior-engineer`.
- **`misfire-report.py`** gains a usage-by-month table, invocations per 100 prompts. That's the stage-1 gate metric. The baseline from the maintainer's August–December log is about 2.5 in August–September, falling to 0.3 in October–November.
- `docs/LIMITATIONS.md` §12 records the December usage evidence on skill count and corrects the semantic-match claim. `research/MISFIRE-LOG.md` marks its router-era entries as historical.

## [0.3.0] — 2026-12-05

**Skill selection moves from keyword routing to a session-start protocol.** Stage 1 of the plan from the December usage review.

- **New `SessionStart` hook** (`swe-session-start.py`). Once per session, and again after compaction, it tells Claude which *situations* call for a swe-assistant skill: committing to a design, schema, API, release, interface or team-affecting plan; the user weighing options or voicing doubt; a request to review. It also says when not to: routine execution. Published controlled tests of this pattern raised skill firing on indirect requests from 15% to 62%.
- **Long-running sessions get the protocol too.** A continuous session only sees `SessionStart` on resume or compaction, so the prompt hook delivers the protocol on the first prompt of any session that never received it (including one already open when the plugin updates), and again every 50 prompts. No new session needed.
- **The keyword router runs in shadow mode.** It still matches and logs, but injects nothing. Over Aug–Dec 2026 it fired on 37% of prompts, and a suggested skill was used 1.5% of the time. An offline evaluation found BM25, TF-IDF and embeddings no better. `SWE_ASSISTANT_ROUTER=suggest` restores injection for comparison.
- **More app-injected text is stripped before matching:** shell blocks, artifact comment context, agent messages. 13% of logged "prompts" were these.
- **Correction:** `docs/METHODOLOGY.md` §2 and the hooks README described a runtime "semantic match". Claude Code actually gives the model a budgeted listing of skill descriptions, and drops the least-used ones first when it overflows.

**Gate for stage 2:** two weeks of use, then compare invocations per substantive prompt against the August–December baseline and review 20 invocations for usefulness.

## [0.2.6] — 2026-11-08

Three changes to the hooks, all from the November misfire triage. No skill content changed.

- **Context echoes are suppressed.** On a bare continuation, the router no longer re-suggests a skill it already suggested this session. One `README` mention had been surfacing `first-run-experience` on four following turns. Skipped names are logged as `echo_suppressed`. Two log entries support it: the 2026-11-08 `first-run-experience` entry, and the `design-doc` half of the "yes go ahead with the messages" window in that day's triage notes.
- **Subagent invocations are attributed.** Invoke events carry `agent_id`/`agent_type` when a subagent made the call, and `misfire-report.py` excludes them from routing windows. They were producing false under-fires.
- **One log file per machine.** Events go to `events-<host>.jsonl`, so `SWE_ASSISTANT_LOG_DIR` can point at a synced folder shared by several machines. The report reads every `events*.jsonl`, including the old `events.jsonl`, so existing history carries over.

## [0.2.0] — 2026-08-17

The plugin gains its own hooks, and an optional dependency on Python 3.

**If you were on 0.1.0, this is the first update you have ever received.**
`plugin.json` sat at `0.1.0` from the first commit to this release, so the
version never moved and no update was ever offered. Everything added across that
period arrives now, including roughly a dozen skills beyond the original set and
a router fix that had made `design-doc` unroutable for most phrasings.

### Added

- The skill router ships **inside the plugin**, registered in
  `hooks/hooks.json` and auto-loaded on install. No `settings.json` entry and no
  manual copy into `~/.claude/hooks` — both previously required.
- **Routing event capture.** The router records every prompt it routes,
  including ones it matched nothing on, and a `PostToolUse` hook records which
  skill actually ran. Disagreement between the two is a misfire candidate.
  Events land in `~/.claude/swe-assistant/events.jsonl`
  (`SWE_ASSISTANT_LOG_DIR` overrides).
- `scripts/misfire-report.py` ranks misfire candidates and offers `--verify`,
  a health check for the two silent failures worth catching: the hook never
  running, and the `PostToolUse` matcher going stale.

### Changed

- `MISFIRE-LOG.md` is now written from the report at triage time rather than
  from memory. Detection is automatic; diagnosis stays manual, because the value
  of an entry is the root cause and no hook produces that.
- `scripts/sync-to-claude.sh` mirrors `hooks/` and `scripts/` into the plugin
  cache alongside `skills/`, and flags a stale hand-installed router that would
  now double-fire.

### Fixed

- `scripts/sync-to-claude.sh` no longer requires `rsync`, which is absent from a
  default Git Bash install and made the script fail outright on Windows.

### Requirements

Python 3 on `PATH` as `py`, `python3`, or `python` — tried in that order. The
skills all work without it; only the routing floor is lost. On Windows, note
that `python`/`python3` are frequently Microsoft Store alias stubs rather than
real interpreters. See
[`plugins/swe-assistant/hooks/README.md`](./plugins/swe-assistant/hooks/README.md).

---

## [0.1.0] — 2026-08-06

Initial published version: the skill collection, the four-pillar rubric in
`OBJECTIVES.md`, the five-stage map in `JOURNEY.md`, and the academic
documentation under `docs/`.

Content continued to change substantially after this tag without the version
moving, so `0.1.0` does not name a single tree. Consult the git history for what
a particular install actually contained; the install manifest records the commit
SHA under `~/.claude/plugins/.install-manifests/`.
