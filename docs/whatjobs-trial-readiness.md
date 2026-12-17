# WhatJobs controlled trial (draft; disabled by default)

**Do not merge, migrate or enable before owner approval and written supplier commercial confirmation.**
The separate staging workflow never deploys or commits a website change. It runs only on main with both
`ONTAP_WHATJOBS_TRIAL_ENABLED=true` and `ONTAP_WHATJOBS_COMMERCIAL_APPROVED=true`.
Set `ONTAP_WHATJOBS_MAX_LIVE` to 250 initially, then separately approve 500 and 750 after reviewing the
verified results. No automatic increase or unrestricted release. A full feed release needs a separate
full-feed performance/selection/retention test and explicit approval.

1. Apply migration 007 to the verified Production Neon database only after approval; grant
   the existing least-privilege daily writer SELECT and INSERT on `ontap_shadow.whatjobs_duplicate_decisions`.
   No automatic production DDL, no production credential in isolated regression.
2. Stage after the normal JobG8 receipt. The workflow reads today's exact master read-only, runs current
   selectors, checks the master again under the JobG8 advisory lock, writes selected rows and individual
   duplicate decisions, then transfers only selected display records and scope ID lists in a one-day artifact.
   No raw feed or rates in an artifact. Retain duplicate decisions permanently; do not purge them.
3. The ordinary publisher does not wait for staging. Once enabled it consumes a ready candidate only if
   it matches today's exact JobG8 scope inventory; otherwise publish normally without WhatJobs.
   The proposed secondary supplier work is built in a temporary copy, reruns city derivation and canonical
   generation, and must preserve every incumbent ID/payload/alias and increase the canonical total by the
   exact receipt count before promotion. Existing PR411 reports and first-seen ledger then run unchanged.
4. Existing verified deployment is the only route to publication-status reconciliation, with the WhatJobs
   records updated independently of the JobG8 records. Existing JobG8-only email eligibility is unchanged.
5. Retain the existing 200 Pacific-day limit, deletion queue, protected part-time priority and JobG8 priority.
   WhatJobs URL updates cannot exceed ten daily attempts within the existing combined non-JobG8 allowance.
   No supplier name added to visitor-facing display; existing internal source attribution is preserved.

Initial feed selection is deliberately bounded and deterministic (240 candidates per core family at
250 cap; scales to 480/720 per family). Previously published WhatJobs rows that are still present, fresh, and selector-approved are considered first after all dedupe checks, to avoid needless churn during the ramp. A feed under 5,000 rows or a fall of more than half from the previous accepted feed is treated as a supplier-only outage. An eligible shortfall produces fewer records, never fabricated
vacancies. The same-date receipt is immutable; changed same-date feed packages fail closed. A deterministic independent sample of up to 50 accepted rows is audited daily for title-variant matches, with additional flags recorded as review evidence, not automatically excluded. Missed
duplicate review flags and withheld evidence are available for periodic sample audits. Raw archive access
remains separately permission-controlled; current master readback is the production dedupe input.
Before permission to go live, verify seller compensation and consent for live trial, test the actual
publisher/Neon round-trip and failure isolation, review retention/storage growth and check production role
privileges. No production environment or schedule is changed by this draft.

## Visual-review corrections (16 December)
Family discovery is not final approval. The WhatJobs-only final gate reapplies owner language/title exclusions, conservative management/seniority review, regional salary review and existing salary range/part-time handling. It holds explicit location conflicts and observed feed junk/truncation rather than rewriting employer text. Same-provider factual matches and high-confidence (>=92% normalized three-word shingle similarity) same-advertiser/title cross-town templates are held with matched identity, evidence type and score when applicable. Legitimate separate vacancies can be reviewed later; no arbitrary Placements24 quota is imposed. The sample is widened to improve eligible coverage. No production selection code changed.

Owner visual review accepted promotional video editing, creative content production and marketing content writing under Marketing, subject to the existing rules. These roles were already selected in the revised preview; no broad title override is added. Explicit candidate-funded training/course adverts are excluded before sampling; genuine paid apprenticeships and employer-funded training remain eligible. The quality hold is reported separately.
