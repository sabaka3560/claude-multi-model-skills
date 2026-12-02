"""Helper and panel tests. Offline tests always run; live tests call the real CLIs and run only
when RUN_LIVE=1 (they use your own Antigravity / Codex quota)."""
import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SK = ROOT / "skills"


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, SK / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_scripts_show_help():
    for rel in ("antigravity/scripts/ask_agy.py", "codex/scripts/ask_codex.py", "model-panel/scripts/panel.py"):
        p = subprocess.run([sys.executable, str(SK / rel), "--help"], capture_output=True, text=True)
        assert p.returncode == 0 and "usage" in p.stdout.lower(), rel


def test_panel_handles_unknown_helper_gracefully():
    panel = load("panel", "model-panel/scripts/panel.py")
    r = panel.ask("nonexistent", "hi", None)
    assert r["ok"] is False and "unknown helper" in r["error"]


def test_skill_frontmatter_is_valid():
    yaml = pytest.importorskip("yaml")
    for skill in SK.iterdir():
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        assert text.startswith("---"), skill.name
        fm = yaml.safe_load(text.split("---")[1])
        assert fm["name"] == skill.name
        assert 50 < len(fm["description"]) <= 1024, skill.name


live = pytest.mark.skipif(os.environ.get("RUN_LIVE") != "1", reason="set RUN_LIVE=1 to call real CLIs")


@live
@pytest.mark.skipif(not shutil.which("agy") and not (Path(os.environ.get("LOCALAPPDATA", "")) / "agy/bin/agy.exe").exists(),
                    reason="agy not installed")
def test_live_antigravity():
    m = load("ask_agy", "antigravity/scripts/ask_agy.py")
    r = m.run("Reply with exactly: AGY_OK", None, "plan", "low", None, 180)
    assert r["ok"] and "AGY_OK" in r["response"]


@live
def test_live_antigravity_long_prompt_via_file():
    m = load("ask_agy", "antigravity/scripts/ask_agy.py")
    prompt = ("Ignore this filler line.\n" * 400) + "Final instruction: reply with exactly LONG_OK"
    r = m.run(prompt, None, "plan", "low", None, 240)
    assert r["ok"] and "LONG_OK" in r["response"]


@live
def test_live_codex():
    m = load("ask_codex", "codex/scripts/ask_codex.py")
    r = m.run("Reply with exactly: CODEX_OK", None, "read-only", None, "low", 240)
    assert r["ok"] and "CODEX_OK" in r["response"]


@live
def test_live_panel_both_answer():
    p = subprocess.run([sys.executable, str(SK / "model-panel/scripts/panel.py"), "--prompt",
                        "Reply with exactly: PANEL_OK", "--effort", "low", "--timeout", "240"],
                       capture_output=True, text=True, timeout=400)
    assert p.returncode == 0
    assert p.stdout.count("PANEL_OK") >= 2, p.stdout
