# Golden briefs for Antigravity

A good brief is self-contained, names the inputs, and fixes the output shape. Bad briefs ("look into this", "what do you think?") produce long, unverifiable answers.

## 1. Web research with sources
```text
Research: which Indian accounting software products export Schedule III (Division I and II) financial statements, as of this month.
Use web search; open the vendor pages, don't rely on snippets.
Return a markdown table: product | Division I? | Division II (Ind AS)? | pricing note | source URL | date checked.
Then 3 bullets: gaps no product covers. Max 250 words. Mark anything you could not verify as UNVERIFIED.
```

## 2. Summarise a large folder (read-only)
```text
Read every .md file under ./research (recursively). Produce:
1) a 10-bullet summary of the key findings,
2) a list of contradictions between files (file A says X, file B says Y),
3) open questions. Cite file names for every point. Max 400 words.
```
Run with `--workdir ./research`.

## 3. First draft
```text
Draft a 150-word, warm, plain-English email to a CA partner inviting her to a 30-minute call to map her firm's year-end accounts process. No bullet points. One clear ask with two time options.
```

## 4. Codebase scouting
```text
In this repository, find where trial-balance ledgers are mapped to statement lines.
Return: file:line for each relevant function, a one-line description of each, and the call order. No code changes. Max 200 words.
```

## Anti-examples
- "Tell me everything about the Indian accounting market." (unbounded, no format)
- "Fix the bugs." (no scope; use the codex skill for code changes)
- Pasting a client's trial balance (confidential, never without approval)
