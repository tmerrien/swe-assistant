#!/usr/bin/env python3
"""SessionStart hook: give Claude one standing protocol for when to use swe-assistant.

Replaces per-prompt routing (0.3.0). The keyword router saw only the user's
latest message, and most messages carry no topic ("yes", "do both"); it fired
on 37% of prompts and a suggested skill was used 1.5% of the time. The model,
by contrast, sees the whole conversation and the skill listing. This hook
tells it, once per session, which *situations* call for a skill: decision
points, doubt, review. It does not name topics.

Runs on startup, resume, clear and compact. Compaction can drop earlier
context, so the protocol is re-injected after it.

Also logs a session_start event, so the misfire report can count sessions and
tell how many saw the protocol.

Exits 0 unconditionally and swallows every error. A hook that breaks session
start is worse than no hook.
"""
import json
import os
import re
import socket
import sys
import time

PROTOCOL = """\
[swe-assistant] This user keeps the swe-assistant plugin for engineering judgment. Its skills apply at decision points, not on execution turns.

Before you commit to a direction on any of the following, whether the user asked or you are about to decide on their behalf, check the swe-assistant skills and invoke the one that fits:
- a design, architecture or technology choice
- a data schema or migration, or an API or contract change
- a release, rollout or deployment approach
- an interface, UX, copy or notification decision
- a plan that affects other people (reviews, estimates, team process)

Also invoke one when the user is weighing options, voices doubt ("not sure", "what could go wrong"), or asks you to review a plan or design.

Do not invoke one for routine execution: applying an agreed change, running commands, fixing a typo, answering a factual question. Use at most one skill per decision, and say in one clause which one you used and why."""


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
    })

    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": PROTOCOL,
        },
        "suppressOutput": True,
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
