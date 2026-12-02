# Search waves, query bank and source guide

## Query patterns (adapt to real customer language; not exhaustive)
```text
[segment] [job] "manual" OR "spreadsheet" OR "hours"
[segment] [problem] "frustrating" OR "workaround" OR "alternative"
[segment] [problem] "looking for" OR "recommend" OR "switching"
site:reddit.com [workflow] [problem]
[competitor] reviews [segment] complaints pricing alternatives
[segment] [workflow] job description OR RFP OR procurement OR tender
[segment] [tool category] pricing implementation onboarding security
[segment] association OR community OR directory OR event [location]
[segment] [workflow] template OR share OR referral OR integration
[segment] [problem] "not worth" OR "good enough" OR "cancelled" OR "shut down"
"[competitor]" "we switched" OR "migrated from" OR "moved away"
```

## Source fit
| Claim | Best source | Treat as directional |
|---|---|---|
| Product capability, policy, list price | Official docs/pricing pages (dated) | Vendor outcome claims |
| Market counts | Government registries, filings, regulator statistics | Analyst TAM headlines |
| Pain and workarounds | Independent practitioner posts, reviews (positive and negative), support forums, job ads | Self-selected testimonials |
| Buying process | RFPs/tenders, procurement portals, implementation docs, job descriptions | Sales-page "go live in a day" |
| Reach | Actual channel tests, active community rules and activity | Follower counts |
| Spread | Observed referral/sharing mechanics, integration marketplaces, template galleries | Viral anecdotes |

Syndicated/duplicated claims are one source family. Check publication vs event date. Label blocked sources inaccessible; never bypass restrictions.

## India-specific sources (use when geography includes India)
- **Counts & registries:** MCA company master data (mca.gov.in), Udyam/MSME registration statistics (udyamregistration.gov.in, msme.gov.in dashboards), GSTN statistics, DPIIT startup registry (startupindia.gov.in), RBI publications/databases (dbie.rbi.org.in), NPCI UPI ecosystem statistics (npci.org.in), SEBI/AMFI for financial products, ICAI membership/firm stats for CA-market questions, data.gov.in.
- **Demand & pain:** r/india, r/IndiaInvestments, r/developersIndia, r/StartUpIndia, CAclubindia/TaxGuru forums for accounting, Quora India, Google Play/App Store reviews (filter India), Twitter/X complaints, consumer complaint sites (consumercomplaints.in, National Consumer Helpline data), LinkedIn posts by practitioners.
- **Commercial reality:** IndiaMART/TradeIndia listings and price ranges, GeM (gem.gov.in) and CPPP tenders, Naukri/LinkedIn job ads revealing manual workflows and budgets, Tracxn/Inc42/YourStory/Entrackr for competitor funding (treat as directional).
- **Access & spread:** industry associations (NASSCOM, FICCI, CII, sectoral trade bodies, local merchant/vyapari associations, CA study circles/ICAI branches), WhatsApp/Telegram communities (observe only where public and permitted; never scrape or mass-message), regional-language YouTube and Instagram creators, distributor/channel partner networks, kirana/merchant aggregator networks.
- **Language:** search in Hindi and relevant regional languages (and Hinglish) for consumer and small-merchant pain; tier-2/3 behaviour often differs from metros.
- **Regulatory gates:** DPDP Act 2023 + DPDP Rules 2025 (consent, data handling), RBI rules for payments/lending/KYC, TRAI DLT rules for SMS/WhatsApp outreach, sector regulators (IRDAI, SEBI, FSSAI). Treat unclear regulatory status as an `unknown` gate.

## Stopping rule
Stop when two successive targeted waves yield no material change, top uncertainties are investigated, or the user's/tool budget is reached. Keep a compact query log (queries, inspected sources, gaps, stop reason) and report the scope actually completed.
