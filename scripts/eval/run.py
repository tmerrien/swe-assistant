#!/usr/bin/env python3
"""Measure whether swe-assistant shows up at decision points, per variant.

Why this exists: every change to how skills get triggered used to take two
weeks of real use to judge. This replays a fixed set of prompts through
`claude -p` under each variant and scores what happened, in under an hour.

What it measures, per case:
  hit       a swe-assistant skill the case expects was loaded
  wrong     a swe-assistant skill was loaded, but none of the expected ones
  miss      the case expects a skill and none was loaded
  false     the case expects nothing and a swe-assistant skill was loaded
  judgment  the final answer contains the case's `judgment` pattern: a crude
            sign that the senior-engineer question was applied, whether or
            not a skill loaded. This is what the card is meant to move.

Variants (each is a set of environment variables the plugin's hooks read):
  legacy    the 0.3.0-0.4.0 protocol, no action triggers
  rule      the permissive rule alone, no card, no triggers
  card      card + rule, no triggers
  full      card + rule + action triggers          (what 0.5.0 ships)
  reviewer  full + the optional end-of-turn reviewer

It tests the INSTALLED plugin, with your other plugins and connectors loaded,
because the crowded skill listing is part of what is being measured. The
installed copy must be 0.5.0 or later; the run checks and says so if not.
Pass --plugin-dir to load a copy from disk as well (for people who have not
installed it; with an installed copy too, both run and results are muddied).

Safety: every case runs in a new empty directory. The shell is denied
throughout, and so are file edits unless the case says "mode": "edit" (then
edits land in that empty directory). Connected apps (MCP servers) are left
out unless you pass --with-mcp, so a replayed prompt cannot act on them. That
makes the skill listing slightly less crowded than in real sessions.

Limits, so the numbers are read correctly:
  - One prompt per session. It cannot reproduce turn 400 of a long session.
  - Triggering is scored, and `judgment` is a regex, not a quality rating.
  - Results vary run to run; use --runs 3 before believing a small gap.

Usage:
  ./scripts/eval/run.py --dry-run
  ./scripts/eval/run.py --model opus --variants legacy,full --runs 1
  ./scripts/eval/run.py --cases ~/.claude/swe-assistant/eval/my-cases.jsonl

This is a maintainer tool, not part of the plugin, and lives outside
plugins/ so changing it never cuts a release.
"""
import argparse
import collections
import concurrent.futures
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
REVIEWER = os.path.join(REPO, "plugins", "swe-assistant", "hooks", "reviewer.optional.json")

VARIANTS = {
    "legacy": {"SWE_ASSISTANT_MODE": "legacy", "SWE_ASSISTANT_TRIGGERS": "0"},
    "rule": {"SWE_ASSISTANT_MODE": "rule", "SWE_ASSISTANT_TRIGGERS": "0"},
    "card": {"SWE_ASSISTANT_MODE": "card", "SWE_ASSISTANT_TRIGGERS": "0"},
    "full": {"SWE_ASSISTANT_MODE": "card", "SWE_ASSISTANT_TRIGGERS": "1"},
    "reviewer": {"SWE_ASSISTANT_MODE": "card", "SWE_ASSISTANT_TRIGGERS": "1"},
}
OURS = "swe-assistant:"


