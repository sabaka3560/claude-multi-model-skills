# PASS scoring rubric (load when scoring finalists)

Score each dimension independently on 0–10 using anchors 0, 2, 5, 8, 10; interpolate integers only with explicit justification. `0` = evidence that feasibility is effectively absent (not missing data). Unknown = `null`. Record supporting and opposing evidence IDs, rationale and confidence for every dimension.

| Score | Pain (P): urgency, cost, frequency | Access (A): feasible acquisition | Speed (S1): conversion + time-to-value | Spread (S2): repeatable organic diffusion |
|---:|---|---|---|---|
| 0 | No meaningful job/problem | No lawful/feasible route | Cannot adopt with current offering | No plausible sharing/referral path |
| 2 | Minor occasional annoyance; good substitutes | Fragmented audience, strong gatekeepers | Major migration/approvals; slow value | Private isolated workflow; little referral incentive |
| 5 | Recurring material friction; some active workarounds | Identifiable audience with plausible channels, untested | Plausible adoption in weeks with moderate friction | Identifiable peer network or sharing mechanism, untested |
| 8 | Frequent costly or urgent problem; active search/spend | Reachable concentrated buyers; credible or tested low-friction route | Rapid decision/onboarding and measurable value relative to sales model | Credible evidence of repeated referrals, sharing or strong peer recommendations |
| 10 | Critical unresolved problem; demonstrable budget, cost or consequences | Repeatable direct channel demonstrated with relevant buyers at viable effort | Repeatably rapid committed conversion, activation and value realisation | Demonstrated repeatable organic acquisition with measurable conversion |

## Questions per dimension
- **Pain:** How often? Cost in time, money, risk, lost revenue? Who feels it, what triggers action, is budget allocated, what do they do today? Pain unrelated to the product's core outcome does not count.
- **Access:** Where exactly are buyers reachable? Concentrated? Can this team legally and credibly reach them? Affordable and repeatable? Followers/list size are not conversions.
- **Speed:** Track time to decision, commitment/payment, implementation, first value and repeat use separately. Fast signup ≠ fast value. Judge against the actual sales motion and runway; don't auto-penalise enterprise if the team can afford the cycle. Use an explicit timeframe target.
- **Spread:** What makes users tell peers, share an artifact, invite collaborators or refer a buyer? Who receives it, why care, how do they convert? Separate in-account collaboration from new-account acquisition. Community size and TAM are not spread. Privacy-sensitive products can spread through trusted channels.

## Evidence calibration
- **High:** direct, relevant, current, independently corroborated, or representative first-party behavioural data; contradictions addressed.
- **Medium:** limited direct evidence or several independent proxies with reasonable fit; key assumptions remain.
- **Low:** indirect, stale, self-selected, single-source, or unresolved conflict.
- **Unknown:** no basis → `null`.
- 8–9 need strong positive evidence (direct behaviour or independent triangulation). 10 only for the demonstrated anchor; never from marketing copy.

## Weights, intervals, confidence (computed by `scripts/pass_score.py`)
- Default early-stage weights: Pain 35%, Access 25%, Speed 25%, Spread 15%. User weights override (non-negative, sum to 1; document why).
- `PASS = 10 × (wP·P + wA·A + wS·S1 + wSp·S2)` → 0–100.
- Heuristic sensitivity interval per dimension: ±1 high, ±2 medium, ±3 low, clipped to [0,10]; unknown = [0,10]. Widen (pass `"width"`) when evidence conflicts. These are scenario bounds, not statistical CIs.
- Point score is `null` if any dimension is unknown; never substitute a midpoint or renormalise. Report coverage = sum of weights of known dimensions.
- Overall confidence: **high** only if P and A are high, all dimensions ≥ medium, no unknown gate; **low** if P or A is low/unknown, any gate unknown, or ≥2 dimensions low/unknown; else **medium**.
- Sensitivity scenarios: default, equal (25/25/25/25), urgency-first (45/20/25/10), distribution-first (30/35/20/15), plus any user scenario. Report rank reversals and overlapping bounds. Never use false-precision decimals to settle a close race.

## Feasibility gates (pass / fail / unknown, with evidence)
1. `product_fit` – product solves the essential job now or within the declared MVP horizon.
2. `buyer` – a real buyer/payer has economic motivation and authority (or a defined non-commercial success condition).
3. `constraints` – legal, security, technical, privacy and distribution constraints fit resources.
4. `economics` – acquisition and delivery plausibly work within budget/runway (unknown if inputs absent).

Fail = exclude from the current beachhead (not forever). Unknown = provisional. Investigate Pain or Access < 5 before recommending. Strong Spread never compensates for an impossible product or unreachable buyer.

## Decision labels
`recommend_for_validation` | `provisional` | `deprioritize` | `insufficient_evidence`

Recommend only if: all gates pass, P ≥ 7, A ≥ 6, score ≥ 70, confidence medium/high, leads in ≥ 3 of 4 standard scenarios, no unresolved material contradiction. Margins < 5 points or overlapping bounds need a stated tie-break or a parallel discriminating test. Tie-break order: stronger pain evidence → actual access → cheaper test → speed. Use interval dominance with unknowns only when one lower bound exceeds another's upper bound. Never manufacture a winner; if none qualifies, name a provisional research priority.
