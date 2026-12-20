#!/usr/bin/env python3
"""PreToolUse hook: name the matching skill when Claude is about to act on a decision.

The 2026-12 check-ins found the misses were decisions Claude made itself while
executing: it wrote the ADR, cut the release, changed the API. Nothing in the
user's message says "decision", so no prompt-side mechanism can see them. The
tool call can: writing docs/adr/017-*.md IS the design-doc moment.

This hook matches the tool call (a file path, or a shell command) against a
small table and, on a match, adds one line of context naming the skill. It
never blocks and never changes the permission flow.

Deliberately narrow. Each rule is an action that is a decision by
construction, not a keyword that might be one. A rule that fires on routine
work is worse than a missing rule; add one only for a moment that was
observed being missed.

Quiet by design:
- once per session per skill, until a compaction (which can drop the context);
- not at all if that skill was already invoked in the session since then;
- never inside a subagent (the plugin is for the main conversation).

SWE_ASSISTANT_TRIGGERS=0 turns it off.

Exits 0 unconditionally and swallows every error. A hook that breaks a tool
call is worse than no hook.
"""
import json
import os
import re
import socket
import sys
import time

# (skill, what Claude is doing, pattern). Paths are matched case-insensitively
# against the forward-slashed file path; commands against the shell command.
PATH_RULES = [
    ("design-doc", "writing a design record",
     r"(^|/)(adrs?|rfcs?|decisions|design[-_]?docs?)/[^/]+\.(md|mdx|txt)$|(^|/)(adr|rfc)[-_ ]?\d+[^/]*\.(md|mdx)$"),
    ("evolvable-data", "changing a schema or writing a migration",
     r"(^|/)(migrations?|alembic/versions)/[^/]+$|(^|/)schema\.(prisma|sql|graphql)$|(^|/)firestore\.(rules|indexes\.json)$"),
    ("evolvable-apis", "changing an API contract",
     r"(^|/)(openapi|swagger)[^/]*\.(ya?ml|json)$|\.proto$|(^|/)api[-_]?spec[^/]*\.(ya?ml|json)$"),
    ("first-run-experience", "writing what a newcomer reads first",
     r"^(readme|quickstart|getting[-_]started|install)[^/]*\.(md|mdx|rst|txt)$"),
]

COMMAND_RULES = [
    ("commit-and-pr-hygiene", "opening a pull request",
     r"\bgh\s+pr\s+create\b"),
    ("release-hygiene", "cutting a release",
     r"\bgh\s+release\s+create\b|\bgit\s+tag\s+(-[asm]\S*\s+)*v?\d|\b(npm|pnpm|yarn)\s+publish\b|\bcargo\s+publish\b|\btwine\s+upload\b|\beas\s+submit\b|\bfastlane\s+\S*(release|deliver|supply)"),
    ("progressive-rollout", "exposing a change to users",
     r"\beas\s+update\b"),
    ("deployment-discipline", "deploying",
     r"\b(firebase|vercel|netlify|fly|flyctl)\s+deploy\b|\bvercel\s+(--prod|deploy)\b|\bgcloud\s+(run|app|functions)\s+deploy\b|\bkubectl\s+apply\b|\bhelm\s+(upgrade|install)\b|\bterraform\s+apply\b|\beas\s+build\b.*--auto-submit"),
    ("evolvable-data", "running a migration",
     r"\b(prisma\s+migrate\s+(deploy|dev)|alembic\s+upgrade|knex\s+migrate:latest|rails\s+db:migrate|manage\.py\s+migrate|flyway\s+migrate|supabase\s+db\s+push)\b"),
    ("dependency-management", "adding a dependency",
     r"\b(npm\s+(install|i|add)|pnpm\s+add|yarn\s+add|bun\s+add|pip3?\s+install|poetry\s+add|uv\s+add|cargo\s+add|go\s+get|npx\s+expo\s+install)\s+(?:-\S+\s+)*[@A-Za-z]"),
]

# `pip install -r requirements.txt`, `npm install` with no package, and the
# like install what is already declared. That is execution, not a decision.
NOT_A_NEW_DEPENDENCY = re.compile(r"\s(-r|--requirement|-e|--editable)\s|\binstall\s+\.(\s|$)")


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


def match(tool_name: str, tool_input: dict):
    """Return (skill, doing) for the first rule this tool call matches, else None."""
    if tool_name in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        path = str(tool_input.get("file_path") or tool_input.get("notebook_path") or "")
        path = path.replace("\\", "/").lower()
        if not path:
            return None
        base = path.rsplit("/", 1)[-1]
        for skill, doing, pattern in PATH_RULES:
            # The newcomer rule is about a project's own front door, so it
            # looks at the file name only; the others look at the whole path.
            target = base if skill == "first-run-experience" else path
            if re.search(pattern, target):
                return skill, doing
        return None
    if tool_name == "Bash":
        command = str(tool_input.get("command") or "")
        if not command:
            return None
        for skill, doing, pattern in COMMAND_RULES:
            if re.search(pattern, command):
                if skill == "dependency-management" and NOT_A_NEW_DEPENDENCY.search(command):
                    continue
                return skill, doing
    return None


def already_covered(session_id, skill: str) -> bool:
    """True if this session already has the skill in hand since its last compaction.

    Read from this machine's event log: a `trigger` or `invoke` event for the
    skill, with no compaction after it. Failure means "not covered", so the
    worst case is one repeated line.
    """
    if not session_id:
        return False
    try:
        with open(log_file(), "rb") as fh:
            fh.seek(0, os.SEEK_END)
            fh.seek(max(0, fh.tell() - 512 * 1024))
            lines = fh.read().decode("utf-8", "replace").splitlines()
    except OSError:
        return False
    covered = False
    for line in lines:
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("session_id") != session_id or ev.get("agent_id"):
            continue
        kind = ev.get("event")
        if kind == "session_start" and ev.get("source") in ("compact", "clear"):
            covered = False
        elif kind == "trigger" and ev.get("skill") == skill:
            covered = True
        elif kind == "invoke" and str(ev.get("skill", "")).split(":")[-1] == skill:
            covered = True
    return covered


def main() -> int:
    if os.environ.get("SWE_ASSISTANT_TRIGGERS", "1").strip().lower() in ("0", "off", "false"):
        return 0
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0
    if not isinstance(payload, dict) or payload.get("agent_id"):
        return 0
    tool_input = payload.get("tool_input")
    if not isinstance(tool_input, dict):
        return 0

    hit = match(str(payload.get("tool_name") or ""), tool_input)
    if not hit:
        return 0
    skill, doing = hit
    session_id = payload.get("session_id")
    if already_covered(session_id, skill):
        return 0

    log_event({
        "event": "trigger",
        "session_id": session_id,
        "skill": skill,
        "tool_name": payload.get("tool_name"),
    })
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "additionalContext": (
                f"[swe-assistant] You are {doing}. That is a decision point. If you have "
                f"not loaded swe-assistant:{skill} for this piece of work, load it with the "
                "Skill tool now and check what you are about to do against it, then continue. "
                "Say in one clause what it changed, or that it changed nothing."
            ),
        },
        "suppressOutput": True,
    }))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(0)
