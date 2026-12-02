# Golden walk-through: PASS in multi-model mode (Quick mode)

Product: a tool that turns an ERP trial balance into Schedule III financial statements for Indian CA firms. Goal: first 10 paying firms.

Steps 1–3 use a **real** panel run and one **verified** source. Step 4's scores are **illustrative** (to show the scorer and write-up), not research findings. A real run would fill the evidence ledger first.

## 1. Frame (Claude)
*When a client's final trial balance arrives near the signing deadline, an audit team at a small CA firm needs Schedule III statements and notes because manual Excel mapping takes days and invites errors; today they reuse last year's workbook; this product may cut preparation time and catch tie-out errors.*
Failure modes: (a) free alternatives are good enough, (b) firms distrust automated mapping, (c) disclosures remain manual so the time saved is small.

## 2. Wave B: blind segments from the panel (real run)
`panel.py --effort low` (Codex 11.9 s, Gemini 7.2 s). Full verbatim output: `../../model-panel/examples/golden-panel-example.md`.
Merged and deduped into 5 candidates:
| ID | Segment | Found by |
|---|---|---|
| S1 | Statutory-audit teams at year-end, private companies on Tally | both |
| S2 | First-year engagements with an unfamiliar chart of accounts | Codex only |
| S3 | Ind AS (Division II) companies audited by mid-size firms | Claude (gap analysis) |
| S4 | Multi-entity groups needing consolidation | both (different framing) |
| S5 | Tax-audit clients crossing the statutory-audit threshold | Gemini only |

## 3. Adversarial check → one verified fact
Both models named a strong status quo: firms' own Excel mappings (Codex) and software exports (Gemini). Claude verified: Tally's help centre documents a free Schedule III Division I add-on for TallyPrime 7.1+, without Ind AS Division II or consolidation.
Ledger row:
`E01 | Schedule III for Division I – FAQ | https://help.tallysolutions.com/schedule-iii-for-division-i-faq/ | Tally Solutions | n.d. | 2026-12 | S1,S3,S4 | Pain(−), gates | Free Division I statements inside TallyPrime; no Ind AS, no consolidation | − for S1, + gap for S3/S4 | direct | vendor page (capabilities, not outcomes)`

Consequence: S1's pain is now relative to a free baseline. S3 and S4 have real gaps, but the current product fails `product_fit` for them (no Ind AS module, no consolidation yet).

## 4. Score and compute (illustrative scores)
`python scripts/pass_score.py examples/illustrative-scores.json --table`
```text
Segment      Score          Bounds  Cover%  Conf    Wins  Verdict
S1            67.0    [45.5, 88.5]   100.0  low        4  provisional (a gate is unknown)
S2            62.5    [38.5, 86.5]   100.0  low        0  provisional (a gate is unknown)
S5            62.0    [34.5, 89.5]   100.0  low        0  provisional (a gate is unknown)
S3            60.5    [36.5, 84.5]   100.0  low        0  deprioritize (a feasibility gate failed)
S4            null    [20.0, 82.5]    85.0  low        0  deprioritize (a feasibility gate failed)
```
Flags (from the script): S1 vs S2 near tie (< 5 points) with overlapping bounds; S2 vs S5 near tie.

## 5. Write-up (how the verdict should read)
- **Verdict:** no segment reaches `recommend_for_validation`. S1 is the **provisional research priority**: it leads in all 4 weighting scenarios. Its lead over S2 is under 5 points with overlapping bounds, so run a **discriminating test**, not a declaration.
- **Why not higher:** economics gate unknown (willingness to pay against a free Tally add-on); confidence low (little direct evidence yet).
- **Strategic implication:** S3 and S4 fail product fit *today* but are where competitors are weakest. Re-score after the Ind AS / consolidation modules ship.
- **Next tests (14 days):** 10 discovery interviews split S1/S2, asking about the last year-end close (hours, rework, what they use now, whether the Tally add-on was tried). Plus a paid-pilot offer to 5 firms at a stated price (threshold: ≥ 2 commitments) to resolve the economics gate.
- **Research log:** panel members' contributions noted (S2 from Codex, S5 from Gemini); no panel claim entered the ledger without verification.
