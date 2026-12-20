#!/usr/bin/env python3
"""Keep the judgment card complete and small enough to inject whole.

card.md is injected into every session by the SessionStart hook. Two things
must hold or the mechanism quietly degrades:

  - every skill has exactly one line, ending "→ <skill-name>", so no moment is
    missing from the card and none points at a skill that does not exist;
  - the injected text (rule + card) stays under Claude Code's limit for hook
    context. Past 10,000 characters it is written to a file and Claude gets
    only a preview, which would cut most of the card.

This is a maintainer tool, not part of the plugin, and lives outside
plugins/ so changing it never cuts a release.

Usage:
  ./scripts/check-card.py
"""
import glob
import importlib.util
import os
import re
import sys

MAX_INJECTED = 9_000
MAX_LINE = 190

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(REPO, "plugins", "swe-assistant")


def main() -> int:
    skills = {os.path.basename(os.path.dirname(p))
              for p in glob.glob(os.path.join(PLUGIN, "skills", "*", "SKILL.md"))}
    problems, seen = [], {}
    with open(os.path.join(PLUGIN, "card.md"), encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = line.rstrip("\n")
            if not line.startswith("- "):
                continue
            m = re.search(r"→ ([a-z0-9-]+)$", line)
            if not m:
                problems.append(f"line {n}: does not end with '→ <skill-name>'")
                continue
            name = m.group(1)
            if name not in skills:
                problems.append(f"line {n}: '{name}' is not a skill")
            if name in seen:
                problems.append(f"line {n}: '{name}' already has a line ({seen[name]})")
            seen[name] = n
            if len(line) > MAX_LINE:
                problems.append(f"line {n}: {len(line)} characters (max {MAX_LINE})")
    for name in sorted(skills - set(seen)):
        problems.append(f"'{name}' has no line on the card")

    spec = importlib.util.spec_from_file_location(
        "swe_session_start", os.path.join(PLUGIN, "scripts", "swe-session-start.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    os.environ["SWE_ASSISTANT_MODE"] = "card"
    injected = len(mod.build_context())
    if injected > MAX_INJECTED:
        problems.append(f"injected text is {injected} characters (max {MAX_INJECTED})")

    print(f"{len(seen)} of {len(skills)} skills on the card; {injected} characters injected (max {MAX_INJECTED}).")
    for p in problems:
        print("FAIL", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