def load_cases(path: str) -> list:
    cases, skipped = [], 0
    with open(os.path.expanduser(path), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            c = json.loads(line)
            if not isinstance(c.get("expect"), list) or not c.get("prompt"):
                skipped += 1  # unlabelled: see cases-from-log.py
                continue
            cases.append(c)
    if skipped:
        print(f"Skipped {skipped} case(s) with no `expect` list (not labelled yet).")
    return cases


def run_one(case: dict, variant: str, args) -> dict:
    """Run one prompt under one variant. Returns a result row; never raises."""
    work = tempfile.mkdtemp(prefix="swe-eval-")
    logs = os.path.join(work, ".swe-logs")
    cwd = os.path.join(work, "project")
    os.makedirs(cwd)
    env = dict(os.environ)
    env.update(VARIANTS[variant])
    env["SWE_ASSISTANT_LOG_DIR"] = logs
    env.pop("SWE_ASSISTANT_LOG_PROMPTS", None)

    denied = "Bash" if case.get("mode") == "edit" else "Bash Write Edit MultiEdit NotebookEdit"
    cmd = [args.claude, "-p", case["prompt"], "--output-format", "stream-json", "--verbose",
           "--permission-mode", "acceptEdits", "--disallowedTools", denied]
    if not args.with_mcp:
        cmd += ["--strict-mcp-config"]
    if args.model:
        cmd += ["--model", args.model]
    if args.plugin_dir:
        cmd += ["--plugin-dir", args.plugin_dir]
    if variant == "reviewer":
        cmd += ["--settings", REVIEWER]

    row = {"id": case["id"], "kind": case.get("kind", "?"), "variant": variant,
           "skills": [], "other_skills": [], "cost": 0.0, "error": None}
    text = ""
    started = time.time()
    try:
        proc = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True,
                              timeout=args.timeout)
        out = proc.stdout
        if proc.returncode != 0 and not out.strip():
            row["error"] = (proc.stderr or "non-zero exit").strip()[:300]
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout.decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        row["error"] = f"timeout after {args.timeout}s"
    except OSError as exc:
        out = ""
        row["error"] = str(exc)[:300]

    for line in out.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if not isinstance(ev, dict):
            continue
        if ev.get("type") == "assistant" and not ev.get("parent_tool_use_id"):
            for block in (ev.get("message") or {}).get("content") or []:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "text":
                    text += block.get("text", "") + "\n"
                elif block.get("type") == "tool_use" and block.get("name") == "Skill":
                    name = str((block.get("input") or {}).get("skill") or "")
                    if name.startswith(OURS):
                        row["skills"].append(name[len(OURS):])
                    elif name:
                        row["other_skills"].append(name)
        elif ev.get("type") == "result":
            row["cost"] += float(ev.get("total_cost_usd") or 0)
            if ev.get("is_error") and not row["error"]:
                row["error"] = str(ev.get("result") or ev.get("subtype") or "error")[:300]
            if isinstance(ev.get("result"), str):
                text += ev["result"]

    # What the plugin's own hooks recorded for this run.
    events = []
    for path in glob.glob(os.path.join(logs, "events*.jsonl")):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                try:
                    events.append(json.loads(line))
                except ValueError:
                    pass
    starts = [e for e in events if e.get("event") == "session_start"]
    row["hooks_ran"] = bool(starts)
    row["plugin_current"] = any("mode" in e for e in starts)
    row["triggers"] = [e.get("skill") for e in events if e.get("event") == "trigger"]

    expect = set(case["expect"])
    got = set(row["skills"])
    if expect:
        row["outcome"] = "hit" if got & expect else ("wrong" if got else "miss")
    else:
        row["outcome"] = "false" if got else "quiet"
    pattern = case.get("judgment")
    row["judgment"] = bool(re.search(pattern, text, re.I)) if pattern else None
    row["seconds"] = round(time.time() - started, 1)
    shutil.rmtree(work, ignore_errors=True)
    return row


def pct(n: int, d: int) -> str:
    return f"{100 * n / d:5.0f}%" if d else "    -"


