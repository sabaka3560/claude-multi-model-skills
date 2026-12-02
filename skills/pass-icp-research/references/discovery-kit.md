# Validation kit: experiments, interview guide, outreach, PMF

## Experiment card (every test)
`hypothesis | segment | method | sample/denominator | metric | success threshold | timebox | budget/effort | decision rule (continue / pivot / stop)`
Set thresholds before testing; label defaults as hypotheses, not industry benchmarks. Separate commitments from compliments. Target the biggest rank-changing uncertainty first, then rerank.

| Dimension | Test | Measure |
|---|---|---|
| Pain | 10–15 discovery interviews per priority segment where feasible | Last occurrence, workflow, cost, fixes tried, budget owner; negative cases recorded |
| Access | 1–2 legitimate channels, small relevant cohort, consent-compliant outreach | Delivered → qualified replies → booked conversations, cost per conversation |
| Speed | Real MVP, concierge test, paid pilot or LOI | Qualified→commitment rate, activation, time-to-first-value, repeat use |
| Spread | Observe real invites/referrals | Recipient conversion, source-attributed signups, prompted vs organic |
| Economics | Real price offer / pre-order when authorised | Acceptances, refusals and reasons, cost to deliver |

## Discovery interview guide (Mom-Test style: past behaviour, no pitching)
1. "Walk me through the last time you had to [job]. When was it?"
2. "What did you do, step by step? Which tools or people were involved?"
3. "How long did it take? What did it cost — time, money, mistakes?"
4. "What have you tried to fix it? Why did you stop / keep using that?"
5. "Who else is affected? Who decides on spending for this?"
6. "What happens if it's not done or done wrong?"
7. "Is there budget for this today? What do you pay for now?"
8. "Who else should I talk to who deals with this?" (referral = spread signal)
Avoid: "Would you use…?", "Do you like…?", hypothetical futures, leading descriptions of the product. Record exact phrases (they become positioning language) and every "this isn't a problem for me".

## Outreach templates (only with explicit user approval; respect consent, TRAI DLT and platform rules)
**Peer/community post:** "I'm researching how [role] handle [job] — not selling anything. If you've dealt with [specific trigger] recently, I'd love 15 minutes to hear how you handle it. Happy to share what I learn."
**Direct note to a relevant professional:** "Hi [name], I'm studying how [segment] manage [job]. Your [public post/listing] suggests you deal with this. Could I ask you 4–5 questions about the last time it happened? No pitch."
Never send automatically, never mass-message, never use harvested personal contacts.

## PMF (separate from PASS)
For a live product with meaningful core use, optionally ask the Sean Ellis question: "How would you feel if you could no longer use this product?" (very / somewhat / not disappointed / N/A). Report very-disappointed share among applicable respondents, N/A and non-response separately, cohort and n. ≥40% is a directional benchmark, not proof; small n (e.g. 4/10) is highly uncertain — show a Wilson interval if useful. Triangulate with cohort retention, repeat paid use, churn, willingness to pay and organic referrals. Pre-launch: PMF is "untested". Never infer PMF from PASS score, competitor revenue, waitlists, interviews alone or synthetic users.

## Wilson interval (95%)
`p̂ = k/n; z = 1.96; centre = (p̂ + z²/2n)/(1 + z²/n); half = z·sqrt(p̂(1−p̂)/n + z²/4n²)/(1 + z²/n)`
