# WhatJobs Apply-link trial (approved 28 December 2026)

Scope: WhatJobs only; all other suppliers retain their existing Apply anchor and tracking.
The two vacancy-page controls and detailed-list control pass no WhatJobs tracking URL
to the client. Native POST opens the current published supplier destination in a new
tab with one activation; the server returns a 303 and never requests the external URL.
No GET redirect, no client-side supplier URL, no extra user confirmation. This prevents
passive link extraction/prefetch, not deliberate form automation.

Measurement: Baseline 19–23 December: 223 foreign clicks reported by WhatJobs;
21–27 December GA4 recorded one WhatJobs Apply event. The GA4 link_url and
destination_url parameters for the trial now contain the provider origin rather
than the per-vacancy tracking link; continue filtering by whatjobs.com and use job_id
for vacancy reconciliation. The WHATJOBS_APPLY_RELEASE log counts released valid
redirects, not billed clicks. Compare seven full days after deployment with pre-trial
WhatJobs dashboard foreign/nonbillable and UK/paid clicks, GA4 apply_click and
apply_onward_click, and error rates where available. Do not identify bots simply
from country. No JobG8 change or broad crawler restrictions.
