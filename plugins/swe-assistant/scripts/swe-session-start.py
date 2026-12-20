#!/usr/bin/env python3
"""SessionStart hook: put the judgment card in front of Claude.

History, because each step was measured:

- 0.2.x routed on keywords in the user's message. High volume, wrong picks.
- 0.3.0 replaced that with a standing protocol ("skills apply at decision
  points, not on execution turns"). 1 invocation in 660 prompts.
- 0.4.0 shortened descriptions so they fit the skill listing. 4 in 570, all
  fitting, but in working sessions about half the descriptions were still
  crowded out by other plugins, and described skills were still skipped.
- 0.5.0 (this) stops depending on the listing and on Claude choosing to open
  a skill. The card (card.md) carries, for each of the 50 moments, the
  question a senior engineer would ask, so the judgment is in context even
  when no skill loads. The rule that goes with it is permissive rather than
  restrictive: published measurements put a permissive session-start rule at
  15% -> 62% firing on indirect requests, against +5 points for rewording
  descriptions (see research/MISFIRE-LOG.md, 2026-12-20).

SWE_ASSISTANT_MODE picks what is injected, so scripts/eval can compare them:
  card    card + permissive rule (default)
  rule    permissive rule only
  legacy  the 0.3.0-0.4.0 protocol

Runs on startup, resume, clear and compact. Compaction can drop earlier
context, so the text is re-injected after it. swe-skill-router.py also
re-delivers it every 50 prompts in long sessions.

Also logs a session_start event, so the report can count sessions.

Exits 0 unconditionally and swallows every error. A hook that breaks session
start is worse than no hook.
"""
import json
import os
import re
import socket
import sys
import time

LEGACY = """\
[swe-assistant] This user keeps the swe-assistant plugin for engineering judgment. Its skills apply at decision points, not on execution turns.

Before you commit to a direction on any of the following, whether the user asked or you are about to decide on their behalf, check the swe-assistant skills and invoke the one that fits:
- a design, architecture or technology choice
- a data schema or migration, or an API or contract change
- a release, rollout or deployment approach
- an interface, UX, copy or notification decision
- a plan that affects other people (reviews, estimates, team process)

Also invoke one when the user is weighing options, voices doubt ("not sure", "what could go wrong"), or asks you to review a plan or design.

Do not invoke one for routine execution: applying an agreed change, running commands, fixing a typo, answering a factual question. Use at most one skill per decision, and say in one clause which one you used and why."""


RULE = """\
[swe-assistant] The user installed this plugin so that engineering judgment shows up at the moment a decision is made, including decisions YOU make on their behalf while you work.

How to use it:
1. Look at what you need first (the code, the request, the context). Then, before you commit to a direction, find the matching line below and apply its question to what you are about to do. Let it change the work, and say so in a clause when it does.
2. If the line matches a real choice (not a mechanical edit the user already specified), load its skill with the Skill tool first: swe-assistant:<name>. When there is a reasonable chance it applies, load it. A skill you did not need costs little; a missed one is what this plugin exists to prevent. Load it again even if you used it earlier, since its text may no longer be in context.
3. Say in one clause which skill you used and why. During an active production incident, act first and use incident-response only."""

RULE_ONLY_TAIL = """
The moments are: a design, architecture or technology choice; a schema, migration, API or contract change; a release, rollout or deploy; an interface, copy or notification decision; tests and failure handling; a plan that affects other people; and the user weighing options, voicing doubt or asking for a review."""


def load_card() -> str:
    """The card text. Lives in card.md so it can be read and reviewed as prose."""
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "..", "card.md"), encoding="utf-8") as fh:
            return fh.read().strip()
    except OSError:
        return ""


def mode() -> str:
    m = (os.environ.get("SWE_ASSISTANT_MODE") or "card").strip().lower()
    return m if m in ("card", "rule", "legacy") else "card"


def build_context() -> str:
    """What to inject, for the current mode. Falls back rather than failing."""
    m = mode()
    if m == "legacy":
        return LEGACY
    card = load_card() if m == "card" else ""
    if card:
        return RULE + "\n\n" + card
    return RULE + RULE_ONLY_TAIL


# Kept for anything that imported the old name.
PROTOCOL = LEGACY


def log_dir() -> str:
    """Where event records go. Must match the other hooks."""
    override = os.environ.get("SWE_ASSISTANT_LOG_DIR")
    if override:
        return os.path.expanduser(override)
    return os.path.expanduser("~/.claude/swe-assistant")


def log_file() -> str:
    """This machine's event file. Must match the other hooks."""
    host = re.sub(r"[^A-Za-z0-9_-]", "_", socket.gethostname().split(".")[0]) or "unknown"
    return os.path.join(log_dir(), f"events-{host}.jsonl")


def log_event(record: dict) -> None:
    """Append one JSON line to the event log. Never raises."""
    try:
        record["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
        os.makedirs(log_dir(), exist_ok=True)
        with open(log_file(), "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    except Exception:
        pass


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        payload = {}
    if not isinstance(payload, dict):
        payload = {}

    log_event({
        "event": "session_start",
        "session_id": payload.get("session_id"),
        "source": payload.get("source"),
        "mode": mode(),
    })

    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": build_context(),
        },
        "suppressOutput": True,
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
