# Output contract

Default: a concise decision brief, then auditable research. Use consistent units, stable segment IDs, ISO dates where known, `null` for unknowns. Every cited evidence ID must resolve to the ledger. Give concise evidence-based rationales and calculations, not private chain-of-thought.

## Human-readable order
1. **Executive verdict:** beachhead hypothesis, confidence, why now, key caveat, next decision.
2. Product facts, assumptions, research scope and limits (mode, sources inspected, gaps).
3. Segment landscape: all candidates with rejection reasons.
4. Ranked PASS table: P / A / S1 / S2, score or null, bounds, coverage, confidence, gates, verdict; finalist detail, sensitivity scenarios, rank reversals, contradictions (paste `pass_score.py --table` output).
5. Recommended ICP + anti-ICP, acquisition channels, positioning hypothesis, competitor/status-quo map, economics if supported.
6. Validation roadmap (experiment cards with thresholds), PMF status, open questions.
7. Evidence ledger and compact research log.

Optional deliverables when asked: an Excel scorecard (segments × dimensions with evidence IDs), a one-page pitch-ready summary, or slides — all must keep the same numbers and caveats.

## Evidence ledger row
`evidence_id | source_title | URL or internal ref | publisher | published/event date | accessed date | segment_id | PASS dimension | observation | polarity (+/-/mixed) | directness | limitations`
Mark "observed" only if actually inspected. For internal data include cohort, period, n and denominator; never expose personal data.

## Machine-readable JSON (when requested: one valid JSON object, no fences or prose)
```text
{
  schema_version: "1.1", as_of: ISO-date, mode: "deep"|"quick"|"focused"|"hypothesis-only",
  product: {summary, stage, objective, geography, assumptions: string[]},
  research: {queries: string[], inspected_source_count: integer, coverage_gaps: string[], stop_reason: string},
  weights: {pain, access, speed, spread},
  segments: [{id, label, inclusions: string[], exclusions: string[], jtbd, trigger, buyer,
              alternatives: string[], shortlisted: boolean,
              dimensions: {pain: Dimension, access: Dimension, speed: Dimension, spread: Dimension} | null,
              score: number|null, lower: number|null, upper: number|null, coverage_pct: number|null,
              confidence: string,
              gates: [{name, status: "pass"|"fail"|"unknown", evidence_ids: string[], rationale}],
              verdict, rejection_reason: string|null}],
  sensitivity: [{scenario, weights, ranks: [{segment_id, score: number|null}]}],
  recommendation: {segment_id: string|null, verdict, rationale, risks: string[], evidence_ids: string[], next_decision},
  icp: object|null, competitors: object[], economics: object|null,
  experiments: [{id, segment_id, hypothesis, method, sample, metric, threshold, timebox, effort, decision_rule}],
  pmf: {status: string, metrics: object|null, caveats: string[]},
  evidence: [{id, title, url: string|null, internal_ref: string|null, publisher, published_at: string|null,
              accessed_at: string|null, segment_ids: string[], dimensions: string[], observation, polarity,
              directness, limitations}],
  limitations: string[]
}
Dimension = {score: integer|null, lower: integer, upper: integer, confidence: "high"|"medium"|"low"|"unknown",
             supporting_ids: string[], opposing_ids: string[], rationale, next_test}
```
Logical contract, not formal JSON Schema: serialise real values, `null` for unknown strings too. Non-finalists may have null dimensions/score; don't rank them as evaluated. For cross-run comparisons keep weights, date, segment definitions and product version, and explain scope changes.

## Worked example (synthetic; never cite as evidence)
Customer-support automation. Candidate A (small e-commerce teams with repetitive tickets): P=8 high, A=7 high, S1=8 med, S2=5 med → **73.0** [59.0, 87.0]. Candidate B (regulated enterprise): P=9, A=3, S1=2, S2=7 → **54.5**, gates unknown → provisional. If A's spread were unknown its point score would be null with bounds [54.5, 91.5]. If security blocked A's core workflow it would be excluded regardless of score. If B had a warm channel and rapid pilots, rescore from evidence rather than stereotype enterprise. Synthetic scores never appear as findings about the user's product.