def summarise(rows: list, variants: list) -> str:
    lines = []
    wants = [r for r in rows if r["outcome"] in ("hit", "wrong", "miss")]
    quiet = [r for r in rows if r["outcome"] in ("false", "quiet")]
    lines.append("Cases that expect a skill")
    lines.append(f"{'variant':10} {'runs':>5} {'hit':>6} {'wrong':>6} {'miss':>6} {'judgment':>9}")
    for v in variants:
        rs = [r for r in wants if r["variant"] == v]
        c = collections.Counter(r["outcome"] for r in rs)
        j = [r for r in rs if r["judgment"] is not None]
        lines.append(f"{v:10} {len(rs):5d} {pct(c['hit'], len(rs))} {pct(c['wrong'], len(rs))} "
                     f"{pct(c['miss'], len(rs))} {pct(sum(r['judgment'] for r in j), len(j)):>9}")
    lines.append("")
    lines.append("Hit rate by kind of case")
    kinds = sorted({r["kind"] for r in wants})
    lines.append(f"{'variant':10} " + " ".join(f"{k:>10}" for k in kinds))
    for v in variants:
        cells = []
        for k in kinds:
            rs = [r for r in wants if r["variant"] == v and r["kind"] == k]
            cells.append(f"{pct(sum(r['outcome'] == 'hit' for r in rs), len(rs)):>10}")
        lines.append(f"{v:10} " + " ".join(cells))
    lines.append("")
    lines.append("Cases that expect no skill (lower is better)")
    lines.append(f"{'variant':10} {'runs':>5} {'false alarm':>12}")
    for v in variants:
        rs = [r for r in quiet if r["variant"] == v]
        lines.append(f"{v:10} {len(rs):5d} {pct(sum(r['outcome'] == 'false' for r in rs), len(rs)):>12}")
    lines.append("")
    errors = [r for r in rows if r["error"]]
    lines.append(f"Runs: {len(rows)}   errors: {len(errors)}   "
                 f"cost reported: ${sum(r['cost'] for r in rows):.2f}")
    if errors:
        lines.append("First error: " + errors[0]["error"])
    if rows and not any(r["hooks_ran"] for r in rows):
        lines.append("WARNING: the plugin's hooks never ran. Is swe-assistant installed and enabled, "
                     "and is Python on PATH? These results do not measure the plugin.")
    elif rows and not any(r["plugin_current"] for r in rows):
        lines.append("WARNING: the installed swe-assistant is older than 0.5.0, so every variant "
                     "behaved the same. Update the plugin and run again.")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", default=os.path.join(HERE, "cases.jsonl"))
    ap.add_argument("--variants", default="legacy,rule,card,full",
                    help="comma-separated, from: " + ", ".join(VARIANTS))
    ap.add_argument("--model", default="opus", help="model alias or ID passed to claude (default: opus)")
    ap.add_argument("--runs", type=int, default=1, help="times to run each case per variant")
    ap.add_argument("--jobs", type=int, default=2, help="runs in parallel")
    ap.add_argument("--timeout", type=int, default=240, help="seconds per run")
    ap.add_argument("--limit", type=int, default=0, help="only the first N cases")
    ap.add_argument("--kinds", default="", help="only these kinds, comma-separated")
    ap.add_argument("--plugin-dir", default="", help="also load the plugin from this directory")
    ap.add_argument("--with-mcp", action="store_true",
                    help="load your MCP servers too (more realistic listing; replayed prompts could use them)")
    ap.add_argument("--claude", default="claude", help="path to the claude CLI")
    ap.add_argument("--out", default="", help="directory for results (default: ~/.claude/swe-assistant/eval/<time>)")
    ap.add_argument("--dry-run", action="store_true", help="show the plan and exit")
    args = ap.parse_args()

    variants = [v.strip() for v in args.variants.split(",") if v.strip()]
    unknown = [v for v in variants if v not in VARIANTS]
    if unknown:
        print("Unknown variant(s): " + ", ".join(unknown))
        return 2
    cases = load_cases(args.cases)
    if args.kinds:
        keep = {k.strip() for k in args.kinds.split(",")}
        cases = [c for c in cases if c.get("kind") in keep]
    if args.limit:
        cases = cases[:args.limit]
    total = len(cases) * len(variants) * args.runs
    kinds = collections.Counter(c.get("kind", "?") for c in cases)
    print(f"{len(cases)} cases ({', '.join(f'{n} {k}' for k, n in sorted(kinds.items()))}) x "
          f"{len(variants)} variants x {args.runs} run(s) = {total} runs on model '{args.model}'.")
    if args.dry_run or not total:
        return 0
    if not shutil.which(args.claude):
        print(f"Cannot find the claude CLI ('{args.claude}'). Pass --claude /path/to/claude.")
        return 2

    out_dir = os.path.expanduser(args.out) if args.out else os.path.join(
        os.path.expanduser("~/.claude/swe-assistant/eval"), time.strftime("%Y%m%d-%H%M%S"))
    os.makedirs(out_dir, exist_ok=True)
    jobs = [(c, v) for _ in range(args.runs) for v in variants for c in cases]
    rows = []
    with open(os.path.join(out_dir, "results.jsonl"), "w", encoding="utf-8") as fh, \
            concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        futures = [pool.submit(run_one, c, v, args) for c, v in jobs]
        for n, fut in enumerate(concurrent.futures.as_completed(futures), 1):
            row = fut.result()
            rows.append(row)
            fh.write(json.dumps(row) + "\n")
            fh.flush()
            print(f"[{n}/{total}] {row['variant']:8} {row['id']:6} {row['outcome']:6} "
                  f"{','.join(row['skills']) or '-'}" + (f"  ERROR {row['error']}" if row["error"] else ""))

    summary = summarise(rows, variants)
    with open(os.path.join(out_dir, "summary.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"model: {args.model}   cases: {args.cases}\n\n{summary}\n")
    print("\n" + summary)
    print(f"\nResults: {out_dir}  (case ids and outcomes only, no prompt text)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
