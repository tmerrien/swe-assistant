#!/usr/bin/env python3
"""Keep every skill's `description` short enough that all of them reach Claude.

Claude Code shows Claude a listing of every installed skill with its
description, capped at a share of the context window (1% by default). When the
listing is over the cap, the least-used skills lose their description and
arrive as a bare name, which Claude rarely chooses on its own.

The 2026-12-14 check-in measured that cap at about 30,000 characters on a
working Mac. The 50 descriptions then totalled about 36,000 characters, more
than the whole listing holds, and 40 of 50 skills reached Claude as a name
only. This check stops that from coming back.

Rules:
  - each description is at most MAX_ONE characters and says when to use the
    skill first ("Use when", "Use before", "Use during");
  - all descriptions together are at most MAX_TOTAL characters, about a third
    of the default listing, leaving room for the user's other plugins;
  - no ": " inside the value, which would break the unquoted YAML front matter.

Routing detail ("not for X, use Y") belongs in each skill's "When NOT to use
this skill" section, which Claude reads once the skill is loaded.

This is a maintainer tool, not part of the plugin, and lives outside
plugins/ so changing it never cuts a release.

Usage:
  ./scripts/check-descriptions.py
"""
import glob
import os
import re
import sys

MAX_ONE = 200
MAX_TOTAL = 10_000
OPENERS = ("Use when ", "Use before ", "Use during ")

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(REPO, "plugins", "swe-assistant", "skills", "*", "SKILL.md")


def description(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    if not m:
        return ""
    for line in m.group(1).splitlines():
        if line.startswith("description:"):
            return line[len("description:"):].strip()
    return ""


def main() -> int:
    problems = []
    total = 0
    paths = sorted(glob.glob(SKILLS))
    for path in paths:
        name = os.path.basename(os.path.dirname(path))
        d = description(path)
        total += len(d)
        if not d:
            problems.append(f"{name}: no description")
            continue
        if len(d) > MAX_ONE:
            problems.append(f"{name}: {len(d)} characters (max {MAX_ONE})")
        if not d.startswith(OPENERS):
            problems.append(f"{name}: should start with one of {', '.join(o.strip() for o in OPENERS)}")
        if ": " in d:
            problems.append(f"{name}: contains ': ', which breaks the YAML front matter")
    if total > MAX_TOTAL:
        problems.append(f"all descriptions: {total} characters (max {MAX_TOTAL})")

    print(f"{len(paths)} skills, {total} characters of descriptions (max {MAX_TOTAL}).")
    for p in problems:
        print("FAIL", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
