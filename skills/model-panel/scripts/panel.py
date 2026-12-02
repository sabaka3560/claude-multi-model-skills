#!/usr/bin/env python3
"""Ask the same question to several AI helpers in parallel (Codex + Antigravity) and collect
independent answers for Claude to compare. Each helper starts cold and never sees the others.

Examples:
  python panel.py --prompt-file q.md --out ./panel_out
  python panel.py --prompt "List 8 customer segments for X" --helpers codex,antigravity --effort high

Writes <out>/codex.md, <out>/antigravity.md and <out>/panel.json, and prints both answers.
Exit code 0 if at least one helper answered.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):  # Windows consoles default to cp1252; never crash on ₹ or emoji
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


SKILLS = Path(__file__).resolve().parents[2]


def _load(name: str, rel: str):
    path = SKILLS / rel
    if not path.exists():
        return None
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def ask(helper: str, prompt: str, a) -> dict:
    try:
        if helper == "codex":
            m = _load("ask_codex", "codex/scripts/ask_codex.py")
            if not m:
                return {"ok": False, "helper": helper, "error": "codex skill not installed"}
            return m.run(prompt, a.workdir, "read-only", a.codex_model, a.effort, a.timeout)
        if helper == "antigravity":
            m = _load("ask_agy", "antigravity/scripts/ask_agy.py")
            if not m:
                return {"ok": False, "helper": helper, "error": "antigravity skill not installed"}
            if a.research:  # browsing needs auto mode; sandboxed, in an empty temp folder unless --workdir
                import tempfile
                return m.run(prompt, a.workdir or tempfile.mkdtemp(prefix="agy_research_"), "auto", a.effort,
                             a.agy_model, a.timeout, sandbox=True)
            return m.run(prompt, a.workdir, "plan", a.effort, a.agy_model, a.timeout)
        return {"ok": False, "helper": helper, "error": "unknown helper"}
    except SystemExit as e:  # helper binary missing
        return {"ok": False, "helper": helper, "error": str(e)}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "helper": helper, "error": f"{type(e).__name__}: {e}"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--prompt")
    g.add_argument("--prompt-file")
    ap.add_argument("--helpers", default="codex,antigravity")
    ap.add_argument("--workdir")
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--codex-model")
    ap.add_argument("--agy-model")
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--out", help="folder for codex.md / antigravity.md / panel.json")
    ap.add_argument("--research", action="store_true",
                    help="let Antigravity browse the web (auto mode, sandboxed); default is read-only plan mode")
    a = ap.parse_args()
    prompt = a.prompt if a.prompt else Path(a.prompt_file).read_text(encoding="utf-8")
    helpers = [h.strip() for h in a.helpers.split(",") if h.strip()]

    with ThreadPoolExecutor(max_workers=len(helpers)) as ex:
        results = dict(zip(helpers, ex.map(lambda h: ask(h, prompt, a), helpers)))

    if a.out:
        out = Path(a.out)
        out.mkdir(parents=True, exist_ok=True)
        for h, r in results.items():
            (out / f"{h}.md").write_text(r.get("response") or f"ERROR: {r.get('error')}", encoding="utf-8")
        (out / "panel.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    for h, r in results.items():
        head = f"===== {h.upper()} " + (f"({r.get('seconds')}s, {r.get('tokens')} tokens)" if r.get("ok") else "(FAILED)")
        print(head)
        print(r.get("response") if r.get("ok") else f"ERROR: {r.get('error')}")
        print()
    sys.exit(0 if any(r.get("ok") for r in results.values()) else 1)


if __name__ == "__main__":
    main()
