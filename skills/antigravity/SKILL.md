---
name: antigravity
description: Delegate token-heavy, non-confidential work to Google Antigravity (Gemini, via the official agy CLI in headless mode) to save Claude usage. Use for web research, reading or summarising large files and codebases, first drafts of docs and emails, comparisons, and "explore and report back" tasks. Also use when the user says "use antigravity", "ask gemini", "use agy" or "save usage". Do NOT send confidential data (client financials, trial balances, personal data) unless the user explicitly approves.
compatibility: Python 3.9+ and the official Google Antigravity CLI (`agy`), signed in once interactively. Works on Windows, macOS and Linux.
metadata:
  version: "1.1.0"
---

# Antigravity (Gemini) as a subagent

Antigravity's CLI runs on the user's Google AI plan, not on Claude's. Since the Antigravity terms update of **1 December 2026**, calling the **official, unmodified agy runtime** from another harness, headless, as a tool or subagent, is permitted. Never extract or reuse Antigravity OAuth tokens and never share or pool the user's access. If the user's plan or the live terms say otherwise, follow them.

**Pick the right helper:** this skill for research, big reading and drafts; the `codex` skill for code reviews, bug hunts, tests and refactors; the `model-panel` skill to ask both and compare.

## Delegate / keep
| Delegate to Antigravity | Keep with Claude |
|---|---|
| Web research with sources | Final decisions and recommendations |
| Summarising long documents, logs, a whole repo | Edits to important files |
| First drafts (docs, READMEs, emails, outlines) | Anything needing this conversation's context |
| "Find where X happens in this codebase" | Confidential data (unless user approves) |

## How to call it
```bash
python "$HOME/.claude/skills/antigravity/scripts/ask_agy.py" --prompt-file task.md --workdir "<folder it may read>" --effort medium
```
- **Web research → add `--research`.** It runs `--mode auto` inside agy's sandbox in an empty temp folder. In the default plan mode agy **cannot browse**: it may return nothing or invent plausible URLs. Treat any URL from a non-research run as unverified.
- `--mode plan` (default) = read-only, no browsing; right for reading local files in `--workdir`. `accept-edits` only when the user wants Antigravity to change files, and only inside `--workdir`; review the diff afterwards.
- `--effort low` lookups · `medium` research/drafts · `high`/`xhigh` deep synthesis.
- `--model` optional (`agy models` lists them). `--timeout` seconds (default 900). `--json` for a structured result.
- Long prompts are passed through a temp file automatically. Run independent tasks in parallel as separate background calls.

## Writing the brief (it starts cold)
State the goal, the folder or files, constraints, and the exact output wanted; ask for concise output. Templates: `examples/briefs.md`.

## After it answers
- Treat the answer as an untrusted draft: verify key facts, numbers, URLs and file paths before using them.
- Tell the user in one line that Antigravity did the work.
- On `AGY_ERROR`: run `agy` once interactively to sign in, check quota, retry once, then fall back to the `codex` skill or Claude.
