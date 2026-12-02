#!/usr/bin/env python3
"""Hand a task to Google Antigravity (official `agy` CLI, headless) and print its answer.

Runs on the user's own Google AI sign-in through the official, unmodified agy binary - the
supported route under the Antigravity terms (updated 1 Dec 2026) for calling Antigravity from
another harness. Never extracts or reuses Antigravity credentials.

Examples:
  python ask_agy.py --prompt "Summarise README.md in 3 bullets" --workdir ./repo
  python ask_agy.py --prompt-file task.txt --effort high --timeout 1200 --json
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):  # Windows consoles default to cp1252; never crash on ₹ or emoji
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


ARGV_LIMIT = 7000  # long prompts are passed via a file to stay under OS argv limits


def find_agy() -> str:
    exe = shutil.which("agy")
    if exe:
        return exe
    for c in (Path(os.environ.get("LOCALAPPDATA", "")) / "agy" / "bin" / "agy.exe",
              Path.home() / ".local" / "bin" / "agy", Path("/usr/local/bin/agy")):
        if c.is_file():
            return str(c)
    sys.exit("AGY_ERROR: Antigravity CLI (agy) not found. Install it from antigravity.google and sign in once.")


def run(prompt: str, workdir: str | None, mode: str, effort: str, model: str | None, timeout: int,
        sandbox: bool | None = None) -> dict:
    agy = find_agy()
    cwd = Path(workdir).resolve() if workdir else Path.cwd()
    tmpdir = None
    extra_dirs = []
    if len(prompt) > ARGV_LIMIT:
        tmpdir = tempfile.mkdtemp(prefix="agy_task_")
        task = Path(tmpdir) / "TASK.md"
        task.write_text(prompt, encoding="utf-8")
        extra_dirs.append(tmpdir)
        prompt = f"Your full task is in the file {task}. Read it completely and follow it exactly."
    cmd = [agy, "-p", prompt, "--output-format", "json", "--print-timeout", f"{timeout}s",
           "--mode", mode, "--effort", effort]
    if sandbox if sandbox is not None else mode != "plan":
        cmd.append("--sandbox")  # terminal restrictions whenever the agent may act
    if model:
        cmd += ["--model", model]
    for d in ([str(cwd)] if workdir else []) + extra_dirs:
        cmd += ["--add-dir", d]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout + 60)
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": f"timed out after {timeout}s", "seconds": round(time.time() - t0, 1)}
    finally:
        if tmpdir:
            shutil.rmtree(tmpdir, ignore_errors=True)
    line = next((l for l in reversed(p.stdout.splitlines()) if l.strip().startswith("{")), None)
    if not line:
        return {"ok": False, "error": "no JSON result", "log": (p.stdout + p.stderr)[-2000:]}
    r = json.loads(line)
    if r.get("status") != "SUCCESS":
        return {"ok": False, "error": f"status={r.get('status')}", "log": (p.stdout + p.stderr)[-2000:]}
    if not (r.get("response") or "").strip():
        return {"ok": False, "error": "empty response (in plan mode agy cannot browse or act; use --mode auto for web research)",
                "log": (p.stdout + p.stderr)[-2000:]}
    return {"ok": True, "helper": "antigravity", "model": model or "default", "response": r.get("response", "").strip(),
            "seconds": round(r.get("duration_seconds", time.time() - t0), 1),
            "tokens": (r.get("usage") or {}).get("total_tokens"), "conversation_id": r.get("conversation_id")}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--prompt")
    g.add_argument("--prompt-file")
    ap.add_argument("--workdir", help="folder Antigravity may read (and edit, if --mode allows)")
    ap.add_argument("--mode", default="plan", choices=["plan", "accept-edits", "auto"],
                    help="plan = read-only, no browsing (default); auto = can browse/act (use for web research)")
    ap.add_argument("--research", action="store_true",
                    help="web research preset: --mode auto in a sandbox, run in an empty temp folder")
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--model", help="e.g. a value from `agy models`")
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--json", action="store_true", help="print a JSON result object")
    a = ap.parse_args()
    prompt = a.prompt if a.prompt else Path(a.prompt_file).read_text(encoding="utf-8")
    if a.research:
        a.mode = "auto"
        if not a.workdir:
            a.workdir = tempfile.mkdtemp(prefix="agy_research_")
    r = run(prompt, a.workdir, a.mode, a.effort, a.model, a.timeout)
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
    elif r["ok"]:
        print(r["response"])
        print(f"\n[antigravity: {r['seconds']}s, {r['tokens']} tokens on Google quota]")
    else:
        print(f"AGY_ERROR: {r['error']}\n{r.get('log', '')}")
    sys.exit(0 if r["ok"] else 1)


if __name__ == "__main__":
    main()
