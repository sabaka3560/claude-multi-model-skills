# Golden briefs for Codex

## 1. Review a diff
```text
Review the uncommitted changes in this repository (run `git diff`).
Report only real problems: correctness bugs, security issues, broken edge cases, missing error handling.
Format each as: file:line | severity (high/medium/low) | problem | suggested fix.
Most severe first, max 10 items. If nothing is wrong, say "No issues found". No style nitpicks.
```
`--sandbox read-only --effort high`

## 2. Bug hunt with reproduction
```text
Bug: exporting the PDF returns HTTP 501 on machines without Chrome.
Find the cause in this repo. Return: root cause (file:line), why it happens, a minimal fix as a unified diff, and how to test it. Do not edit files.
```

## 3. Write tests (allowed to edit)
```text
Add pytest tests for app/engine.py: TB parsing (header detection, Dr/Cr suffixes, GL rows with sub-ledgers), and the balance-sheet balancing check.
Put them in tests/test_engine.py, use small in-memory fixtures, run pytest, and report the pass/fail summary.
```
`--sandbox workspace-write` and review the diff afterwards.

## 4. Architecture second opinion
```text
Read README.md and app/. We need to process 25 companies in parallel. Compare: multiprocessing batch CLI vs a job queue (RQ/Celery) vs Postgres-backed queue. Recommend one for a 1-3 person team with reasons, risks, and a 5-step migration. Max 300 words.
```
`--model gpt-6.2-astra --effort high`

## Anti-examples
- "Make the code better." (no scope or definition of done)
- Write access without a named folder and a review step afterwards.
- Including secrets, `.env` files or client data in the brief.
