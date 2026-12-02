---
name: model-panel
description: Get independent views from several AI models in parallel (OpenAI Codex + Google Antigravity/Gemini, with Claude as judge) and synthesise them into one verified answer. Use for important decisions, research questions where blind spots matter, brainstorming segments or options, adversarial "argue against this" checks, architecture or code-design choices, and second opinions. Also use when the user says "ask all models", "multiple views", "panel", "council" or "cross-check". Requires the codex and/or antigravity skills. Never send confidential data (client financials, personal data, private customer lists) unless the user explicitly approves.
compatibility: Python 3.9+. Needs the official `codex` CLI (signed in) and/or the official `agy` CLI (signed in), with the codex and antigravity skills installed alongside this one.
metadata:
  version: "1.0.0"
---

# Model panel: parallel independent views, Claude as judge

Different model families have different training data and blind spots. Asking them the same question **independently and in parallel** surfaces disagreements a single model would hide. Agreement raises confidence; disagreement tells you exactly what to verify. Helpers run on the user's own ChatGPT and Google AI plans, so this also saves Claude usage.

## When to use (and when not)
Use: decisions with real consequences, open research questions, generating options/segments/hypotheses, red-teaming a plan, choosing between designs, checking a claim you are unsure about.
Skip: trivial questions, anything needing this conversation's private context, confidential data, tasks where one deterministic tool answer exists (run the tool instead).

## Protocol
1. **Write one self-contained brief** (the helpers start cold): goal, context, constraints, and a required output format (e.g. numbered list, table, max N words). Ask each model to state uncertainty and give the strongest counter-argument. Save it to a temp file.
2. **Run the panel** (both helpers in parallel, read-only):
   ```bash
   python "$HOME/.claude/skills/model-panel/scripts/panel.py" --prompt-file brief.md --out panel_out --effort medium
   ```
   Options: `--helpers codex,antigravity` (default both), `--effort low|medium|high|xhigh`, `--codex-model gpt-6.2-astra`, `--agy-model <id>`, `--workdir <folder>` when they must read files, `--research` when Antigravity must browse the web (sandboxed auto mode; without it, it cannot browse), `--timeout 900`. Results land in `panel_out/codex.md`, `panel_out/antigravity.md`, `panel_out/panel.json`.
3. **Form Claude's own view first** (briefly, before reading theirs) to avoid anchoring.
4. **Synthesise** with this structure:
   - **Agreement:** points all models share. Higher confidence, but shared training data can share errors; still verify anything material.
   - **Disagreement:** each conflict, who said what, and how it was resolved (web source, file check, test run, calculation). Unresolved → say so.
   - **Unique insights:** valuable points only one model raised.
   - **Rejected:** claims found wrong, with the reason.
   - **Final answer** with attribution ("Codex and Gemini both…", "only Gemini raised…").
5. **Verify before stating as fact.** Helper output is a hypothesis, never evidence. Check facts, numbers, URLs and code claims yourself; cite real sources, not "the panel said".

## Diversity tactics (optional)
- **Role split:** give each helper a different stance (e.g. Codex = optimist/builder, Gemini = sceptic/red team) using `--helpers codex` and `--helpers antigravity` runs with different briefs.
- **Blind scoring:** ask each to score options on the same rubric, then compare spreads; gaps > 2 points on a 10-point scale flag where evidence is needed.
- **Effort ladder:** start `--effort low` to brainstorm; rerun only the contested point at `high`.

## Failure handling
If one helper fails (not installed, signed out, quota hit), continue with the other and say so. If both fail, do the task in Claude. Never retry endlessly.

## Golden example
See `examples/golden-panel-example.md`: a real run (two models, 7–12 seconds) on segmenting a trial-balance-to-financial-statements tool, with the model outputs verbatim and a model synthesis that verifies the contested claim.
