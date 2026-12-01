# Ontap daily job review

> **NOT READY TO REVIEW — waiting for: NEJobs, VONNE, Teaching Vacancies, NHS Jobs**
> Do not start reviewing yet. Rebuild this review after those source refreshes complete.

review_date: 2026-12-01
generated_at: 2026-12-01T09:00:49+00:00

**234 job(s) await a human decision; 0 already answered (234 review rows).**

Edit only each `action:` line:
- `action: sel` (or `action: select`) = include the vacancy.
- `action: exc` (or `action: exclude`) = reject the vacancy.
- Leave `action:` blank while you are still deciding it.
- Up to 15 unresolved/bad action rows per source are fail-closed at job level: those jobs are withheld and flagged while the rest of that source can continue.
- More than 15 unresolved/bad action rows in one source isolate that source from the run; they do not block other clean sources.
- Unchanged decisions are remembered by the source pipelines; they should not keep returning here.
- If the vacancy facts change, its fingerprint changes and it must be reviewed again.

## Source status

| Source | Status | Review date | Needs review | Note |
|---|---|---|---:|---|
| JobG8 | OK | 2026-12-01 | 234 | — |
| NEJobs | STALE | 2026-09-18 | 0 | — |
| VONNE | STALE | 2026-11-30 | 0 | — |
| Teaching Vacancies | STALE | 2026-11-30 | 0 | — |
| NHS Jobs | STALE | 2026-11-30 | 0 | automatic Tier A/B publish; NHS POSS stays in the NHS-specific review and is optional |

> **Attention:** one or more active source reviews are stale or missing. Those sources contribute no jobs to this file and must not be treated as zero inventory.

## JobG8 — 234 to review

