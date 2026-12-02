---
name: codex
description: Delegate coding-heavy, non-confidential work to OpenAI Codex (official codex CLI, `codex exec` headless, on the user's own OpenAI/ChatGPT sign-in) to save Claude usage. Use for code reviews of a diff, bug hunts, writing tests, refactors in a sandbox, explaining a codebase, and second opinions on code or architecture. Also use when the user says "use codex", "ask codex", "ask gpt" or "save usage". Do NOT send confidential data (client financials, personal data, secrets) unless the user explicitly approves.
compatibility: Python 3.9+ and the official OpenAI Codex CLI (`codex`), signed in via `codex login`. Works on Windows, macOS and Linux.
metadata:
  version: "1.1.0"
---

# Codex as a subagent

`codex exec` runs on the user's own OpenAI plan, not on Claude's usage. Use only the official, unmodified codex binary with the user's own sign-in; never copy auth tokens out of `~/.codex` or share access. OpenAI's pages describe `codex exec` for scripting/automation; for heavy shared or CI automation they recommend API keys, so prefer an API key in those cases and follow the user's plan terms.

**Pick the right helper:** this skill for code; `antigravity` for web research, big reading and drafts; `model-panel` to ask both and compare.

## Model and effort guide
| Task | Model | Effort |
|---|---|---|
| Explain code, small fixes, write tests, boilerplate | gpt-6.2-sol (fast default) | low–medium |
| Code review of a diff, bug hunt | gpt-6.2-sol | high |
| Hard bugs, architecture review, large refactor | gpt-6.2-astra (most capable) | high |
Run `codex debug models` to see the models on the user's plan; names change over time.

## How to call it
```bash
python "$HOME/.claude/skills/codex/scripts/ask_codex.py" --prompt-file task.md --workdir "<repo>" --model gpt-6.2-sol --effort high
```
- `--sandbox read-only` (default): Codex can read but not change anything.
- `--sandbox workspace-write`: edits allowed inside `--workdir` only. Use only when the user asked for changes; afterwards review `git diff` and run the tests yourself.
- `--timeout` seconds (default 900). `--json` for a structured result. Prompts go via stdin (no length limit).
- Independent tasks can run in parallel as separate background calls.

## Writing the brief (it starts cold)
Goal, files/folder, constraints, and exact output format, e.g. "List bugs as `file:line - problem - fix`, most severe first, max 10". Golden briefs: `examples/briefs.md`.

## After it answers
- Treat findings as claims: reproduce or read the code before acting; run tests after any edit it made.
- Tell the user in one line that Codex did the work.
- On `CODEX_ERROR`: check `codex login status`, retry once, then fall back to `antigravity` or Claude.
