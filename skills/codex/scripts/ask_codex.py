#!/usr/bin/env python3
"""Hand a task to OpenAI Codex (official `codex exec`, headless) and print its final answer.

Runs on the user's own ChatGPT/OpenAI sign-in through the official, unmodified codex binary.
Prompts go through stdin, so length is not limited by the command line.

Examples:
  python ask_codex.py --prompt "Review src/ for bugs; list file:line - issue - fix" --workdir ./repo
  python ask_codex.py --prompt-file task.txt --model gpt-6.2-astra --effort high --json
"""
from __future__ import annotations

import argparse
import json
import os
import re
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



def find_codex() -> str:
    exe = shutil.which("codex")
    if exe:
        return exe
    for c in (Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "OpenAI" / "Codex" / "bin" / "codex.exe",
              Path.home() / ".local" / "bin" / "codex", Path("/usr/local/bin/codex"), Path("/opt/homebrew/bin/codex")):
        if c.is_file():
            return str(c)
    sys.exit("CODEX_ERROR: Codex CLI not found. Install it (developers.openai.com/codex) and run `codex login`.")


def run(prompt: str, workdir: str | None, sandbox: str, model: str | None, effort: str | None, timeout: int) -> dict:
    codex = find_codex()
    cwd = str(Path(workdir).resolve()) if workdir else os.getcwd()
    tmp = tempfile.mkdtemp(prefix="codex_")
    out = Path(tmp) / "last.txt"
    cmd = [codex, "exec", "-s", sandbox, "-C", cwd, "--skip-git-repo-check", "--ephemeral", "-o", str(out)]
    if model:
        cmd += ["-m", model]
    if effort:
        cmd += ["-c", f'model_reasoning_effort="{effort}"']
    cmd.append("-")
    t0 = time.time()
    try:
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
        log = p.stdout + p.stderr
        answer = out.read_text(encoding="utf-8").strip() if out.exists() else ""
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": f"timed out after {timeout}s", "seconds": round(time.time() - t0, 1)}
    finally:
        pass
    shutil.rmtree(tmp, ignore_errors=True)
    if not answer:
        return {"ok": False, "error": "no final answer", "log": log[-2000:]}
    m = re.search(r"tokens used[^\d]*([\d,]+)", log, re.I)
    return {"ok": True, "helper": "codex", "model": model or "default", "response": answer,
            "seconds": round(time.time() - t0, 1), "tokens": int(m.group(1).replace(",", "")) if m else None,
            "sandbox": sandbox}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--prompt")
    g.add_argument("--prompt-file")
    ap.add_argument("--workdir", help="repository/folder Codex works in")
    ap.add_argument("--sandbox", default="read-only", choices=["read-only", "workspace-write"])
    ap.add_argument("--model", help="e.g. gpt-6.2-sol (fast) or gpt-6.2-astra (most capable)")
    ap.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--json", action="store_true", help="print a JSON result object")
    a = ap.parse_args()
    prompt = a.prompt if a.prompt else Path(a.prompt_file).read_text(encoding="utf-8")
    r = run(prompt, a.workdir, a.sandbox, a.model, a.effort, a.timeout)
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
    elif r["ok"]:
        print(r["response"])
        print(f"\n[codex: {r['seconds']}s, {r['tokens']} tokens on OpenAI plan, sandbox {r['sandbox']}]")
    else:
        print(f"CODEX_ERROR: {r['error']}\n{r.get('log', '')}")
    sys.exit(0 if r["ok"] else 1)


if __name__ == "__main__":
    main()
