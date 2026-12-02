# Golden example: model panel on customer segmentation

Real run on 2 December 2026 (`panel.py --effort low`). Model outputs are reproduced verbatim. They are **model opinions, not market evidence**; the synthesis shows how Claude verifies them.

## Brief sent to both helpers
> You are a market researcher. Product: a tool that converts an ERP trial balance into Schedule III financial statements for Indian chartered-accountant firms. List exactly 4 distinct customer micro-segments (defined by workflow and trigger, not industry). For each: one line with segment | trigger | current alternative. Then one line: the strongest reason this product might NOT be needed. Max 120 words. No preamble.

## Codex (11.9 s, ~3.3k tokens)
- Statutory audit teams drafting client accounts | Final trial balance arrives near the signing deadline | Prior-year Excel workbook with updated mappings
- Outsourced accounting teams delivering annual accounts | Client approves year-end closing entries | ERP export mapped into a firm-standard Excel template
- First-year engagement teams setting up financial reporting | New client hands over an unfamiliar chart of accounts | Manual account classification in Excel
- Group reporting teams preparing subsidiary statutory accounts | Group close is complete and local filing deadlines approach | Corporate reporting pack adjusted manually for Schedule III
- Strongest reason it might be unnecessary | Recurring clients already have reusable Excel mappings, while disclosures and audit judgments still require manual work.

## Antigravity / Gemini (7.2 s, ~11.6k tokens)
1. Statutory audit teams | Year-end audit close for private limited clients | Manual Excel VLOOKUP/Pivot mapping from Tally/Zoho
2. Multi-entity CFO advisory practices | Monthly/quarterly group consolidation & board reporting | Custom Excel templates + manual intercompany eliminations
3. Tax-audit-to-statutory-audit upgraders | Client crosses Companies Act audit/turnover thresholds | Outsourcing to junior articles or ad-hoc Word/Excel formatting
4. Newly incorporated startup retainers | First annual MCA/ROC filing deadline | Copying prior-year Schedule III templates and re-keying balances

Strongest reason NOT needed: TallyPrime, Zoho Books, and ERP plugins already export near-compliant Schedule III formats, and firms distrust black-box mapping over auditable Excel workpapers.

## Model synthesis (Claude as judge)
**Agreement:** statutory-audit teams at year-end are the obvious first segment; the incumbent alternative is Excel mapping workbooks. Both flag that judgement-heavy disclosures stay manual.

**Disagreement → resolved:**
- *Main threat.* Codex: firms' own reusable Excel mappings. Gemini: accounting software already exports Schedule III. Verified: Tally's help centre documents a free Schedule III Division I add-on for TallyPrime 7.1+ (help.tallysolutions.com/schedule-iii-for-division-i-faq/), with listed limits (no Ind AS Division II, no consolidation). **Both are right and compound:** Division I output from Tally is now a free baseline, so differentiation must come from Ind AS, consolidation, multi-client batch and deep checks.
- *Group work.* Codex frames it as subsidiary statutory accounts; Gemini as monthly CFO consolidation. Kept as two separate segments (different trigger and cadence).

**Unique insights:** Gemini's "tax-audit-to-statutory-audit upgraders" (a clean threshold trigger) and "first ROC filing" startups; Codex's "first-year engagement with an unfamiliar chart of accounts" (where auto-mapping saves the most time).

**Rejected:** none outright; Gemini's "near-compliant" is accurate only for Division I.

**Next step:** score these 6 merged segments with PASS (`pass-icp-research`), treating the Tally add-on as the status-quo alternative.
