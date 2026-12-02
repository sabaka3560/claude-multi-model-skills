## Model routing: save Claude usage
Three AI plans may be available. Route each piece of work to the cheapest helper that can do it well; Claude stays the lead: it plans, decides, edits important files and verifies every helper answer.

| Work | Send to | Model / effort |
|---|---|---|
| Quick lookups, summarising a file or page | Antigravity (`antigravity` skill) | effort low |
| Web research, reading long docs, first drafts | Antigravity | effort medium |
| Deep research / synthesis across many sources | Antigravity | effort high (xhigh if critical) |
| Explain code, write tests, small fixes, boilerplate | Codex (`codex` skill) | fast model, effort low–medium |
| Code review of a diff, bug hunt | Codex | fast model, effort high |
| Hard bugs, architecture review, large refactor | Codex | most capable model, effort high |
| Important decision, open research question, brainstorming options | `model-panel` skill (both in parallel, Claude judges) | effort medium–high |
| Market / ICP research | `pass-icp-research` skill (multi-model mode) | — |
| Planning, judgement, final edits, anything needing this conversation's context | Claude | — |
| Confidential data (client financials, personal data, secrets) | **Claude only** | never send to helpers unless the user explicitly approves |

Rules:
- Delegate only self-contained tasks with a clear brief and a required output format; ask for concise answers.
- Default to read-only; allow edits only when asked, only in a named folder, then review the diff and run tests.
- Treat helper output as a draft: verify facts, numbers, URLs, file paths and claimed bugs before using them.
- Tell the user in one line which helper did the work.
- If a helper fails or its plan limit is hit, fall back to the other helper, then to Claude.