---
action:
POSS | JobG8 | Bedfordshire | Bedfordshire | £35000 - £37000 per year (Benefits) | Credit Control & Billing Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225865960
title: Credit Control & Billing Manager
employer: 
location: Bedfordshire
region: Bedfordshire
salary: £35000 - £37000 per year (Benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 2ae1e5a97dd84ab99f5bed69c77e1d4265e825534b5748f7833ee6317142a52d
---

---
action:
POSS | JobG8 | Bedfordshire | Bedfordshire | £30000 - £33000 per year | Payroll Manager (Part-time)
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2421706
title: Payroll Manager (Part-time)
employer: 
location: Bedfordshire
region: Bedfordshire
salary: £30000 - £33000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 5cb80c04053f433e8ca3b00f7c3e86534a01aecf64f661a1d5435fa80e070cb3
---

---
action:
POSS | JobG8 | Berkshire | Berkshire | £14 - £14.5 per hour (dependent on experience) | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225798575
title: Learning Support Assistant
employer: 
location: Berkshire
region: Berkshire
salary: £14 - £14.5 per hour (dependent on experience)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 3a70d654be6ef9d1f945cda6ee481118b92c1b4a5afe1d000c72ce645dbe65c0
---

---
action:
POSS | JobG8 | Berkshire | Berkshire | £43000 - £50000 per year | Route Planner
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225801404
title: Route Planner
employer: 
location: Berkshire
region: Berkshire
salary: £43000 - £50000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: planner; manual review required: annualised upper salary £50,000 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 2f9461d8b848ec50b25ef842514d91885017017e55333aa523ef5329320df601
---

---
action:
POSS | JobG8 | Berkshire | Bracknell | £14 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225807600
title: Learning Support Assistant
employer: 
location: Bracknell
region: Berkshire
salary: £14 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 09690548b49860b152a47c7aef0e812d8d0d96d68c4d26eb73dd11d7f06f9e9a
---

---
action:
POSS | JobG8 | Berkshire | Maidenhead | £32916 - £51048 per year | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225816593
title: Learning Support Assistant
employer: 
location: Maidenhead
region: Berkshire
salary: £32916 - £51048 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 9c6c76feb868b4d25ba5b690c79dd2ecd7036cab3c63116fad59d8efa44297c3
---

---
action:
POSS | JobG8 | Berkshire | Reading | £16 - £18 per hour | Complex Care Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225806109
title: Complex Care Support Worker
employer: 
location: Reading
region: Berkshire
salary: £16 - £18 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: b8b4e536672bff94bbe203fe64ec7ec178ad5e46cefa40a363b074301bdd098c
---

---
action:
POSS | JobG8 | Berkshire | Reading | £19 - £28 per hour | Complex Care Workers
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225473061
title: Complex Care Workers
employer: 
location: Reading
region: Berkshire
salary: £19 - £28 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 1445bdb1e9028e621816f8d191632d81095451f2989a9daff82f12b7d36c659b
---

---
action:
POSS | JobG8 | Berkshire | Reading | £39000 - £45000 per year | HR Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225886335
title: HR Manager
employer: 
location: Reading
region: Berkshire
salary: £39000 - £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 92860134a0bcdc48f486080f008d4fde8f03f8544881bf0d703820492cb3de13
---

---
action:
POSS | JobG8 | Berkshire | Reading | £170 - £190 per daily | Workplace Experience Ambassador / Facilities Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225829984
title: Workplace Experience Ambassador / Facilities Coordinator
employer: 
location: Reading
region: Berkshire
salary: £170 - £190 per daily
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £49,400 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 0cec0938a1e48e36909f229fb81e1c8033e55955869f852c1e9b440d2e7a05fa
---

---
action:
POSS | JobG8 | Berkshire | Slough | £92.59 - £95 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225856884
title: Learning Support Assistant
employer: 
location: Slough
region: Berkshire
salary: £92.59 - £95 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 2922d8a9155a251da7fab7a9f0d3ab135a00c150bf244782105915b652d454c8
---

---
action:
POSS | JobG8 | Berkshire | Slough | £95 - £110 per daily (PAYE) | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225865428
title: Learning Support Assistant
employer: 
location: Slough
region: Berkshire
salary: £95 - £110 per daily (PAYE)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 37eca49cc36a9587ecbb361101f70d7c2bdf8eda6b0f91610becbda7c108145f
---

---
action:
POSS | JobG8 | Bristol & Bath | Bristol | £46,000 - £49,000 per year | Finance Business Partner - Charity
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2210130
title: Finance Business Partner - Charity
employer: 
location: Bristol
region: Bristol & Bath
salary: £46,000 - £49,000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: actual part-time annual earnings over £40k
source_url: 
hub_fingerprint: 6afdadf48f52f7ab37232fb565914b68af95d17b2f6cf6b0300a1b7380b17ad8
---

---
action:
POSS | JobG8 | Bristol & Bath | Bristol | £21 - £24 per hour | HR Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225888790
title: HR Administrator
employer: 
location: Bristol
region: Bristol & Bath
salary: £21 - £24 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - HR administration is transferable unless CIPD or substantial prior expertise is mandatory; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: e666df3ac7bb09e00d8f56b2de8e38509db7371148229a298465373964900864
---

---
action:
POSS | JobG8 | Bristol & Bath | Bristol | £40000 - £45000 per year | HR Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225879121
title: HR Manager
employer: 
location: Bristol
region: Bristol & Bath
salary: £40000 - £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 3b4eb0f0b1ab839accdddc81d1829caab5bbeb999157e0aace0585096139dbba
---

---
action:
POSS | JobG8 | Bristol & Bath | Bristol | £45000 - £50000 per year | Network Services Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225807751
title: Network Services Coordinator
employer: 
location: Bristol
region: Bristol & Bath
salary: £45000 - £50000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £50,000 exceeds regional review point £42,000
source_url: 
hub_fingerprint: ee81df6f956f8cdf643267de376ba41072c372e1e6d022dcb85e084c89238167
---

---
action:
POSS | JobG8 | Bristol & Bath | Bristol | — | School Finance Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2378822
title: School Finance Manager
employer: 
location: Bristol
region: Bristol & Bath
salary: 
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: 805845cf0eab03284e2c8f47d2421314ffa5fc8169eadb932f15b5c8faf7ad52
---

---
action:
POSS | JobG8 | Cambridgeshire | Peterborough | £20 per hour | Credit Controller / Accounts Receivable Analyst
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225834182
title: Credit Controller / Accounts Receivable Analyst
employer: 
location: Peterborough
region: Cambridgeshire
salary: £20 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: credit controller; manual review required: annualised upper salary £39,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: badce92bd41c631f1f8fa71cb810b27dd99b9db07e9023bf62870273860a742f
---

---
action:
POSS | JobG8 | Cambridgeshire | Peterborough | £20 per hour | Credit Controller / Accounts Receivable Analyst
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2459038
title: Credit Controller / Accounts Receivable Analyst
employer: 
location: Peterborough
region: Cambridgeshire
salary: £20 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: credit controller; manual review required: annualised upper salary £39,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 4fd36a6cfa5fbcc8968696530c4ec8e02a429fd76f4fbc20219cab8ea99c7f31
---

---
action:
POSS | JobG8 | Cambridgeshire | Peterborough | £20 - £21 per hour | Credit Controller / Accounts Receivable Specialist
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225840637
title: Credit Controller / Accounts Receivable Specialist
employer: 
location: Peterborough
region: Cambridgeshire
salary: £20 - £21 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: credit controller; manual review required: annualised upper salary £40,950 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 549b1a9010a7c92015fb7d083a2efdf283c20e1b0469e13b19d5a1e011aae507
---

---
action:
POSS | JobG8 | Cornwall | St. Austell | £55,000 per year (FTE) | Finance Manager (part time)
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2424163
title: Finance Manager (part time)
employer: 
location: St. Austell
region: Cornwall
salary: £55,000 per year (FTE)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 26ee65f1b97d8325cd3e5ceee0ca013612169e432f52ef1d55459b23eac5c77f
---

---
action:
POSS | JobG8 | Cumbria - South | Appleby-in-westmorland | £32211 - £34811 per year | Childrens Residential Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225889205
title: Childrens Residential Support Worker
employer: 
location: Appleby-in-westmorland
region: Cumbria - South
salary: £32211 - £34811 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 9a0a151f4124e11a775daa5109988fdf4681f874fb678d224225b33921e7c5d1
---

---
action:
POSS | JobG8 | Cumbria - South | Kendal | £35090 per year | Children's Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 108332220
title: Children's Support Worker
employer: 
location: Kendal
region: Cumbria - South
salary: £35090 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: e6662d48d2879dbd88baba92916ac84484baf345e7b7ffcca8122660372b86d8
---

---
action:
POSS | JobG8 | Cumbria - South | Kirkby Stephen | £32211 - £34811 per year | Childrens Residential Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225889204
title: Childrens Residential Support Worker
employer: 
location: Kirkby Stephen
region: Cumbria - South
salary: £32211 - £34811 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 379e4cd8935f635b46858ccb23d952feccc436db49aa4b83f00f1c56c34e3545
---

---
action:
POSS | JobG8 | Dorset | Bournemouth | £20 - £24 per hour | Healthcare Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 2386763
title: Healthcare Assistant
employer: 
location: Bournemouth
region: Dorset
salary: £20 - £24 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: ed17f5d7451d9bdc21ecf56b671a9588861ea0e568d110766e71195d99686d32
---

---
action:
POSS | JobG8 | Dorset | Bournemouth | £14.24 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225803440
title: Learning Support Assistant
employer: 
location: Bournemouth
region: Dorset
salary: £14.24 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 035d24bf96ed09bded2ea05a021fb75bb9dc6b4780870806b42d992270963423
---

---
action:
POSS | JobG8 | Dorset | Bournemouth | £21 - £23 per hour | Recovery Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225810515
title: Recovery Worker
employer: 
location: Bournemouth
region: Dorset
salary: £21 - £23 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 988013b8d2f21f268e99d4a2b38b973d8074c9f04b7212a738b311dd611091cb
---

---
action:
POSS | JobG8 | Dorset | Dorset | £16.47 per hour | Care Assistant - Bank - Care Home
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225840110
title: Care Assistant - Bank - Care Home
employer: 
location: Dorset
region: Dorset
salary: £16.47 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 8905f5686bf3442c13921de8e8df976f6054c2ad4db2ae71f919a1d8e6a75805
---

---
action:
POSS | JobG8 | Dorset | Dorset | £39000 per year | Care Home Service Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225817964
title: Care Home Service Manager
employer: 
location: Dorset
region: Dorset
salary: £39000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: a12519a8e126d0589494fa57fcae752f885b210eb05dcb85f5f2fe5d07bcfd46
---

---
action:
POSS | JobG8 | Dorset | Dorset | — | Finance Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2421222
title: Finance Manager
employer: 
location: Dorset
region: Dorset
salary: 
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: a23986ee5a1c0b6826b949af64d60283a4c674c946eae227743e428a85061906
---

---
action:
POSS | JobG8 | Dorset | Dorset | £40000 - £50000 per year | Logistics Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225816259
title: Logistics Coordinator
employer: 
location: Dorset
region: Dorset
salary: £40000 - £50000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £50,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: ef98216e607a9a25b62af3e192b38170bb34714dad96175d98638df03b1b0cc8
---

---
action:
POSS | JobG8 | Dorset | Dorset | £17 per hour | Procurement Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225829975
title: Procurement Administrator
employer: 
location: Dorset
region: Dorset
salary: £17 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Procurement administration is eligible unless substantial expertise or qualifications are mandatory; manual review required: description appears to make specialist qualifications or substantial prior experience mandatory
source_url: 
hub_fingerprint: b065511e022c6479d035fdc4f6fb0c42aaa8257f5fe17dd6ae2780c97468a4ca
---

---
action:
POSS | JobG8 | Dorset | Dorset | £40000 - £45000 per year | Stores & Logistics Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225817654
title: Stores & Logistics Coordinator
employer: 
location: Dorset
region: Dorset
salary: £40000 - £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £45,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 434206f6411d717922645dfeda1128dbe7a5b757d33c6cb7d7a8719ba4105f3f
---

---
action:
POSS | JobG8 | Dorset | Dorset | £40000 per year | Stores & Logistics Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225868439
title: Stores & Logistics Coordinator
employer: 
location: Dorset
region: Dorset
salary: £40000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £40,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 52a07d2d7750134c35d8fb41ba62e98ce5b0f94f0ea5b1465691cf4faf07a5f8
---

---
action:
POSS | JobG8 | Dorset | Ferndown | £15.47 per hour | Care Assistant - Bank - Care Home
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225754044
title: Care Assistant - Bank - Care Home
employer: 
location: Ferndown
region: Dorset
salary: £15.47 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 872e905e232e44937c1772e71d5e369806a1895d6a9b0b5e1fe8e827ddeab7c0
---

---
action:
POSS | JobG8 | Dorset | Swanage | £34220 per year | Care Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225846128
title: Care Assistant
employer: 
location: Swanage
region: Dorset
salary: £34220 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 4d1a54bbb794cc0ddc78c5ab7a9fdea247b159a2ac35dece4c0af02676ced422
---

---
action:
POSS | JobG8 | Essex | Basildon | £95 - £105 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225811943
title: Learning Support Assistant
employer: 
location: Basildon
region: Essex
salary: £95 - £105 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f610b5792f9bfd9a5e2b249a55c8c33e942440b0ea1f1b0b462050f10121cfde
---

---
action:
POSS | JobG8 | Essex | Billericay | £100 - £105 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225811942
title: Learning Support Assistant
employer: 
location: Billericay
region: Essex
salary: £100 - £105 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 9cd8e79a8912f42540d41fe76241a17b6cf15cf83a6ce3292f5dfc5a8b76511b
---

---
action:
POSS | JobG8 | Essex | Canvey Island | £90 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225840770
title: Learning Support Assistant
employer: 
location: Canvey Island
region: Essex
salary: £90 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 2ee0e95369c665d7f739d216d1833212f2d375c0e24f9807ffc8c2e0b07abba8
---

---
action:
POSS | JobG8 | Essex | Chelmsford | £96.86 - £106 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225811939
title: Learning Support Assistant
employer: 
location: Chelmsford
region: Essex
salary: £96.86 - £106 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 2bf3d88db44edbaa22a396a74c6b30e69172b5415c64b56c5f9bf8fbf9d10a6b
---

---
action:
POSS | JobG8 | Essex | Chelmsford | £21 - £23 per hour | Recovery Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225810531
title: Recovery Worker
employer: 
location: Chelmsford
region: Essex
salary: £21 - £23 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: cb7d30a95fcb4edc0dfc12d410ceef037888f3a636c7953b99dd6b0aae00f104
---

---
action:
POSS | JobG8 | Essex | Colchester | £65 - £70 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225820107
title: Learning Support Assistant
employer: 
location: Colchester
region: Essex
salary: £65 - £70 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: af0e88fc6ff0f9adfe665ea5cb5a6813b6dda3016f9de1100fe4850cc35ccf49
---

---
action:
POSS | JobG8 | Essex | Colchester | £18000 - £24500 per year | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225858827
title: Learning Support Assistant
employer: 
location: Colchester
region: Essex
salary: £18000 - £24500 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 5f81cec23e12c25befe8975d8bc64de39cd37853912e8d303eacb28add015c0c
---

---
action:
POSS | JobG8 | Essex | Colchester | £33809 - £34500 per year | Residential Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225851176
title: Residential Support Worker
employer: 
location: Colchester
region: Essex
salary: £33809 - £34500 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 941464ab6d87679ccca24b4e9648ea50e030100636cd2bd4275036c72c002e4b
---

---
action:
POSS | JobG8 | Essex | Essex | — | Accounts Assistant Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2375496
title: Accounts Assistant Manager
employer: 
location: Essex
region: Essex
salary: 
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: 6f2044fcdcccedf177f27ea38b5b153d663ddfbf483a14051dcb88b069cad9c7
---

---
action:
POSS | JobG8 | Essex | Essex | £95 - £105 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225811940
title: Learning Support Assistant
employer: 
location: Essex
region: Essex
salary: £95 - £105 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: bc366a2e90ead79af3b86171f14eb7948ebd786280d215b154ca1421e0fd2977
---

---
action:
POSS | JobG8 | Essex | Essex | £17.5 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225879815
title: Learning Support Assistant
employer: 
location: Essex
region: Essex
salary: £17.5 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f713c41972724aba6b2fb8093aca6da634cbcc8861b7cafc39a59433e4fdfb2b
---

---
action:
POSS | JobG8 | Essex | Essex | £24000 - £27000 per year | Part Time HR Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225883706
title: Part Time HR Manager
employer: 
location: Essex
region: Essex
salary: £24000 - £27000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 204cd5d1c87b25ad9e1bdb626bc96de12046a8d217391ad24f374aea5ca94bfa
---

---
action:
POSS | JobG8 | Essex | Essex | £23.77 per hour | Sales Support Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225845063
title: Sales Support Coordinator
employer: 
location: Essex
region: Essex
salary: £23.77 per hour
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator, sales support; manual review required: annualised upper salary £46,352 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 8922ee6f88e5bc790382c100c94c155885bcba0edefa20a5bb12ee705cdad558
---

---
action:
POSS | JobG8 | Essex | Essex | £16 per hour | Support Workers and Care Assistants
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225790423
title: Support Workers and Care Assistants
employer: 
location: Essex
region: Essex
salary: £16 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: ed8ef61b276ce598876a040820522da8691f4504d692a01a2d084fe4bff0819e
---

---
action:
POSS | JobG8 | Essex | Harlow | £105 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225793563
title: Learning Support Assistant
employer: 
location: Harlow
region: Essex
salary: £105 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 2e63e95c1e0658b86ea12b78a7954fcfe51345d74bf24fbbb2620c9ecc7788b6
---

---
action:
POSS | JobG8 | Essex | Southend-on-sea | £109 - £117 per daily (£150 Love2Shop Voucher Referral) | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225814909
title: Learning Support Assistant
employer: 
location: Southend-on-sea
region: Essex
salary: £109 - £117 per daily (£150 Love2Shop Voucher Referral)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 28766817539975f8abd465e735333f6c4f612505c7ebaa522825d1b37d1062ab
---

---
action:
POSS | JobG8 | Essex | Southend-on-sea | £21 - £23 per hour | Recovery Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225810545
title: Recovery Worker
employer: 
location: Southend-on-sea
region: Essex
salary: £21 - £23 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 44bc6165338a77b178cf9af0334f681052ee0816977193f8594810f9f52f9949
---

---
action:
POSS | JobG8 | Essex | Witham | £19000 - £24000 per year | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225853971
title: Learning Support Assistant
employer: 
location: Witham
region: Essex
salary: £19000 - £24000 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 734ba14237034123f78413edaf0bf88f235a58030522375884db013bebd6fed3
---

---
action:
POSS | JobG8 | Gloucestershire | Gloucestershire | £40000 per year | Part Time Finance Manager - Excellent benefits!
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2437955
title: Part Time Finance Manager - Excellent benefits!
employer: 
location: Gloucestershire
region: Gloucestershire
salary: £40000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 6da4403f943d81a9fce93e6a70201b002c0d0e3144e8f4418d28e8c5aa4adfc6
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Eccles | — | Finance Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2371805
title: Finance Manager
employer: 
location: Eccles
region: Greater Manchester - Manchester & Salford
salary: 
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: 159397e5605c996b7ea54c99f3e3f69e2d49cefa724495ced09bffa62747dadc
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Manchester | £43149 per year (Excellent Benefits) | Charity Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225860780
title: Charity Office Manager
employer: 
location: Manchester
region: Greater Manchester - Manchester & Salford
salary: £43149 per year (Excellent Benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: bcd6142d3f84595630d753136eec5a01486264f2783a1718ac803504ed55ba8d
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Manchester | £112 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225811624
title: Learning Support Assistant
employer: 
location: Manchester
region: Greater Manchester - Manchester & Salford
salary: £112 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 9ed8634e8e5129aa1f638a1c2825ad2d5c2549fac2133d61c47b644bf7654204
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Manchester | £43149 per year (Excellent Benefits) | Office & Facilities Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225853120
title: Office & Facilities Manager
employer: 
location: Manchester
region: Greater Manchester - Manchester & Salford
salary: £43149 per year (Excellent Benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 9919fd8a8aa2723b7e60fb6def45459b3906add97dd8fb5a10f31ce10b4eb19c
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Manchester | £22.50 per hour | Senior Bookkeeper
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2378543
title: Senior Bookkeeper
employer: 
location: Manchester
region: Greater Manchester - Manchester & Salford
salary: £22.50 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: salary over £40k under normal selection rules
source_url: 
hub_fingerprint: 39d4fc996510a3e347f0cb6623f1e9edf9ebb91e23ea3e1a9a2114ecbf55e276
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Manchester | £26.00 per hour | Support Worker - Scottish Islands
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 2442246
title: Support Worker - Scottish Islands
employer: 
location: Manchester
region: Greater Manchester - Manchester & Salford
salary: £26.00 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 01376e88866fa5be4ed48f056f773046a1bc1d08deb1cc7e5e59767717d64ca8
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Salford | £15.47 per hour | Night Care Assistant - Bank
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225828943
title: Night Care Assistant - Bank
employer: 
location: Salford
region: Greater Manchester - Manchester & Salford
salary: £15.47 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: bffef5026363324e689f7f31a8d443fbe2813e5f207c6f5558be55cba23b6ac8
---

---
action:
POSS | JobG8 | Greater Manchester - North | Oldham | £38000 - £45000 per year | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225828065
title: Executive Assistant
employer: 
location: Oldham
region: Greater Manchester - North
salary: £38000 - £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: annualised upper salary £45,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 0e4350bb61ca8029c0007c1a3f3e593c70ff6d6a64dcae2b1fe4c4162940c607
---

---
action:
POSS | JobG8 | Greater Manchester - Wigan & Bolton | Bolton | £30316 - £32842 per year (25 Days Holidays Plus Bank Holidays) | Hr Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225805696
title: Hr Manager
employer: 
location: Bolton
region: Greater Manchester - Wigan & Bolton
salary: £30316 - £32842 per year (25 Days Holidays Plus Bank Holidays)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: dad8b43084d05e0a2ae815a11b787783fab18e7cad21f33e200f9dfc5d70d4de
---

---
action:
POSS | JobG8 | Hampshire | Basingstoke | £92.56 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225855333
title: Learning Support Assistant
employer: 
location: Basingstoke
region: Hampshire
salary: £92.56 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 4e30931a64abf857f7caf3e8534e203bd6629a3729630f48631722de01db69ea
---

---
action:
POSS | JobG8 | Hampshire | Emsworth | £25186 - £26244 per year | Care Assistant (Older Adults)
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 1401786385
title: Care Assistant (Older Adults)
employer: 
location: Emsworth
region: Hampshire
salary: £25186 - £26244 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 9d55e98bc5ed1971f6369fec17706c5369695d80fec9b8875adb9ea3fe640d22
---

---
action:
POSS | JobG8 | Hampshire | Hampshire | — | Financial Controller (Part time) - Ringwood - &;60-65K pro rata
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2438484
title: Financial Controller (Part time) - Ringwood - &;60-65K pro rata
employer: 
location: Hampshire
region: Hampshire
salary: 
closing_date: 
reason: possible manual_select candidate for review/swap
source_url: 
hub_fingerprint: a4224b41898376d00c2b21fa25df56d7107a38d8442edb257799d709a26a33c2
---

---
action:
POSS | JobG8 | Hampshire | Hampshire | £23 per hour | Intensive Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225813013
title: Intensive Support Worker
employer: 
location: Hampshire
region: Hampshire
salary: £23 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 926d40753a59e6cd3e6c2eac35d2c7f23b680e08ea42ae6d4b7b922dbcdcc1c2
---

---
action:
POSS | JobG8 | Hampshire | Hampshire | £21 per hour | Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225862107
title: Office Manager
employer: 
location: Hampshire
region: Hampshire
salary: £21 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: cc0ce8f8a50f9704448fd88e3aa4ace9167a6b221d544c68201bda88fc55825c
---

---
action:
POSS | JobG8 | Hampshire | Havant | £85 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225804067
title: Learning Support Assistant
employer: 
location: Havant
region: Hampshire
salary: £85 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 2a0acb4f30c6d757213c31531f5498d9e3e29e81e285e0c6369a5ed93fafc51f
---

---
action:
POSS | JobG8 | Hertfordshire | Hertfordshire | £40000 per year | Finance Manager / Bookkeeper - Part Time
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2441949
title: Finance Manager / Bookkeeper - Part Time
employer: 
location: Hertfordshire
region: Hertfordshire
salary: £40000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 6d6478201b338a2c8fd151b2559c6aa94fa26a500a065b1093f16e34f7db75dc
---

---
action:
POSS | JobG8 | Hertfordshire | Hertfordshire | £22.17 - £24.19 per hour | Technical Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225869080
title: Technical Administrator
employer: 
location: Hertfordshire
region: Hertfordshire
salary: £22.17 - £24.19 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - title register: high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: b07e32a8951fcded30a32577902d842d3afb3aabda95375a9453954949e41087
---

---
action:
POSS | JobG8 | Kent | Ashford | £95 - £98 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225808616
title: Learning Support Assistant
employer: 
location: Ashford
region: Kent
salary: £95 - £98 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 9c87029fe64364de809ee495bd36b37a49d59169462cb47fcc19eb33cbfc125f
---

---
action:
POSS | JobG8 | Kent | Dartford | £30000 - £42000 per year | Finance & Accounts Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225855030
title: Finance & Accounts Manager
employer: 
location: Dartford
region: Kent
salary: £30000 - £42000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: b7bc9bfd2b2b8e80c7a0714127999773ea07d985940ec41f2bc421831188c2c3
---

---
action:
POSS | JobG8 | Kent | Dartford | £95 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225856712
title: Learning Support Assistant
employer: 
location: Dartford
region: Kent
salary: £95 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 15264552ddea5d56457fb0540987f7331390dd69a0d6e27c93212e1b8a44e8c6
---

---
action:
POSS | JobG8 | Kent | Gillingham | £90 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225871413
title: Learning Support Assistant
employer: 
location: Gillingham
region: Kent
salary: £90 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 0efbba75c4c909e58eae1f0d656965e7e44d6a6edcb6e3f3b240cf4ea8e52c04
---

---
action:
POSS | JobG8 | Kent | Kent | £18 - £20 per hour | Children's Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225844545
title: Children's Support Worker
employer: 
location: Kent
region: Kent
salary: £18 - £20 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 1741f0befccd820ff78ed97ebffdf5f6b6e428eb0e887b99841631a1b0ec29a0
---

---
action:
POSS | JobG8 | Kent | Kent | £18.50 per hour | Healthcare Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225815423
title: Healthcare Assistant
employer: 
location: Kent
region: Kent
salary: £18.50 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: b3eb607d1a8b2bf8265d00bfe48c13b536708d4d225570fd15f9d2c17c8a1ecb
---

---
action:
POSS | JobG8 | Kent | Kent | — | PT Senior Payroll Officer
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2436160
title: PT Senior Payroll Officer
employer: 
location: Kent
region: Kent
salary: 
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: 1fda02de9e2b55866fc0a4bd0ea83f08bded218f45f60457bf7b0415fa541d31
---

---
action:
POSS | JobG8 | Kent | Northfleet | £13.85 per hour (+ Benefits) | Housing Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225864529
title: Housing Support Worker
employer: 
location: Northfleet
region: Kent
salary: £13.85 per hour (+ Benefits)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 3d6ad501a24141ff749fabd7cbe16f6614b8f9962d80178de149b664f77b4dfd
---

---
action:
POSS | JobG8 | Leicestershire | Leicestershire | £21.11 - £22.11 per hour (Long Term Contract) | Freight Analyst / Freight Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225813751
title: Freight Analyst / Freight Administrator
employer: 
location: Leicestershire
region: Leicestershire
salary: £21.11 - £22.11 per hour (Long Term Contract)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 465e52145f2eae957b697adbfbefde77f28ae855d850da79476cce385a43c7eb
---

---
action:
POSS | JobG8 | Leicestershire | Leicestershire | £22.11 per hour | Freight Analyst / Freight Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2414178
title: Freight Analyst / Freight Administrator
employer: 
location: Leicestershire
region: Leicestershire
salary: £22.11 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: bb512b62c71817fe40d8e292d9ba08b12d535493abef1853ec3eca0c7d8a4490
---

---
action:
POSS | JobG8 | Lincolnshire | Lincolnshire | £21.95 per hour | Business Support Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225869580
title: Business Support Administrator
employer: 
location: Lincolnshire
region: Lincolnshire
salary: £21.95 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - title register: high-confidence title pattern: administrator, business support administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: e5c7136d5be8379f5cc95f4543376ed9384335e90ed4366051409bd1e92e9a79
---

---
action:
POSS | JobG8 | London | Barnet | £105 - £140 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225833715
title: Learning Support Assistant
employer: 
location: Barnet
region: London
salary: £105 - £140 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 7dc4ec82638aaca7f403b5846b96ab5a00a1cb7b80be16de40693f8e61a78c53
---

---
action:
POSS | JobG8 | London | Brent | £105 - £140 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225833767
title: Learning Support Assistant
employer: 
location: Brent
region: London
salary: £105 - £140 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 4480b812c1cae5f96f0d4534a081692010782a7efd5f840290990081c8d216cf
---

---
action:
POSS | JobG8 | London | Carshalton | £14 - £16 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225818222
title: Learning Support Assistant
employer: 
location: Carshalton
region: London
salary: £14 - £16 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: c8a484a9179581384f1e00b4ec672b32078792efb43e691026b62adc39a55012
---

---
action:
POSS | JobG8 | London | City | £100 - £115 per daily | Behaviour Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225798661
title: Behaviour Support Worker
employer: 
location: City
region: London
salary: £100 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: e4793697ea35748831dff3595f7ec2c6c8d751b62432d1ccc97a7bc3d0484ca1
---

---
action:
POSS | JobG8 | London | City | £14.5 - £17.48 per hour | Housing Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_224986520
title: Housing Support Worker
employer: 
location: City
region: London
salary: £14.5 - £17.48 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: cb1156dcaf80d7b9b0326e8706e645baec0810a6d93fb6a0f045779fcbab765e
---

---
action:
POSS | JobG8 | London | City | £17 per hour (mileage) | Housing Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225793478
title: Housing Support Worker
employer: 
location: City
region: London
salary: £17 per hour (mileage)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 67a05af6339233ac43e279b5e0f9046a4fa1a8b8a349e7a00409fd8c47512e5c
---

---
action:
POSS | JobG8 | London | City | £17 - £19 per hour | Housing Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225834777
title: Housing Support Worker
employer: 
location: City
region: London
salary: £17 - £19 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: e75e4e57764e3a3b8217f84f81acb690fb3eccecf5e1fe7ede3ea5182a8be9e0
---

---
action:
POSS | JobG8 | London | City | £16.11 - £17.11 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225827595
title: Learning Support Assistant
employer: 
location: City
region: London
salary: £16.11 - £17.11 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: cb434c5d772c4a399fabb0908dde06bbc1f373b0a0a0e92c0590ccd9ef0cf066
---

---
action:
POSS | JobG8 | London | City | £92.56 - £93.56 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225856898
title: Learning Support Assistant
employer: 
location: City
region: London
salary: £92.56 - £93.56 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 7809a9e7055cc488ef030999f5c418bd76e05e0519b7c62524e447ce8982c260
---

---
action:
POSS | JobG8 | London | City | £90 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225880110
title: Learning Support Assistant
employer: 
location: City
region: London
salary: £90 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 46685a657598e39c70e1035d6551709be7f4dd4a34124bd9faf77ec48af216f6
---

---
action:
POSS | JobG8 | London | City | £18.16 per hour | Leaving Care Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225875419
title: Leaving Care Worker
employer: 
location: City
region: London
salary: £18.16 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 81abc521744168a5e2c32ef61f7badc9360e57bc2919b20a2549f09d2755904e
---

---
action:
POSS | JobG8 | London | City | £20.45 per hour | Missing From Home Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225850640
title: Missing From Home Support Worker
employer: 
location: City
region: London
salary: £20.45 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: b839b4f356e6f72849544b25b7004d5531c04ae06aa681e7109fb630b6715621
---

---
action:
POSS | JobG8 | London | City | £20 - £25 per hour | Rehabilitation Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225882243
title: Rehabilitation Support Worker
employer: 
location: City
region: London
salary: £20 - £25 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f4daea51b9df405c92a83fe4a44880ce327a86e529048cf3f4eb3edc1c48bdac
---

---
action:
POSS | JobG8 | London | City Of Westminster | £100 - £110 per daily | Behaviour Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225791285
title: Behaviour Support Worker
employer: 
location: City Of Westminster
region: London
salary: £100 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 53a71e4b36844e75ee31bee72892b56f30f113245809182c43774ef99156f710
---

---
action:
POSS | JobG8 | London | Croydon | £100 - £110 per daily | Behaviour Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225832926
title: Behaviour Support Worker
employer: 
location: Croydon
region: London
salary: £100 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 67d6a0e07d8ea6f4340fc1537c305fdb5db4e080691f68ba9f32da89dd2742f4
---

---
action:
POSS | JobG8 | London | Croydon | £23 per hour | Interim Part Time Finance Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2359890
title: Interim Part Time Finance Assistant
employer: 
location: Croydon
region: London
salary: £23 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: finance assistant; manual review required: salary over £40k under normal selection rules
source_url: 
hub_fingerprint: 24d7d7bd7fc4da7fed889f83848a0aedbb6f5f3c913dacd5297136e4142dc35d
---

---
action:
POSS | JobG8 | London | Croydon | £100 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225810943
title: Learning Support Assistant
employer: 
location: Croydon
region: London
salary: £100 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: afc81fcc73400c77fbdad1d775b280e24ca1eca2a088f39a5fe976837c22b582
---

---
action:
POSS | JobG8 | London | Hackney | £90 - £120 per daily (depending on experience) | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225791199
title: Learning Support Assistant
employer: 
location: Hackney
region: London
salary: £90 - £120 per daily (depending on experience)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: d2de45c99411c45a7eeb27f14679739a24c44260e4fa02367226b19134c3a2d7
---

---
action:
POSS | JobG8 | London | Hammersmith And Fulham | £101 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225800459
title: Learning Support Assistant
employer: 
location: Hammersmith And Fulham
region: London
salary: £101 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 61db4aee2a2f659af7993ee6450c3cddaec6bd2de85cc2ed2e86309816956029
---

---
action:
POSS | JobG8 | London | Harrow | — | Senior Finance Officer
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2431889
title: Senior Finance Officer
employer: 
location: Harrow
region: London
salary: 
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: e9d810eab472ae59c04a19696a1b50970be27e7d946a3e9c3ffbf5fd419db028
---

---
action:
POSS | JobG8 | London | Hillingdon | £35000 per year | Housing and Support Officer
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225739195
title: Housing and Support Officer
employer: 
location: Hillingdon
region: London
salary: £35000 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: c568b60c62bcfce01656a89b292b1d15ca06c4c9d293232d762e528e5af50c87
---

---
action:
POSS | JobG8 | London | Hillingdon | £92.56 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225845165
title: Learning Support Assistant
employer: 
location: Hillingdon
region: London
salary: £92.56 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 69dad2ab4cd5a56c55f36730b8f5498c54a913713b75e66471c02b6960487587
---

---
action:
POSS | JobG8 | London | Islington | £100 - £110 per daily | Behaviour Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225859792
title: Behaviour Support Worker
employer: 
location: Islington
region: London
salary: £100 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 7cbadb26e47aae025b8895d9058c5f89ae549015c817422c8720481166153938
---

---
action:
POSS | JobG8 | London | Islington | £25.39 per hour | LD - Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225830323
title: LD - Support Worker
employer: 
location: Islington
region: London
salary: £25.39 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: bf4bfac9dac10b55551d6dec31de074b0e0f9dd9f130e27556f6c54eaa32757d
---

---
action:
POSS | JobG8 | London | Islington | £95 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225836607
title: Learning Support Assistant
employer: 
location: Islington
region: London
salary: £95 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 82c07b2a8cd9030fbabacfc5f388f806fc0d95447c8dff04efdb4e4d0f0f756e
---

---
action:
POSS | JobG8 | London | Islington | £105 - £140 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225859359
title: Learning Support Assistant
employer: 
location: Islington
region: London
salary: £105 - £140 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 0ac5ac839af8e3a8984db464e5dfdfc5176cb4b3a8c4943439bb53eaf64c1619
---

---
action:
POSS | JobG8 | London | Islington | £18 - £20 per hour | Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225746326
title: Support Worker
employer: 
location: Islington
region: London
salary: £18 - £20 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 1fb8172f1fc909f235c42815fdce5f446190eee4a60a5012783c871f331dcfa2
---

---
action:
POSS | JobG8 | London | London | £21 per hour | Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225865471
title: Administrator
employer: 
location: London
region: London
salary: £21 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - title register: high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: d3cdb202441cb31dcb55c2c6184dea2d5d20b3ab9af20bf991471b90182f41bc
---

---
action:
POSS | JobG8 | London | London | £100 - £110 per daily | Behaviour Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225811326
title: Behaviour Support Worker
employer: 
location: London
region: London
salary: £100 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: bf7334185de0548e8d0aa0f3f65ab6c29ea59750488201d952bfe9c35fcc3c06
---

---
action:
POSS | JobG8 | London | London | £18 - £19.5 per hour | Buddy / Support Worker KT2
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225871526
title: Buddy / Support Worker KT2
employer: 
location: London
region: London
salary: £18 - £19.5 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 41fdb4af422c76f5b01a194a5cc1eee980c2cc7f439710f4b985f2fb3dae18ba
---

---
action:
POSS | JobG8 | London | London | £45000 per year | Commercial Property Secretary
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225847323
title: Commercial Property Secretary
employer: 
location: London
region: London
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: secretary; manual review required: annualised upper salary £45,000 exceeds regional review point £42,000
source_url: 
hub_fingerprint: f722c09070021256d79d69ce99ac44606fd439ea7f454e5445314338aa444989
---

---
action:
POSS | JobG8 | London | London | £21 per hour | Customer Service Adviser
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225865415
title: Customer Service Adviser
employer: 
location: London
region: London
salary: £21 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: customer service adviser, service adviser; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 4764f9324f9b092496a15d9f4d5d6f7a4a1b3ef606cf7c24a444ec3ed3acefa5
---

---
action:
POSS | JobG8 | London | London | £45000 per year | customs clearance coordinator - Nights
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225822907
title: customs clearance coordinator - Nights
employer: 
location: London
region: London
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £45,000 exceeds regional review point £42,000
source_url: 
hub_fingerprint: c663270c870e8791b4dd16964a289b40907e6eaa1f8c257ac15bec09a80f6cb0
---

---
action:
POSS | JobG8 | London | London | £24 - £25 per hour | Early Years High Needs Co-ordinator - Education Qualified
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225792965
title: Early Years High Needs Co-ordinator - Education Qualified
employer: 
location: London
region: London
salary: £24 - £25 per hour
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: co-ordinator; manual review required: annualised upper salary £48,750 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 0ee0de617f61b662608ae5d52eee3921adbc633f6fd9be990eb65942d8edf89c
---

---
action:
POSS | JobG8 | London | London | £50000 per year | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225864811
title: Executive Assistant
employer: 
location: London
region: London
salary: £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: annualised upper salary £50,000 exceeds regional review point £42,000
source_url: 
hub_fingerprint: f8151f5542a70619ca211e755f9e4968aee4c9673f626364f642266ffb33c72c
---

---
action:
POSS | JobG8 | London | London | £45000 - £47000 per year | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225883129
title: Executive Assistant
employer: 
location: London
region: London
salary: £45000 - £47000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: description appears to make specialist qualifications or substantial prior experience mandatory; annualised upper salary £47,000 exceeds regional review point £42,000
source_url: 
hub_fingerprint: f08ebb6aac19d6a574efae6cc9cf3c0dd27bb4e3ead9049e2cb5a2924d8df05c
---

---
action:
POSS | JobG8 | London | London | £45000 - £50000 per year (Plus package) | Fieldview Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225798055
title: Fieldview Administrator
employer: 
location: London
region: London
salary: £45000 - £50000 per year (Plus package)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: d19a7e70f956a5a494b666edcb30b46687f7de98c39faaf079a7c799347fa074
---

---
action:
POSS | JobG8 | London | London | £23.80 per hour | Finance Service Centre Officer
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2437235
title: Finance Service Centre Officer
employer: 
location: London
region: London
salary: £23.80 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: actual part-time annual earnings over £40k
source_url: 
hub_fingerprint: e6241c572e8c74aae5374c18cb7585b025f18e88d19bd39b5ba49d820476e346
---

---
action:
POSS | JobG8 | London | London | — | Financial Controller Family/Founders Office
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2382469
title: Financial Controller Family/Founders Office
employer: 
location: London
region: London
salary: 
closing_date: 
reason: possible manual_select candidate for review/swap
source_url: 
hub_fingerprint: c8524600506fd680f61423c88fe78b2721b3f16f5f283e20f8aa717186b954d2
---

---
action:
POSS | JobG8 | London | London | £42500 per year | HR Systems and Operations Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225848751
title: HR Systems and Operations Administrator
employer: 
location: London
region: London
salary: £42500 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 304d508c84bff1c638eebeca274a6a8577310a044e7ff5cb6beb6468e53a7515
---

---
action:
POSS | JobG8 | London | London | £93 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225791271
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £93 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 39f104a57208043cf38e8cef8735ab7466508e7ccb717fac47746b0e4c06b977
---

---
action:
POSS | JobG8 | London | London | £24000 - £28000 per year | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225796743
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £24000 - £28000 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 14a03eb001a3187bdea575fbe918b320d38c2129caefb95beba60469f156a219
---

---
action:
POSS | JobG8 | London | London | £95 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225805893
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £95 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 29d4070ade816dda192a0a1d92ddacf5227cdc0539b940e8ef09d10c59a2cf54
---

---
action:
POSS | JobG8 | London | London | £100 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225810916
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £100 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 005d29deb1f13c242276376abc48d63ef0d97ff28cd1efcb12ad784510fc04b9
---

---
action:
POSS | JobG8 | London | London | £92.56 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225812225
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £92.56 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 5c7613c95fd005beedf3b249099803fc870c4c935085a32697f387a16037149b
---

---
action:
POSS | JobG8 | London | London | £17.5 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225818434
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £17.5 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: dc331170581dac2fb7fb03d1942d49a957d7ded750c03728b033b9b517ba8530
---

---
action:
POSS | JobG8 | London | London | £14 - £16 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225838112
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £14 - £16 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f1d97e7ce8a50c388472c4cb8c84ae0593c5eb805a0b300da43034bf3435c2d5
---

---
action:
POSS | JobG8 | London | London | £90 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225854502
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £90 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: d5fc64576899074e0d1903fcea3460d5c3cd88464f48410861702fa0dbd0b435
---

---
action:
POSS | JobG8 | London | London | £99 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225871491
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £99 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: bbe299152a5cddd95e54dba14cf23a6e341a72a46cea5275d0d33361dd06196b
---

---
action:
POSS | JobG8 | London | London | £16.5 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225874258
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £16.5 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 66894db61a5c7778319ea74d81d1d6525ef29386d0d433fe22975d67d5263394
---

---
action:
POSS | JobG8 | London | London | — | Part Time Finance Manager / Financial Controller
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2463664
title: Part Time Finance Manager / Financial Controller
employer: 
location: London
region: London
salary: 
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: financial controller duties need specialist/seniority review; part-time earnings are unclear
source_url: 
hub_fingerprint: 9e78f4da5a309e7e2431ca1d291f0d10e2859c321e20d9105ccc8d6fe56adeb1
---

---
action:
POSS | JobG8 | London | London | £42000 - £45000 per year | Part-time Bookkeeper
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2375615
title: Part-time Bookkeeper
employer: 
location: London
region: London
salary: £42000 - £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: bookkeeper; manual review required: salary over £40k under normal selection rules
source_url: 
hub_fingerprint: ce5577074cedb6693308d94d196b77b3daf0f05295e5b7476630b8e2abf87b44
---

---
action:
POSS | JobG8 | London | London | £160 - £175 per daily | Payroll Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225797989
title: Payroll Administrator
employer: 
location: London
region: London
salary: £160 - £175 per daily
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator, payroll administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: a897064e20e25ce28a62a2a1bf4f4cea7d9f5713747f303f2a4bb97771a131cd
---

---
action:
POSS | JobG8 | London | London | £25.48 per hour | Receptionist
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225808013
title: Receptionist
employer: 
location: London
region: London
salary: £25.48 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - title register: high-confidence title pattern: receptionist; manual review required: Receptionist salary over £40k
source_url: 
hub_fingerprint: 673c4ba0cf7d935701e9e3e6230429502125d3c0b6f7b78ba6a42a3f1203c99b
---

---
action:
POSS | JobG8 | London | London | £22 per hour | Repairs Planner
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225856114
title: Repairs Planner
employer: 
location: London
region: London
salary: £22 per hour
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: planner; manual review required: annualised upper salary £42,900 exceeds regional review point £42,000
source_url: 
hub_fingerprint: fef2aceb4b48a8a78a5ce34abc0ffaf110ef9226a8f79dfa89dc6931f92b6908
---

---
action:
POSS | JobG8 | London | London | — | Senior Development Underwriter - Financial Institutions
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2386221
title: Senior Development Underwriter - Financial Institutions
employer: 
location: London
region: London
salary: 
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: 713c7a2a956a7f79f297438687545ddd31e732f2d6e6dbcceeb5180c77d197fc
---

---
action:
POSS | JobG8 | London | London | £45000 - £50000 per year (£30-35k basic, £50,000 OTE) | Service Advisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225845276
title: Service Advisor
employer: 
location: London
region: London
salary: £45000 - £50000 per year (£30-35k basic, £50,000 OTE)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - owner-approved ordinary office role; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 34a7cae5d9bf987c00e43472d14954ddaa100e693ae6b83a36a2239caef5dc15
---

---
action:
POSS | JobG8 | London | London | £50000 per year | Service Advisor Supervisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2395276
title: Service Advisor Supervisor
employer: 
location: London
region: London
salary: £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: service advisor; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 98869c0e47b4a82b15e9a462edce9e47318718b187eb3bc1ee70d5c3e03e15ab
---

---
action:
POSS | JobG8 | London | London | £39104 per year | Support Worker / PA W9
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225879947
title: Support Worker / PA W9
employer: 
location: London
region: London
salary: £39104 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 66f80953dbd401c7dc29305011855870b4e797693da8b463749b2fea0116f2f4
---

---
action:
POSS | JobG8 | London | London | £18.8 per hour | Support Worker KT2
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225845061
title: Support Worker KT2
employer: 
location: London
region: London
salary: £18.8 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 1dc66d4a4d13c7b7f0290fdff86318b2324525edb39519730f6142e0cbb417ee
---

---
action:
POSS | JobG8 | London | Morden | £22 per hour | Business Support Officer
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225856084
title: Business Support Officer
employer: 
location: Morden
region: London
salary: £22 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - General business support is transferable unless additional specialist wording appears; manual review required: annualised upper salary £42,900 exceeds regional review point £42,000
source_url: 
hub_fingerprint: ed2e9ed924aadc4a0d94868f321481b76e511a4c2aa74a6ea40d7129e9843397
---

---
action:
POSS | JobG8 | London | Newham | £92.56 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225812223
title: Learning Support Assistant
employer: 
location: Newham
region: London
salary: £92.56 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 52df29892f6fbf36745c32d69f2dfc6e1ae5d856d685f195f56ad26833e00358
---

---
action:
POSS | JobG8 | London | Newham | — | Senior Finance Officer
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225828488
title: Senior Finance Officer
employer: 
location: Newham
region: London
salary: 
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: 78b2e8b3c340a4327b73470f0121bbdfc4e44e12cef506640273447d61233e45
---

---
action:
POSS | JobG8 | London | Romford | £90 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225838259
title: Learning Support Assistant
employer: 
location: Romford
region: London
salary: £90 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 5a88a6fb58d4fac19538843838e1aa13ffaf63a58cae1cd02c83503f6e6eb35f
---

---
action:
POSS | JobG8 | London | Romford | Competitive | Payroll Officer / Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225818607
title: Payroll Officer / Manager
employer: 
location: Romford
region: London
salary: Competitive
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: abac4d1762ac112f3903ad23c5842fbc363cb357b7c83b27b1ab5e2feb1921ba
---

---
action:
POSS | JobG8 | London | South Croydon | £24.62 per hour | Housing Administrator - Housing - grade 6 - Housing
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225859907
title: Housing Administrator - Housing - grade 6 - Housing
employer: 
location: South Croydon
region: London
salary: £24.62 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: cb7c9dca3fa4a14bf78deed762f4a5dbc9236bc5eec50db13f412cfdc2f88a2e
---

---
action:
POSS | JobG8 | London | Southwark | £110 - £125 per daily | Behaviour Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225839054
title: Behaviour Support Worker
employer: 
location: Southwark
region: London
salary: £110 - £125 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 04bd5f084c97cc8d20689ea961b71a886826fe8d7e3170be6055444eebf80503
---

---
action:
POSS | JobG8 | London | Sutton | £36000 - £40000 per year | Part Time Finance Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2374745
title: Part Time Finance Manager
employer: 
location: Sutton
region: London
salary: £36000 - £40000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 2277f91cc746073bc6a205fac6ad31d41980778c20dd312222f5eb9b867fd4bd
---

---
action:
POSS | JobG8 | London | Uxbridge | £90 - £95 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225829443
title: Learning Support Assistant
employer: 
location: Uxbridge
region: London
salary: £90 - £95 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 6dc89645514e084eda7e21c30b993cf8d623be5ebb17cc7601e54213a3be2f50
---

---
action:
POSS | JobG8 | London | Wandsworth | £140 - £180 per daily | Communication Support Worker (BSL Level 6)
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225796819
title: Communication Support Worker (BSL Level 6)
employer: 
location: Wandsworth
region: London
salary: £140 - £180 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 6ae8cbf9d2c6245b38505235f3e02782af20478fef721e16465aa962ac7befe8
---

---
action:
POSS | JobG8 | London | Wembley | £20 - £25 per hour | Specialist Support Workers
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225882265
title: Specialist Support Workers
employer: 
location: Wembley
region: London
salary: £20 - £25 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: cd096aa40dffb51a91df69ed04cf8fde81546d961692370e4e1323d730e795f8
---

---
action:
POSS | JobG8 | Merseyside - St Helens & Knowsley | St. Helens | £19 per hour (PAYE) | Domestic Abuse Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225870277
title: Domestic Abuse Coordinator
employer: 
location: St. Helens
region: Merseyside - St Helens & Knowsley
salary: £19 per hour (PAYE)
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £37,050 exceeds regional review point £37,000
source_url: 
hub_fingerprint: a358f2eab97e8366f2fe03dd09277ca9ddd8b8bb0726176f4e45f37504687995
---

---
action:
POSS | JobG8 | Norfolk | Norfolk | £29,542 per year | Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225801996
title: Office Manager
employer: 
location: Norfolk
region: Norfolk
salary: £29,542 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 1cb47777aef65f9a187cd090a1203b58eb4ae9d787b817f81c626607ec90261a
---

---
action:
POSS | JobG8 | Norfolk | Norfolk | £44000 - £48000 per year | Registered Service Manager 16-18 SIA
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225847806
title: Registered Service Manager 16-18 SIA
employer: 
location: Norfolk
region: Norfolk
salary: £44000 - £48000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: b1aea6e0228b740aaf7029f523f8eab4e0f2e73764ef321b7ec6b8a4e4b239a5
---

---
action:
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | County Durham | £18.21 - £27.32 per hour (holiday pay inclusive, weekly pay) | Bank Childrens Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225885566
title: Bank Childrens Support Worker
employer: 
location: County Durham
region: North East - County Durham & Darlington/Hartlepool
salary: £18.21 - £27.32 per hour (holiday pay inclusive, weekly pay)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: d17c219f2c244934159f8492c65cc04ddbe96038f8132efa1781522f8009f8e3
---

---
action:
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | County Durham | £45000 per year | Bid Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 108392108
title: Bid Coordinator
employer: 
location: County Durham
region: North East - County Durham & Darlington/Hartlepool
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £45,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 725e8246e71a6da19d84e51bfebffcdcfb9156a3e07e79fa42f3bde41457b761
---

---
action:
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | County Durham | £40000 - £45000 per year | Bid Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225881721
title: Bid Coordinator
employer: 
location: County Durham
region: North East - County Durham & Darlington/Hartlepool
salary: £40000 - £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £45,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 0bcf8f2de55d398fbcc600dc2358bd318561e0845749091a8265444569acae2f
---

---
action:
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | County Durham | £100 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225794120
title: Learning Support Assistant
employer: 
location: County Durham
region: North East - County Durham & Darlington/Hartlepool
salary: £100 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 43d01224179896764f4d80509212b1cd76ed547930319d78a26b5d27026dba12
---

---
action:
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | Darlington | £15.58 per hour | Care Assistant - Bank - Care Home
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225818672
title: Care Assistant - Bank - Care Home
employer: 
location: Darlington
region: North East - County Durham & Darlington/Hartlepool
salary: £15.58 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 5f1fce8cd0b546e4d65cd151606fbfbe12dc0813054d4c413e9ebdacd973dd25
---

---
action:
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | Durham | £16 - £20 per hour (Mileage Paid if business insured) | Children and Family Support Worker Durham
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225805941
title: Children and Family Support Worker Durham
employer: 
location: Durham
region: North East - County Durham & Darlington/Hartlepool
salary: £16 - £20 per hour (Mileage Paid if business insured)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 5dc209615ac2cb824e4e443262def0decdb5be7fb6d42a1b1dcfe0140cacbb90
---

---
action:
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | Durham | £95 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225817899
title: Learning Support Assistant
employer: 
location: Durham
region: North East - County Durham & Darlington/Hartlepool
salary: £95 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 6d04e303260f78042f6464dd39a1b0c6f47ed2919b5bbd8f9a68ccfe9454ebb9
---

---
action:
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | Peterlee | £13.6 - £17.55 per hour | Housing Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225611014
title: Housing Support Worker
employer: 
location: Peterlee
region: North East - County Durham & Darlington/Hartlepool
salary: £13.6 - £17.55 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 583a79a59718c55a878b7a1f9d74e10f1a22a988f1cd1a990df2cf123c17b14b
---

---
action:
POSS | JobG8 | North East - Tyneside, Wearside & Northumberland | Cramlington | £110 - £130 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225830353
title: Learning Support Assistant
employer: 
location: Cramlington
region: North East - Tyneside, Wearside & Northumberland
salary: £110 - £130 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f2e0ebedb6cd9593ce0aa1a93a0a592366497db1d061da5d3c3c210009f321dd
---

---
action:
POSS | JobG8 | North East - Tyneside, Wearside & Northumberland | Newcastle Upon Tyne | £16 - £20 per hour (Mileage Paid if business insured) | Children and Families Support Worker Newcastle/Gateshead
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225803517
title: Children and Families Support Worker Newcastle/Gateshead
employer: 
location: Newcastle Upon Tyne
region: North East - Tyneside, Wearside & Northumberland
salary: £16 - £20 per hour (Mileage Paid if business insured)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f6a6d5d9416c3594f9075c312e8ad07c7473f45428f712d6aa5ee5d39859a93c
---

---
action:
POSS | JobG8 | North East - Tyneside, Wearside & Northumberland | Newcastle Upon Tyne | £16 - £19 per hour (TBC) | Healthcare Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225874331
title: Healthcare Assistant
employer: 
location: Newcastle Upon Tyne
region: North East - Tyneside, Wearside & Northumberland
salary: £16 - £19 per hour (TBC)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f9da20af05aba3644d669a6206630395e481eeed1c298b76fa8492e0138f3c48
---

---
action:
POSS | JobG8 | North East - Tyneside, Wearside & Northumberland | Newcastle Upon Tyne | £18 - £20 per hour | Recovery Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_222630684
title: Recovery Worker
employer: 
location: Newcastle Upon Tyne
region: North East - Tyneside, Wearside & Northumberland
salary: £18 - £20 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 54b4c2b2eeec3890751462bb4fc0828fafea2d192d53c3ba2ec05bba33748bae
---

---
action:
POSS | JobG8 | North East - Tyneside, Wearside & Northumberland | Newcastle Upon Tyne | £30170 per year | Support Worker - British Sign Language / BSL
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 2409940
title: Support Worker - British Sign Language / BSL
employer: 
location: Newcastle Upon Tyne
region: North East - Tyneside, Wearside & Northumberland
salary: £30170 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 2124e2d97576fe9c972a2f44ed3a211c13fb885cec498a0d7ae752e541a214d3
---

---
action:
POSS | JobG8 | North East - Tyneside, Wearside & Northumberland | Tyne And Wear | competitive | Payroll Manager - Part Time
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2382204
title: Payroll Manager - Part Time
employer: 
location: Tyne And Wear
region: North East - Tyneside, Wearside & Northumberland
salary: competitive
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: 15f28dcd33d59d0e9fe2834be81a031482ca855412eb128a545c945d870d2291
---

---
action:
POSS | JobG8 | North Scotland | Aberdeen | £38999 - £39000 per year | Supply Chain Data & Migration Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225800562
title: Supply Chain Data & Migration Coordinator
employer: 
location: Aberdeen
region: North Scotland
salary: £38999 - £39000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £39,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 21e2c2104b761b0c2b45d0a017d14a1829b701f7924917abffcb5618d9e94d2a
---

---
action:
POSS | JobG8 | North Scotland | Elgin | £40000 per year | Service Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 108257604
title: Service Manager
employer: 
location: Elgin
region: North Scotland
salary: £40000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 271d2065b9352b08f5d63cc2d371671a92de0a2fb48e2a53472aad3848f51536
---

---
action:
POSS | JobG8 | North Scotland | Fraserburgh | £40000 per year | Service Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 108258130
title: Service Manager
employer: 
location: Fraserburgh
region: North Scotland
salary: £40000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: f0d2efc0abd9c577bc86aa7f95ff2ab9822b589b3ef121de5b16c6ccf664427a
---

---
action:
POSS | JobG8 | Northamptonshire | Northamptonshire | £23400 - £26520 per year | Accounts Manager / Payroll Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225863407
title: Accounts Manager / Payroll Administrator
employer: 
location: Northamptonshire
region: Northamptonshire
salary: £23400 - £26520 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: ecb147897e8dff1bcfb239cc6073849b8baf1319c31e0c72d4a32da9082304fa
---

---
action:
POSS | JobG8 | Northamptonshire | Northamptonshire | £21312 per year | Service Manager (Northampton)
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 108334958
title: Service Manager (Northampton)
employer: 
location: Northamptonshire
region: Northamptonshire
salary: £21312 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: edad6807171a79c3c15843f5e91592620135e5ad48905178ebf01d629ce25389
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottingham | £15.5 - £16.75 per hour (Weekly) | Support Worker Supported Living
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225881949
title: Support Worker Supported Living
employer: 
location: Nottingham
region: Nottinghamshire
salary: £15.5 - £16.75 per hour (Weekly)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 7fad25d681e9e58c4a66f3429aa6ae7ba94d809b5add0221c16f3edf3b241e88
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225803408
title: Learning Support Assistant
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: ba16b0970e61f549eb0f8592c432fe9436a049a28d45732db3c9369e953a13e6
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £95 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225885123
title: Learning Support Assistant
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £95 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: fbe0c86c1bd9c8d402d77a9e8a640ddf431d5c84d3660ad2fa8aed24a0d1ca14
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £45000 - £50000 per year (plus benefits) | Payroll Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225599921
title: Payroll Manager
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £45000 - £50000 per year (plus benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: salary over £40k under normal selection rules
source_url: 
hub_fingerprint: 70c00435cca860fe09bfa70fce3952f500016937f8ca8165e38ae3c09fb2295f
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £45000 - £50000 per year | Payroll Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225821161
title: Payroll Manager
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £45000 - £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: actual part-time annual earnings over £40k
source_url: 
hub_fingerprint: 7f86f7ad9f282716d5a116813b419c210a4a837e534372351f4787fddfa85ebe
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £23.07 - £25.64 per hour (2 days in office) | Payroll Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225826003
title: Payroll Manager
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £23.07 - £25.64 per hour (2 days in office)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: actual part-time annual earnings over £40k
source_url: 
hub_fingerprint: 7edc62edb346837c0435476c207bb519b85f1643dca75ee3b89aeb5032ecfa4d
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £50000 per year | Payroll Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2423521
title: Payroll Manager
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: salary over £40k under normal selection rules
source_url: 
hub_fingerprint: 5b976dd858048d6593c38d0604370602bd0e6afe4f05c756dc91264322270068
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £45000 - £50000 per year | Payroll Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2427392
title: Payroll Manager
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £45000 - £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: actual part-time annual earnings over £40k
source_url: 
hub_fingerprint: 08fff346790395dcc7ee68b0fbd673c741c0a35b5d6819f5b4ea27151c6b8ab3
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £45000 - £50000 per year | Payroll Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2439007
title: Payroll Manager
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £45000 - £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: actual part-time annual earnings over £40k
source_url: 
hub_fingerprint: 73a1f1a7aebdc7ff2a89ea90b633ce49f5a6222cdbeb1e5ead553a1e7203f7ea
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £15.5 - £16.75 per hour (Weekly) | Support Worker Supported Living
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225881997
title: Support Worker Supported Living
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £15.5 - £16.75 per hour (Weekly)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: c819d5baef9d903f31e30be135d640b078aefeef29d8dc99f96db943fdc5182e
---

---
action:
POSS | JobG8 | Oxfordshire | Oxford | £18.50 per hour | Healthcare Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225831481
title: Healthcare Assistant
employer: 
location: Oxford
region: Oxfordshire
salary: £18.50 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: b98422e22354bf105a82a82dc7ecea839cf6841ef7dae56f381e0f3fae997ebe
---

---
action:
POSS | JobG8 | Oxfordshire | Oxford | £30000 - £31000 per year | Housing Support Officer
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225871373
title: Housing Support Officer
employer: 
location: Oxford
region: Oxfordshire
salary: £30000 - £31000 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 93a7308d45df4dd1628aaeef518b118d1d2badbd4582c0e0c8b91b0ac0e9b8be
---

---
action:
POSS | JobG8 | Oxfordshire | Oxfordshire | £28000 - £30000 per year (+ bonus) | Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225886050
title: Office Manager
employer: 
location: Oxfordshire
region: Oxfordshire
salary: £28000 - £30000 per year (+ bonus)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: e28af3b31b00ab00fd2850a782339103dbf44f620084ce855727dfea65bdc7e9
---

---
action:
POSS | JobG8 | Oxfordshire | Oxfordshire | £28000 - £30000 per year (pro rata) | Part time Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225886084
title: Part time Office Manager
employer: 
location: Oxfordshire
region: Oxfordshire
salary: £28000 - £30000 per year (pro rata)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: c1b871d140f63dd8bdbae30cf169b1944759263abc54b409c9d1f890286f4ce8
---

---
action:
POSS | JobG8 | Oxfordshire | Oxfordshire | £38000 - £40000 per year (Access to excellent benefits package) | Procurement Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225836653
title: Procurement Coordinator
employer: 
location: Oxfordshire
region: Oxfordshire
salary: £38000 - £40000 per year (Access to excellent benefits package)
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £40,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 614242d3bb3c933aab45b596226023f78b94faaa7952eb754d21913e94c0b333
---

---
action:
POSS | JobG8 | Oxfordshire | Oxfordshire | £31870 per year | Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225795205
title: Support Worker
employer: 
location: Oxfordshire
region: Oxfordshire
salary: £31870 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: af56e1a173efe817867ee1e2984676f950a3ea08efa21badc2d41826d7456836
---

---
action:
POSS | JobG8 | Oxfordshire | Oxfordshire | £23.07 per hour | Temporary Finance Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225882378
title: Temporary Finance Manager
employer: 
location: Oxfordshire
region: Oxfordshire
salary: £23.07 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: salary over £40k under normal selection rules
source_url: 
hub_fingerprint: 5bdf654f24b53768fe82d30edd90711a19dc729a91d055092f346ffb16696990
---

---
action:
POSS | JobG8 | Oxfordshire | Witney | £31493 - £34495 per year | Children's Residential Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225709338
title: Children's Residential Support Worker
employer: 
location: Witney
region: Oxfordshire
salary: £31493 - £34495 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: dbe147e1f3900f2400b4436ff24d9a73759852b7e5ac1c81e563550d3b8841b9
---

---
action:
POSS | JobG8 | Scotland West - Glasgow | Glasgow | £157 per daily | Call Centre Advisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225872376
title: Call Centre Advisor
employer: 
location: Glasgow
region: Scotland West - Glasgow
salary: £157 per daily
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: call centre; manual review required: annualised upper salary £40,820 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 88e24a8c766051c50764ea7a0182ba258e3b253bf01afe750c12b4b739b898cd
---

---
action:
POSS | JobG8 | Scotland West - Glasgow | Glasgow | £22.18 per hour (£35,715) | Finance Officer
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225886029
title: Finance Officer
employer: 
location: Glasgow
region: Scotland West - Glasgow
salary: £22.18 per hour (£35,715)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - owner-approved ordinary office role; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 5b2fecc14af799310321863056d6a1c86a9582a2b11a01e16c1c36addd9d663b
---

---
action:
POSS | JobG8 | Somerset | Somerset | £173 per daily | Business Finance Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225879950
title: Business Finance Coordinator
employer: 
location: Somerset
region: Somerset
salary: £173 per daily
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £44,980 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 75b91f0d6832f0c6a9c8e01806d90a8738707dcf7ef8efbd6a2c284a009bb016
---

---
action:
POSS | JobG8 | Somerset | Somerset | £20 - £25 per hour | Payroll Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225793456
title: Payroll Coordinator
employer: 
location: Somerset
region: Somerset
salary: £20 - £25 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: payroll coordinator; manual review required: annualised upper salary £48,750 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 615f6dde44eac7c7ff2da6991bc61ed50d2c07b97acc3995a12f3e17b1c39deb
---

---
action:
POSS | JobG8 | Suffolk | Suffolk | — | Finance Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2444577
title: Finance Manager
employer: 
location: Suffolk
region: Suffolk
salary: 
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: 419ea58f39f982ae3a7239a7477a2642f3a715af45ed193f16a27655acc9ad90
---

---
action:
POSS | JobG8 | Suffolk | Suffolk | £22 - £24 per hour | Logistics Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225860142
title: Logistics Administrator
employer: 
location: Suffolk
region: Suffolk
salary: £22 - £24 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Logistics administration is eligible unless specialist logistics expertise is mandatory; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: d6df9a6ae73956703cc4065f6ca32b07eee16696c3038ba03aa7ea0d3755875d
---

---
action:
POSS | JobG8 | Suffolk | Suffolk | £44000 - £48000 per year | Registered Service Manager 16-18 SIA
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225834929
title: Registered Service Manager 16-18 SIA
employer: 
location: Suffolk
region: Suffolk
salary: £44000 - £48000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 3ff46d212e63e6a3f10ca6941959fdf6fbb82d318eaca4cdb45fe26237f799f9
---

---
action:
POSS | JobG8 | Surrey | Dorking | £92 - £100 per daily (Flexible work, pension) | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225869755
title: Learning Support Assistant
employer: 
location: Dorking
region: Surrey
salary: £92 - £100 per daily (Flexible work, pension)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 1afd589499a5347c7a2079c6d704e4022a223e92812fca164b6b779dd5d68353
---

---
action:
POSS | JobG8 | Surrey | Guildford | £95 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225845715
title: Learning Support Assistant
employer: 
location: Guildford
region: Surrey
salary: £95 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 9cc7c9b32056ea280d491156fccc6e8949315b69dc0a68a6abdcae31c28a59ff
---

---
action:
POSS | JobG8 | Surrey | Horley | £25133 - £26321 per year (Pension,, 24/7 GP service) | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225853168
title: Learning Support Assistant
employer: 
location: Horley
region: Surrey
salary: £25133 - £26321 per year (Pension,, 24/7 GP service)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 965b903c1fcc6cce4e7b6f2966788e363385ec16a73c4c48c8c63adf4b334f03
---

---
action:
POSS | JobG8 | Surrey | Knaphill | £18 - £20 per hour | Children's Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225844588
title: Children's Support Worker
employer: 
location: Knaphill
region: Surrey
salary: £18 - £20 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f0bca91effecec93b29e1ab6edd157d2615a4486dfeba256ae3e50b3ccae3132
---

---
action:
POSS | JobG8 | Surrey | Knaphill | £95 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225847765
title: Learning Support Assistant
employer: 
location: Knaphill
region: Surrey
salary: £95 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: ef9fc15efe4400b68da87c98a1551dd01cd639fc0713bd42c7043e641fe8ac4a
---

---
action:
POSS | JobG8 | Surrey | Knaphill | £18.5 - £20.5 per hour | Waking Night Support Worker GU22
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225812877
title: Waking Night Support Worker GU22
employer: 
location: Knaphill
region: Surrey
salary: £18.5 - £20.5 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 202f9e3cba454ca2a27de072673a7f4394168a3feb0c8b424cbee8c307e9edbb
---

---
action:
POSS | JobG8 | Surrey | Redhill | £30000 - £31000 per year | Housing Support Officer
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225828819
title: Housing Support Officer
employer: 
location: Redhill
region: Surrey
salary: £30000 - £31000 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 8bcca6ea9199c1de8966155cde91810fe25266e72b2620188e56c87fa940a096
---

---
action:
POSS | JobG8 | Surrey | Reigate | £95 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225800217
title: Learning Support Assistant
employer: 
location: Reigate
region: Surrey
salary: £95 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 49877bd54a094dbbe8a6dc86b88135345a22bdd00421c3dd9167132ea9f745fe
---

---
action:
POSS | JobG8 | Sussex | Eastbourne | £21 - £23 per hour | Recovery Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225810561
title: Recovery Worker
employer: 
location: Eastbourne
region: Sussex
salary: £21 - £23 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: b168b8b70677a178026017019de141beece104c6a200c2329ff94a3b9ab7e523
---

---
action:
POSS | JobG8 | Sussex | Sussex | £85 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225804070
title: Learning Support Assistant
employer: 
location: Sussex
region: Sussex
salary: £85 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 0ba3205d44cb6403aa01cac513991dd02fc1e72fcb967e0d21f6cd5d2fc1b3b5
---

---
action:
POSS | JobG8 | Sussex | Sussex | £45000 per year | Special Education Needs Co-ordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225855739
title: Special Education Needs Co-ordinator
employer: 
location: Sussex
region: Sussex
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: co-ordinator; manual review required: annualised upper salary £45,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: ba6b96495091a03569d384b00203e5c90fb8cbe4956c5c88853b1343e274db0d
---

---
action:
POSS | JobG8 | Wales South - Cardiff & Vale | Cardiff | £45000 per year | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225844001
title: Executive Assistant
employer: 
location: Cardiff
region: Wales South - Cardiff & Vale
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: annualised upper salary £45,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 789a95b5f962d8dcf8dc94a8904d27d52426341492ffb0eb1ffc42f7ff5216aa
---

---
action:
POSS | JobG8 | Wales South - Cardiff & Vale | Cardiff | £45000 - £46000 per year | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225871034
title: Executive Assistant
employer: 
location: Cardiff
region: Wales South - Cardiff & Vale
salary: £45000 - £46000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: annualised upper salary £46,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 832b84ed7514a568e8b5aa4be7ec4789a08e8905d7c796aa7f81a1ef596a8c02
---

---
action:
POSS | JobG8 | Wales South - Gwent | Rogerstone | £19.16 per hour | Administrative Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225829957
title: Administrative Assistant
employer: 
location: Rogerstone
region: Wales South - Gwent
salary: £19.16 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - title register: high-confidence title pattern: administrative assistant; manual review required: annualised upper salary £37,362 exceeds regional review point £37,000
source_url: 
hub_fingerprint: a34655e66314289424097c11effae49d79cd912d7e044d23f4b19d1ec1c5d60b
---

---
action:
POSS | JobG8 | Wales South - Gwent | Usk | £21 - £24.2 per hour | Senior Finance Business Partner
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225829232
title: Senior Finance Business Partner
employer: 
location: Usk
region: Wales South - Gwent
salary: £21 - £24.2 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: actual part-time annual earnings over £40k
source_url: 
hub_fingerprint: 7c01cc54e14bc53b34b9ba21bb22eac963082b68b27bcc71377c1f4f640c4b73
---

---
action:
POSS | JobG8 | Wales South - Gwent | Usk | £21.00 - £24.20 per hour | Senior Finance Business Partner
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2444845
title: Senior Finance Business Partner
employer: 
location: Usk
region: Wales South - Gwent
salary: £21.00 - £24.20 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: actual part-time annual earnings over £40k
source_url: 
hub_fingerprint: 30c946c42c05e82b360aac491c940be0a83e540629043031fb43a7cff4257b51
---

---
action:
POSS | JobG8 | Wales South - Swansea Bay | Bridgend | £35000 - £40000 per year (excellent benefits) | Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225800333
title: Office Manager
employer: 
location: Bridgend
region: Wales South - Swansea Bay
salary: £35000 - £40000 per year (excellent benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 1067627e632d11fba5c21c5c40b8ef004eefea530a0f845532d98d4f30224ed1
---

---
action:
POSS | JobG8 | West Midlands - Coventry & Warwickshire | Warwickshire | £28,000 - £32,000 per year | Accounts Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2395951
title: Accounts Administrator
employer: 
location: Warwickshire
region: West Midlands - Coventry & Warwickshire
salary: £28,000 - £32,000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Basic accounts administration is transferable unless specialist qualifications are mandatory; manual review required: description appears to make specialist qualifications or substantial prior experience mandatory
source_url: 
hub_fingerprint: eba636aaacf1e42634377498093ff7237b0e9dff5b739e62cc494f86656e51c0
---

---
action:
POSS | JobG8 | West Midlands - Coventry & Warwickshire | Warwickshire | £40000 per year | Credit Controller
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2414056
title: Credit Controller
employer: 
location: Warwickshire
region: West Midlands - Coventry & Warwickshire
salary: £40000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: credit controller; manual review required: annualised upper salary £40,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 28f99674c1c6fb241b86430804382eb4fcc7328c7709a2094e23ca92806d8c5f
---

---
action:
POSS | JobG8 | West Midlands - Coventry & Warwickshire | Warwickshire | £21 per hour | Customer Service Support Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225787869
title: Customer Service Support Coordinator
employer: 
location: Warwickshire
region: West Midlands - Coventry & Warwickshire
salary: £21 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: customer service support; manual review required: annualised upper salary £40,950 exceeds regional review point £37,000
source_url: 
hub_fingerprint: a5ee9b5e3857e6560a38f5c31871cfa94d095f415be924c0607f81d0f30b5ed4
---

---
action:
POSS | JobG8 | West Midlands - Coventry & Warwickshire | Warwickshire | £42000 per year | Service Advisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 108384122
title: Service Advisor
employer: 
location: Warwickshire
region: West Midlands - Coventry & Warwickshire
salary: £42000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - owner-approved ordinary office role; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: bca83b793f0ef0e3ceb1c04bd98e8c8c8553527ad8d418dfc39638ccce1d642a
---

---
action:
POSS | JobG8 | Wiltshire | Salisbury | £26200 per year | Housing Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225821606
title: Housing Support Worker
employer: 
location: Salisbury
region: Wiltshire
salary: £26200 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 369923641a0960768dc839bec5a782824dfc36eb873139231fce3e1cb297338f
---

---
action:
POSS | JobG8 | Wiltshire | Wiltshire | £15.47 per hour | Care Assistant - Bank - Care Home
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225867563
title: Care Assistant - Bank - Care Home
employer: 
location: Wiltshire
region: Wiltshire
salary: £15.47 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: cb4188b5f60995c445c5589c9e5d64a275ffe798f282de961a2cacb0718bb7a4
---

---
action:
POSS | JobG8 | Yorkshire - North | Scarborough | £40,000 per year | Value Stream Scheduler
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 108283303
title: Value Stream Scheduler
employer: 
location: Scarborough
region: Yorkshire - North
salary: £40,000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: scheduler; manual review required: annualised upper salary £40,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 4ec8b2650cd76bc8dd42c8e70ddf4df0f4bfff75c05031f6e7ba6c8a8ee98d61
---

---
action:
POSS | JobG8 | Yorkshire - South | Doncaster | £15.75 per hour | Care Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225826966
title: Care Assistant
employer: 
location: Doncaster
region: Yorkshire - South
salary: £15.75 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 915cc915934913b7640cd38087b3e63b772cace5ab5ccf4a4b23ae654a7714f6
---

---
action:
POSS | JobG8 | Yorkshire - South | Doncaster | £100 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225836885
title: Learning Support Assistant
employer: 
location: Doncaster
region: Yorkshire - South
salary: £100 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 1946b4504094cb5487f58580ecb07af4d77e516eb9cfc219743d8ab2bc180930
---

---
action:
POSS | JobG8 | Yorkshire - West | Bradford | £157 per daily | Call Centre Advisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225872443
title: Call Centre Advisor
employer: 
location: Bradford
region: Yorkshire - West
salary: £157 per daily
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: call centre; manual review required: annualised upper salary £40,820 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 67a137533acf30de95d3e1357643b7c1722ca3bf1298c7d54e6428aa349ed0a9
---

---
action:
POSS | JobG8 | Yorkshire - West | Bradford | £25 per hour | Highways Technical Administrator - Section 278 / Section 38
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225827271
title: Highways Technical Administrator - Section 278 / Section 38
employer: 
location: Bradford
region: Yorkshire - West
salary: £25 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: aca5a5871710051e57d5fa012f272ac6ac1ed416b00ae28227a17764c18b1970
---

---
action:
POSS | JobG8 | Yorkshire - West | Bradford | £18 - £19 per hour | Housing Support Officer
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225817936
title: Housing Support Officer
employer: 
location: Bradford
region: Yorkshire - West
salary: £18 - £19 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 349f051ff8674a5ed87583b152444de508e09362b816dd057ce42eab2e9a5b17
---

---
action:
POSS | JobG8 | Yorkshire - West | Halifax | £95 - £120 per daily | Behaviour Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225871655
title: Behaviour Support Worker
employer: 
location: Halifax
region: Yorkshire - West
salary: £95 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: ec045e473688190e7169afeba2de813e12559f8d858f166bb58d6d881f4cc7df
---

---
action:
POSS | JobG8 | Yorkshire - West | Leeds | £38000 - £40000 per year | Service Department Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225880784
title: Service Department Coordinator
employer: 
location: Leeds
region: Yorkshire - West
salary: £38000 - £40000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed advert confirms customer-facing service administration; manual review required: annualised upper salary £40,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: f1b67cd0c6f59218b35ab3d19b52d1669a335f1e552603a1a6b0df9c24425952
---

---
action:
POSS | JobG8 | Yorkshire - West | Wakefield | £17.5 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225881537
title: Learning Support Assistant
employer: 
location: Wakefield
region: Yorkshire - West
salary: £17.5 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 6b2e58c1cd15167304d8202c936f02f4cd3c755a275e709ae5ae4b17d5188bd3
---

---
action:
POSS | JobG8 | Yorkshire - West | Wakefield | £95 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225884504
title: Learning Support Assistant
employer: 
location: Wakefield
region: Yorkshire - West
salary: £95 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f5a8cba7718f3a52798ac76cea91c0965a24dfc8bf9caf4e6f557641dee361b6
---
