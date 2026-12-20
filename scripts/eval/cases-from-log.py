#!/usr/bin/env python3
"""Turn your own logged prompts into private test cases for run.py.

The public cases in cases.jsonl are written to be generic. Your real prompts
are the better test, and they are yours: this writes them to
~/.claude/swe-assistant/eval/my-cases.jsonl, which is outside the repository
and must stay there. Do not commit it.

It needs prompt text in the event log, which is only recorded when
SWE_ASSISTANT_LOG_PROMPTS=1 was set (see the hooks README).

Each case is written WITHOUT an `expect` list, and run.py skips those. Label
them first: for each one set "expect" to the skills that should have loaded,
or to [] when none should, and delete the cases you do not want replayed.
Optionally add "kind" and a "judgment" regex. Asking Claude to label the file
against plugins/swe-assistant/card.md works well; read its labels before
trusting them.

Before running, read the file once. Prompts are replayed in an empty
directory with the shell and file edits denied, but they are still your
words: remove anything with a secret, a sign-in link or a name in it.

Usage:
  ./scripts/eval/cases-from-log.py
  ./scripts/eval/cases-from-log.py --since 2026-12-05 --min-chars 80
"""
import argparse
import glob
import json
import os
import re
import sys

# Machine-written wrappers around what the user typed; the same blocks the
# prompt hook ignores.
BLOCKS = re.compile(
    r"<(artifact-view-context|comment-anchor-context|agent-message|bash-input|bash-stdout|"
    r"bash-stderr|scheduled-task|system-reminder|task-notification)\b.*?</\1>|"
    r"<artifact-content-authored-by-others/>|^\[Artifact comment sent to Claude\].*",
    re.S)
SECRETISH = re.compile(r"https?://\S*(oobCode|apiKey|token|code=|key=)\S*|\b(sk|pk|ghp|xox[abp])[-_][A-Za-z0-9_-]{16,}", re.I)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--log-dir", default=os.environ.get("SWE_ASSISTANT_LOG_DIR") or "~/.claude/swe-assistant")
    ap.add_argument("--since", default="", help="only prompts on or after this date (YYYY-MM-DD)")
    ap.add_argument("--min-chars", type=int, default=80, help="skip shorter prompts (continuations like 'fix it')")
    ap.add_argument("--max-chars", type=int, default=2500)
    ap.add_argument("--out", default="~/.claude/swe-assistant/eval/my-cases.jsonl")
    args = ap.parse_args()

    seen, cases, dropped = set(), [], 0
    for path in sorted(glob.glob(os.path.join(os.path.expanduser(args.log_dir), "events*.jsonl"))):
        with open(path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    ev = json.loads(line)
                except ValueError:
                    continue
                if ev.get("event") != "route" or not isinstance(ev.get("prompt"), str):
                    continue
                if args.since and str(ev.get("ts", ""))[:10] < args.since:
                    continue
                text = BLOCKS.sub("", ev["prompt"]).strip()
                if not (args.min_chars <= len(text) <= args.max_chars):
                    continue
                if SECRETISH.search(text):
                    dropped += 1
                    continue
                key = re.sub(r"\s+", " ", text.lower())
                if key in seen:
                    continue
                seen.add(key)
                cases.append({"id": f"m{len(cases) + 1:03d}", "kind": "mine",
                              "date": str(ev.get("ts", ""))[:10], "prompt": text})

    if not cases:
        print("No prompts found. Prompt text is only logged when SWE_ASSISTANT_LOG_PROMPTS=1 is set.")
        return 1
    out = os.path.expanduser(args.out)
    if os.path.exists(out):
        print(f"{out} already exists; not overwriting your labels. Move it away or pass --out.")
        return 1
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        for c in cases:
            fh.write(json.dumps(c, ensure_ascii=False) + "\n")
    print(f"Wrote {len(cases)} unlabelled cases to {out}.")
    if dropped:
        print(f"Left out {dropped} prompt(s) that looked like they held a link with a token or a key.")
    print('Next: add "expect": [...] to each case you want to run, and read the file for anything private.')
    return 0


if __name__ == "__main__":
    sys.exit(main())
