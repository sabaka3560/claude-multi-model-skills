# Claude multi-model skills

Agent Skills for **Claude Code** that turn one assistant into a small team:

- **Claude** leads: plans, judges, edits and verifies.
- **OpenAI Codex** handles code reviews, bug hunts, tests and refactors.
- **Google Antigravity (Gemini)** handles web research, long reading and drafts.
- The **model panel** asks Codex and Gemini the same question in parallel and has Claude reconcile the answers.
- **PASS ICP research** uses all of the above for MBA-grade, evidence-backed customer and market research.

Helpers run on **your own** ChatGPT/OpenAI and Google AI plans through their **official CLIs**, so heavy reading and research stop eating your Claude usage.

| Skill | What it does | Needs |
|---|---|---|
| [`antigravity`](skills/antigravity/SKILL.md) | Delegates research, summaries and drafts to Gemini via `agy -p` (headless) | `agy` CLI, signed in |
| [`codex`](skills/codex/SKILL.md) | Delegates code work to `codex exec` with a read-only sandbox by default | `codex` CLI, signed in |
| [`model-panel`](skills/model-panel/SKILL.md) | Parallel independent answers from Codex and Gemini; Claude reports agreement, disagreement, verification and the final answer | one or both CLIs |
| [`pass-icp-research`](skills/pass-icp-research/SKILL.md) | Finds and ranks ideal customer profiles with PASS (Pain, Access, Speed, Spread), with exact scoring maths, an evidence ledger, sensitivity analysis and a validation plan; multi-model mode included | Python 3; web search recommended |

## Install
```bash
git clone https://github.com/sabaka3560/claude-multi-model-skills.git
cd claude-multi-model-skills
python install.py --routing      # skills -> ~/.claude/skills, routing rules -> ~/.claude/CLAUDE.md
python install.py --check        # confirm agy / codex are installed and signed in
```
Skills install at user level, so they work in every project. Then talk to Claude normally:
- "Find the ICP for my product using PASS"
- "Ask all models: should we use a job queue or a batch CLI?"
- "Use codex to review my diff"
- "Use antigravity to research X with sources"

With `--routing`, Claude also delegates suitable work on its own. Saying "use codex" or "use antigravity" always forces it.

Requirements: Python 3.9+, [Claude Code](https://code.claude.com), and optionally the [Antigravity CLI](https://antigravity.google) and [Codex CLI](https://developers.openai.com/codex), each signed in once.

## How the multi-model flow works
```text
User question
   └─ Claude writes one self-contained brief
        ├─ Codex  (codex exec, read-only)  ─┐  run in parallel,
        └─ Gemini (agy -p, plan mode)      ─┘  blind to each other
   └─ Claude: own view first → agreement / disagreement / unique / rejected
        └─ verifies contested claims (web, files, tests) → final answer with attribution
```
See a real run: [`skills/model-panel/examples/golden-panel-example.md`](skills/model-panel/examples/golden-panel-example.md) and the PASS walk-through [`skills/pass-icp-research/examples/golden-multimodel-run.md`](skills/pass-icp-research/examples/golden-multimodel-run.md).

## Quality and tests
- `tests/test_pass_score.py`: golden tests for the PASS scorer, hand-calculated from the formula (worked example, scenarios, unknowns, gates, ties, custom weights, interval widening).
- `tests/test_helpers.py`: CLI help, panel error handling, frontmatter validation, plus **live** tests (`RUN_LIVE=1`) that call the real Antigravity and Codex CLIs, including a long prompt routed via file and a two-model panel.
```bash
pip install pytest pyyaml
python -m pytest -q                    # offline
RUN_LIVE=1 python -m pytest -q         # also calls the real CLIs (uses your quota)
```

## Safety and terms
- **Confidential data stays with Claude.** Every skill refuses to send client financials, personal data or secrets to helpers unless the user explicitly approves.
- **Read-only by default.** Edits only when asked, only inside a named folder, followed by diff review and tests.
- **Helper output is a draft, never evidence.** Claude verifies facts, numbers, URLs and code claims before using them.
- **Official runtimes only.** The helpers call the unmodified `agy` and `codex` binaries with the user's own sign-in. They never extract or reuse auth tokens, or share or pool access.
  - Antigravity's terms (updated 1 Dec 2026) allow calling its official runtime from another harness, including headless and as a subagent.
  - OpenAI recommends API keys for shared or CI automation.
  - Check the current terms of your own plans; they take precedence over this README.

## License
MIT. See [LICENSE](LICENSE). PASS is a custom operationalisation; methodological references are listed in its SKILL.md.
