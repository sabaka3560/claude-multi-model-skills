#!/usr/bin/env python3
"""Install these skills into Claude Code (user-level, so they work in every project).

  python install.py              # copy skills to ~/.claude/skills
  python install.py --routing    # also add the model-routing rules to ~/.claude/CLAUDE.md
  python install.py --check      # report which helper CLIs are installed and signed in
"""
import argparse
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEST = Path.home() / ".claude" / "skills"
MARK = "## Model routing: save Claude usage"


def check():
    for name, cmd in (("agy (Antigravity)", ["agy", "models"]), ("codex (OpenAI Codex)", ["codex", "login", "status"])):
        exe = shutil.which(cmd[0])
        if not exe:
            print(f"  [missing] {name}: not on PATH")
            continue
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            ok = p.returncode == 0
            print(f"  [{'ok' if ok else 'check'}] {name}: {(p.stdout or p.stderr).strip().splitlines()[0] if (p.stdout or p.stderr).strip() else ''}")
        except Exception as e:  # noqa: BLE001
            print(f"  [check] {name}: {e}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--routing", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        check()
        return
    DEST.mkdir(parents=True, exist_ok=True)
    for skill in sorted((ROOT / "skills").iterdir()):
        target = DEST / skill.name
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(skill, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        print(f"installed {skill.name} -> {target}")
    if a.routing:
        cm = Path.home() / ".claude" / "CLAUDE.md"
        text = cm.read_text(encoding="utf-8") if cm.exists() else ""
        if MARK in text:
            print("routing rules already present in", cm)
        else:
            cm.write_text((text + "\n\n" if text else "") + (ROOT / "routing" / "CLAUDE.md").read_text(encoding="utf-8"), encoding="utf-8")
            print("added routing rules to", cm)
    print("\nHelper status:")
    check()


if __name__ == "__main__":
    main()
