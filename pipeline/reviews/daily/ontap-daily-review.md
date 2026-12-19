# Ontap daily job review

> **NOT READY TO REVIEW — waiting for: NEJobs, VONNE, Teaching Vacancies**
> Do not start reviewing yet. Rebuild this review after those source refreshes complete.

review_date: 2026-12-19
generated_at: 2026-12-19T07:54:59+00:00

**220 job(s) await a human decision; 0 already answered (220 review rows).**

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
| JobG8 | OK | 2026-12-19 | 220 | — |
| NEJobs | STALE | 2026-09-18 | 0 | — |
| VONNE | STALE | 2026-12-18 | 0 | — |
| Teaching Vacancies | STALE | 2026-12-18 | 0 | — |
| NHS Jobs | OK | 2026-12-19 | 0 | automatic Tier A/B publish; NHS POSS stays in the NHS-specific review and is optional |

> **Attention:** one or more active source reviews are stale or missing. Those sources contribute no jobs to this file and must not be treated as zero inventory.

## JobG8 — 220 to review

---
action:
POSS | JobG8 | Bedfordshire | Bedfordshire | £35000 - £37000 per year | Credit Control & Billing Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225930258
title: Credit Control & Billing Manager
employer: 
location: Bedfordshire
region: Bedfordshire
salary: £35000 - £37000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: ac20727015a3a6e2fc15c06851dacc9ae10a4123c99afe99f0135147d721218b
---

---
action:
POSS | JobG8 | Bedfordshire | Bedfordshire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569226
title: Junior Project Coordinator
employer: 
location: Bedfordshire
region: Bedfordshire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 37847ff450522b0f2fff6f17d286a85bdb5fc21687981a407476388fffa049ae
---

---
action:
POSS | JobG8 | Bedfordshire | Bedfordshire | £19.47 - £20.46 per hour (PAYE rate) | Legal Assistant - Debt Recovery
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225948835
title: Legal Assistant - Debt Recovery
employer: 
location: Bedfordshire
region: Bedfordshire
salary: £19.47 - £20.46 per hour (PAYE rate)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: legal assistant; manual review required: annualised upper salary £39,897 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 23f73ef54ecc5d7902137f63757b316d0820975f10124d7525f2816a91030c57
---

---
action:
POSS | JobG8 | Berkshire | Berkshire | £30000 - £35000 per year (Plus Benefits) | Bookkeeper / Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225902455
title: Bookkeeper / Office Manager
employer: 
location: Berkshire
region: Berkshire
salary: £30000 - £35000 per year (Plus Benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: f7593fe980e18b420c52e3be1228abcbb84a00ffa17d1d64520bb69589883595
---

---
action:
POSS | JobG8 | Berkshire | Berkshire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566232
title: Junior Project Coordinator
employer: 
location: Berkshire
region: Berkshire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: ab8cc858248f6edabfdb1fa7760b851bfeb88a2e00d66d9be03f38ec0cf6909e
---

---
action:
POSS | JobG8 | Berkshire | Berkshire | £17.5 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225936495
title: Learning Support Assistant
employer: 
location: Berkshire
region: Berkshire
salary: £17.5 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f09ba0f9966755385f8947c39082a47cbff1e88cf1d0950f260f27fc50d159f5
---

---
action:
POSS | JobG8 | Berkshire | Bracknell | £31200 - £32300 per year | Waking Night Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225432422
title: Waking Night Support Worker
employer: 
location: Bracknell
region: Berkshire
salary: £31200 - £32300 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 6b6e62db9e143e7e08e636c8b837f074c624eaf5173b24e65c75b217e86a2147
---

---
action:
POSS | JobG8 | Berkshire | Maidenhead | £22225 - £23795 per year | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225945684
title: Learning Support Assistant
employer: 
location: Maidenhead
region: Berkshire
salary: £22225 - £23795 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 8ef17bc4bf0edb31890d33c62080e76710683dd27efc5cd9d66d7f59449a5bdf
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
POSS | JobG8 | Berkshire | Windsor | £90 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225907896
title: Learning Support Assistant
employer: 
location: Windsor
region: Berkshire
salary: £90 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: c8b3ad9b7a4b728db4646b0dee579d82bb1b9ea634e0fd3575347ca79eae592a
---

---
action:
POSS | JobG8 | Berkshire | Wokingham | £20 - £24 per hour | Recovery Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225927319
title: Recovery Worker
employer: 
location: Wokingham
region: Berkshire
salary: £20 - £24 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: ca1180eb40234adb13f4182b3e86cd1e9d2d5276003343f1d06b94c2f0e2c6f6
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
POSS | JobG8 | Bristol & Bath | Bristol | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569228
title: Junior Project Coordinator
employer: 
location: Bristol
region: Bristol & Bath
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: ace4776d8a2646b735d6be142f4469b1a0176cf129f8fe75961ad1d4f4ac5024
---

---
action:
POSS | JobG8 | Buckinghamshire | Buckinghamshire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566093
title: Junior Project Coordinator
employer: 
location: Buckinghamshire
region: Buckinghamshire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 89d2c360e6261a16170399fcc1451bd8ca6b08985f6e6790418be99d63ff9afc
---

---
action:
POSS | JobG8 | Buckinghamshire | Buckinghamshire | £45000 per year | Service Advisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2567098
title: Service Advisor
employer: 
location: Buckinghamshire
region: Buckinghamshire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - owner-approved ordinary office role; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: edb616aeb4adba114f8f9c87ba9492920d7fcf531f477dea6cabc844a47ca50d
---

---
action:
POSS | JobG8 | Cambridgeshire | Cambridge | £40000 - £50000 per year (Benefits) | Demand and Inventory Planner (Hybrid, UK and Europe)
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225902295
title: Demand and Inventory Planner (Hybrid, UK and Europe)
employer: 
location: Cambridge
region: Cambridgeshire
salary: £40000 - £50000 per year (Benefits)
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: planner; manual review required: annualised upper salary £50,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 8b67b1c1377296886f3280515ce44a421f56b0779a9b8f23937551b5a39f24eb
---

---
action:
POSS | JobG8 | Cambridgeshire | Cambridge | £38000 - £42000 per year | HR & Payroll Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225943496
title: HR & Payroll Coordinator
employer: 
location: Cambridge
region: Cambridgeshire
salary: £38000 - £42000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: payroll coordinator; manual review required: annualised upper salary £42,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: fd5b802ef16974da2004566ecf2283641c2baa9d8dc226671ded8a21b175b2a7
---

---
action:
POSS | JobG8 | Cambridgeshire | Peterborough | £33000 - £35000 per year (plus excellent benefits) | Customer Service Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225934683
title: Customer Service Manager
employer: 
location: Peterborough
region: Cambridgeshire
salary: £33000 - £35000 per year (plus excellent benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 16db0f0bbb5fc70bbace9b7ec91dbf91a65d6e0857723e78425de7fd32283c21
---

---
action:
POSS | JobG8 | Cumbria - South | Appleby-in-westmorland | £32211 - £34811 per year | Childrens Residential Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225942344
title: Childrens Residential Support Worker
employer: 
location: Appleby-in-westmorland
region: Cumbria - South
salary: £32211 - £34811 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 5efd549c7e4762227b08b03dff43fe07a36da6f03c83674148733d86a96dde7e
---

---
action:
POSS | JobG8 | Cumbria - South | Kirkby Stephen | £32211 - £34811 per year | Childrens Residential Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225942341
title: Childrens Residential Support Worker
employer: 
location: Kirkby Stephen
region: Cumbria - South
salary: £32211 - £34811 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: b4fc2c302a6bb567a97e9f20b8d3ccbcfcf44deca83633b72c3bceb40c02effc
---

---
action:
POSS | JobG8 | Derbyshire | Derbyshire | £35000 - £45000 per year (+ Benefits) | HR Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225939935
title: HR Manager
employer: 
location: Derbyshire
region: Derbyshire
salary: £35000 - £45000 per year (+ Benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: d6d630532f0a5c6ea562dcaa96bcfdfad534344ac810dc285029e52d3194a328
---

---
action:
POSS | JobG8 | Derbyshire | Derbyshire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569241
title: Junior Project Coordinator
employer: 
location: Derbyshire
region: Derbyshire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 9d99ee415aebd1c2da7c43902528bb463e965531301d347bd1de48221fd064e6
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
POSS | JobG8 | Dorset | Dorset | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569229
title: Junior Project Coordinator
employer: 
location: Dorset
region: Dorset
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 97309c141968825382905415589b4d468bdfb02629ae506bb091c49fa2f7192d
---

---
action:
POSS | JobG8 | Dorset | Dorset | £40000 per year | P0328 - Stores & Logistics Coordinator (Portland)
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225895414
title: P0328 - Stores & Logistics Coordinator (Portland)
employer: 
location: Dorset
region: Dorset
salary: £40000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £40,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 03c3b77137c886d8877f03367cb65b62a9de61440efc9890180a97b33b763612
---

---
action:
POSS | JobG8 | Dorset | Dorset | £22 - £24 per hour (great permanent benefits) | Part-Time Finance Manager - Bookkeeper
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225928564
title: Part-Time Finance Manager - Bookkeeper
employer: 
location: Dorset
region: Dorset
salary: £22 - £24 per hour (great permanent benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 29015f1de05a5dcac77889982d2fbac1965118345cb5176fd8cfc7b466137e81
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
POSS | JobG8 | Essex | Canvey Island | £93.86 - £99.86 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225947889
title: Learning Support Assistant
employer: 
location: Canvey Island
region: Essex
salary: £93.86 - £99.86 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 8e7a00a4dd58607c907ff7e5bff55ad111851ecc65ef81cbdbab72a1d52f9ab2
---

---
action:
POSS | JobG8 | Essex | Chelmsford | £100 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225903699
title: Learning Support Assistant
employer: 
location: Chelmsford
region: Essex
salary: £100 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 7a6e24a27aa30c7ba5b3f2585147c2a18c4371f7609df668fab2a1fe637d66ca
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
POSS | JobG8 | Essex | Colchester | £16 per hour | Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225934266
title: Support Worker
employer: 
location: Colchester
region: Essex
salary: £16 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: c8e77e1291501da4f0858f25d6185c9fb130bd8177e9fc13cc8668c9b4b56612
---

---
action:
POSS | JobG8 | Essex | Epping | £100 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225934082
title: Learning Support Assistant
employer: 
location: Epping
region: Essex
salary: £100 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 57af5414d1b173020258cc345aff7f753f2c6b813c1270adefeb9f4580c32645
---

---
action:
POSS | JobG8 | Essex | Essex | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566282
title: Junior Project Coordinator
employer: 
location: Essex
region: Essex
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 6644b265d34530b99c38eb16f8ede967d52d5ed41373ce9a2215a20596408e55
---

---
action:
POSS | JobG8 | Essex | Essex | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569227
title: Junior Project Coordinator
employer: 
location: Essex
region: Essex
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: eb5cc9d566cfb06f65c561ed2d9b0aab45d5900f7058252f7638c3e1ad2b99b4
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
POSS | JobG8 | Essex | Essex | £90 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225894427
title: Learning Support Assistant
employer: 
location: Essex
region: Essex
salary: £90 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 21cdd06468ed7db3943b7ad7224b88b838b0d8fc37b0cfe989c9cde5c015b1db
---

---
action:
POSS | JobG8 | Essex | Essex | £93 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225917222
title: Learning Support Assistant
employer: 
location: Essex
region: Essex
salary: £93 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 434a730269474b5d1ad20b19294b3f383104028f8facdf6d3dd7a187d4434776
---

---
action:
POSS | JobG8 | Essex | Essex | £95 - £105 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225944360
title: Learning Support Assistant
employer: 
location: Essex
region: Essex
salary: £95 - £105 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 3c2f1e0b0d0e899d53cbc1f757d643262b65bfe7fabc8605864c928fdd646a66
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
POSS | JobG8 | Essex | Rochford | £93.86 - £99.86 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225947941
title: Learning Support Assistant
employer: 
location: Rochford
region: Essex
salary: £93.86 - £99.86 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 02830aacf344539219de717c2469583ccaa691050e70673ba40542589efb4288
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
POSS | JobG8 | Greater Manchester - Manchester & Salford | Manchester | £18.82 per hour | Family Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225917185
title: Family Support Worker
employer: 
location: Manchester
region: Greater Manchester - Manchester & Salford
salary: £18.82 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 5b8f18759bc5afd7e3b43cb6069c82d436b6c76a8c89a738a0d42d5972190087
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Manchester | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569249
title: Junior Project Coordinator
employer: 
location: Manchester
region: Greater Manchester - Manchester & Salford
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 94435af3dffb4fd1d314894035c37bd60036ae0916cc37f9d407b37670321a07
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Manchester | £97 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225948337
title: Learning Support Assistant
employer: 
location: Manchester
region: Greater Manchester - Manchester & Salford
salary: £97 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 85dd9587ea808af29f609a7f6901a9a5a2d8f2e26fbd938e8d16325f6eb3ac76
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Manchester | £100 - £120 per daily (DOE, paid PAYE) | Pastoral Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225939699
title: Pastoral Support Worker
employer: 
location: Manchester
region: Greater Manchester - Manchester & Salford
salary: £100 - £120 per daily (DOE, paid PAYE)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 689e4e4a60406c65e7a11bb5f5513577c49a3cb768533ea0bb2004ba825454a7
---

---
action:
POSS | JobG8 | Greater Manchester - Manchester & Salford | Salford | £18 - £19 per hour | Young Persons Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225933604
title: Young Persons Support Worker
employer: 
location: Salford
region: Greater Manchester - Manchester & Salford
salary: £18 - £19 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: cefdb31cc5ae236db13990a215e60fd85bc74e5cb227e8997e59ee01ab5fe9bd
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
POSS | JobG8 | Hampshire | Emsworth | £17915 per year (Actual starting salary) | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225929069
title: Learning Support Assistant
employer: 
location: Emsworth
region: Hampshire
salary: £17915 per year (Actual starting salary)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 413b2a8daa35aa32af444ed6576a34b51107e54be8b670d437a8dcd30e6364cb
---

---
action:
POSS | JobG8 | Hampshire | Hampshire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566090
title: Junior Project Coordinator
employer: 
location: Hampshire
region: Hampshire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: be6b33e4d0b70d494b640bd22c3686d5433a598c3e0984783e573535c0fffdcc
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
POSS | JobG8 | Hampshire | Hampshire | £43000 - £48000 per year (£33-38k basic, £56000 OTE) | Service Advisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225907631
title: Service Advisor
employer: 
location: Hampshire
region: Hampshire
salary: £43000 - £48000 per year (£33-38k basic, £56000 OTE)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - owner-approved ordinary office role; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: a653c0fcd58bd8150fd57ffb288282e90bbf0c4d884ae17ff3cfa4e1e4c09752
---

---
action:
POSS | JobG8 | Hampshire | Hampshire | £22 per hour | Stage 1 Complaints Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225911492
title: Stage 1 Complaints Administrator
employer: 
location: Hampshire
region: Hampshire
salary: £22 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: cb4cfccca3381433679a1966c6852a7f4cbf4ef11892f02085c02d7cf0ac2193
---

---
action:
POSS | JobG8 | Hampshire | Portsmouth | £96 - £105 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225096597
title: Learning Support Assistant
employer: 
location: Portsmouth
region: Hampshire
salary: £96 - £105 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: cbe157d94d4e52a7060ff65b4b20076517f301e69fb134e7852c3c9faaf6bd2b
---

---
action:
POSS | JobG8 | Hampshire | Romsey | £95 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225902070
title: Learning Support Assistant
employer: 
location: Romsey
region: Hampshire
salary: £95 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f0929bad38c31872b98aa4f088ba2250fda6637c2bd1e5ed846848fd4dea8133
---

---
action:
POSS | JobG8 | Hertfordshire | Hertfordshire | £35000 - £45000 per year | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225910459
title: Executive Assistant
employer: 
location: Hertfordshire
region: Hertfordshire
salary: £35000 - £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: description appears to make specialist qualifications or substantial prior experience mandatory
source_url: 
hub_fingerprint: 0e155f724f28b22a49f93fad788d441e20f560c7db44f7e0c9a32c910de23efe
---

---
action:
POSS | JobG8 | Hertfordshire | Hertfordshire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566233
title: Junior Project Coordinator
employer: 
location: Hertfordshire
region: Hertfordshire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 6a7ccf3753c69fd55f64f93e30436d0b582fe5916df1ff44f50de5acb37358d1
---

---
action:
POSS | JobG8 | Hertfordshire | Hertfordshire | £26847 - £29071 per year | Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225907613
title: Office Manager
employer: 
location: Hertfordshire
region: Hertfordshire
salary: £26847 - £29071 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 5e7981347b5ab9bbf38c2edb45d86f1e22b558bacea55751a9cb54fd6790bd48
---

---
action:
POSS | JobG8 | Hertfordshire | Hertfordshire | £24.19 per hour | Technical Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2567064
title: Technical Administrator
employer: 
location: Hertfordshire
region: Hertfordshire
salary: £24.19 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - title register: high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 9378a68736a76d291a72364eeaaa98fcb0e94dc8110188bf067a77145a80be3b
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
POSS | JobG8 | Kent | Kent | £19.00 per hour | Children support worker - weekends
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225920576
title: Children support worker - weekends
employer: 
location: Kent
region: Kent
salary: £19.00 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 79c66c72bc5640320a9b13828e9af78d704a3e7ba5cc9e41b73d3019dab42f18
---

---
action:
POSS | JobG8 | Kent | Kent | £18.50 per hour | Healthcare Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225924616
title: Healthcare Assistant
employer: 
location: Kent
region: Kent
salary: £18.50 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 11a92754606653c2a9cf920d20ec3864271fb23666783531737fb74cfa8cced7
---

---
action:
POSS | JobG8 | Kent | Kent | £750 to £850 per week | Living care worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225920675
title: Living care worker
employer: 
location: Kent
region: Kent
salary: £750 to £850 per week
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 83ca1ccd115bcce62673bb6a05f2d1451136fc8f0249a11e6432911b7828021b
---

---
action:
POSS | JobG8 | Kent | Kent | £41000 - £44485 per year | Service Advisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566869
title: Service Advisor
employer: 
location: Kent
region: Kent
salary: £41000 - £44485 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - owner-approved ordinary office role; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: aaa4fe993ccdda0673b3347347c4a5f9fa228d4444021cfa0ba8d8a8eb95f256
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
POSS | JobG8 | Lancashire - Central | Chorley | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569251
title: Junior Project Coordinator
employer: 
location: Chorley
region: Lancashire - Central
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 504be2715d2d404bab7bcd2e060952447d087af2cb309b5e4f4f6eb10750c81f
---

---
action:
POSS | JobG8 | Lancashire - Central | Penwortham | £39055 - £42455 per year (37 hours per week, full year) | IT Service Delivery Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225933428
title: IT Service Delivery Manager
employer: 
location: Penwortham
region: Lancashire - Central
salary: £39055 - £42455 per year (37 hours per week, full year)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: ac9e4ccbf8fd261ae0d8016e65f403264d67cd9aa78a9f351fdc4ffa72967d9d
---

---
action:
POSS | JobG8 | Leicestershire | Leicestershire | £40000 per year | HGV Parts Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 108457532
title: HGV Parts Coordinator
employer: 
location: Leicestershire
region: Leicestershire
salary: £40000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £40,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: ac8f1ba0674a69c42a13da29e16a0e6baceac96777cf47e0bd30f8f6b400bfe2
---

---
action:
POSS | JobG8 | Leicestershire | Leicestershire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569240
title: Junior Project Coordinator
employer: 
location: Leicestershire
region: Leicestershire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 5ce9ae4d7ae3db4c88a80acdd44af2ae2663793210eda1dcf1f8c3463624456c
---

---
action:
POSS | JobG8 | Leicestershire | Leicestershire | £32000 per year | Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225905380
title: Office Manager
employer: 
location: Leicestershire
region: Leicestershire
salary: £32000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 3cfe380bf410783492089926909b3779b03fa455a48f2770a4b96637b38bd222
---

---
action:
POSS | JobG8 | Leicestershire | Leicestershire | £35000 - £45000 per year | Payroll Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225893962
title: Payroll Manager
employer: 
location: Leicestershire
region: Leicestershire
salary: £35000 - £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: a8ada0b646af1af1acc21d0926dd12a06a47dde8ad1b8df564dff6353aebd233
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
POSS | JobG8 | London | Bexley | £110 - £125 per daily | Behaviour Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225893481
title: Behaviour Support Worker
employer: 
location: Bexley
region: London
salary: £110 - £125 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 80a4eed1899c90a0f36817cfeff3bf9c0b6332eb5e6864bde2ac43a763bcf440
---

---
action:
POSS | JobG8 | London | Borehamwood | £85.5 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225920748
title: Learning Support Assistant
employer: 
location: Borehamwood
region: London
salary: £85.5 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f053d676e8965dddb4285e64669d54a32467aedd865e2911d9c2e80a43097140
---

---
action:
POSS | JobG8 | London | Brent | £80 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225925459
title: Learning Support Assistant
employer: 
location: Brent
region: London
salary: £80 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 67b21dfbd8658ff95a595dda6ee7a98f10f41466b24b528aae005bfbbd28cf98
---

---
action:
POSS | JobG8 | London | City | £27976 per year | Housing Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225936902
title: Housing Support Worker
employer: 
location: City
region: London
salary: £27976 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: eec163ffbb5ad718e6e3f18495b2061703da366d8aa1a5d7a1a2d86ade3b659d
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
POSS | JobG8 | London | City | £16 - £17.5 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225915081
title: Learning Support Assistant
employer: 
location: City
region: London
salary: £16 - £17.5 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: bafb406322a2a448c4df5ec2b1fde2e3c9a9d0b5d09de11d21d8166e8f8c811f
---

---
action:
POSS | JobG8 | London | City | £21 - £23 per hour | Recovery Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225371677
title: Recovery Worker
employer: 
location: City
region: London
salary: £21 - £23 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: a331243a1164838578d80f8133e8d081dbcbaa8042a77f395b77b1c835f6b54c
---

---
action:
POSS | JobG8 | London | City | £22 - £23 per hour | Recovery Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225497631
title: Recovery Worker
employer: 
location: City
region: London
salary: £22 - £23 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 2b88c1637477944feedb8bb14fcb3ec9c33c3310b10c8f007c5c77b3d9d5d2ea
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
POSS | JobG8 | London | City Of Westminster | £95 - £110 per daily (Depending on experience) | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225927929
title: Learning Support Assistant
employer: 
location: City Of Westminster
region: London
salary: £95 - £110 per daily (Depending on experience)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: d756388333ec8e0b6ae1a52d2ec18b77803da44f5ce8d938fadb6177509bf736
---

---
action:
POSS | JobG8 | London | Croydon | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566088
title: Junior Project Coordinator
employer: 
location: Croydon
region: London
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 8c47992e927bcf47e4b77d353438a10da6b1fa53cec6eda4a3a12d82e3ee533b
---

---
action:
POSS | JobG8 | London | Enfield | £50000 per year | Service Advisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2679874
title: Service Advisor
employer: 
location: Enfield
region: London
salary: £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - owner-approved ordinary office role; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 052b4d2c2ffbf4ff19241ea8ea51150e3eeba30d0175f2d71ebbaffeb920b31d
---

---
action:
POSS | JobG8 | London | Hackney | £100 - £110 per daily | Behaviour support worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225901173
title: Behaviour support worker
employer: 
location: Hackney
region: London
salary: £100 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 15d67d1eba5bc85805f441ad4301d67654a6dcd15114e24066bfa109b459a471
---

---
action:
POSS | JobG8 | London | Harrow | £40000 - £50000 per year | HR Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225927444
title: HR Manager
employer: 
location: Harrow
region: London
salary: £40000 - £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 12525a88755eb6263eec73bcfd456c730bc09861c1a717cc916ac2c85b399309
---

---
action:
POSS | JobG8 | London | Harrow | £105 - £140 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225900015
title: Learning Support Assistant
employer: 
location: Harrow
region: London
salary: £105 - £140 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 6fd55174055157db4abf76c1320be436db30ce09fc4c8408c06e92f6407c9200
---

---
action:
POSS | JobG8 | London | Harrow | £100 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225948541
title: Learning Support Assistant
employer: 
location: Harrow
region: London
salary: £100 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 740ad76230728c110b8efc753c0e4ec55daa652308c1ebb56f714500f011b071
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
POSS | JobG8 | London | Hillingdon | £20 - £24 per hour | Housing Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225895240
title: Housing Support Worker
employer: 
location: Hillingdon
region: London
salary: £20 - £24 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 38bc75a711ed1f7777cddf72054dcff1ba58af817f7d50145753f26251b35446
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
POSS | JobG8 | London | Lambeth | £95 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225924122
title: Learning Support Assistant
employer: 
location: Lambeth
region: London
salary: £95 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 4437511e4582ef427067a27fbb2fa4c377ad4093efd171fbaa3f8dec04351f14
---

---
action:
POSS | JobG8 | London | London | £20.8 per hour | Administrator / Customer Services Professional
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225857828
title: Administrator / Customer Services Professional
employer: 
location: London
region: London
salary: £20.8 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 0b0c4c1e11472c9d2f46726bec774f3b8bead2fbe564145a9dd86f94992eb5f5
---

---
action:
POSS | JobG8 | London | London | £19 per hour | Adults Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225947721
title: Adults Support Worker
employer: 
location: London
region: London
salary: £19 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 60e0ad322e7f81ef04a41e32831fc337f550a2324e2773294b609dcabc7bf854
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
POSS | JobG8 | London | London | £24 per hour | Business Support Officer
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225943690
title: Business Support Officer
employer: 
location: London
region: London
salary: £24 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - General business support is transferable unless additional specialist wording appears; manual review required: annualised upper salary £46,800 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 6823a13a4b92bd45160ad52b4a4622be1a4eebbac70dd9f0dbdd260240e294ea
---

---
action:
POSS | JobG8 | London | London | £45000 per year (Benefits) | Buy-to-Let Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225923164
title: Buy-to-Let Administrator
employer: 
location: London
region: London
salary: £45000 per year (Benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 2a67bdf86df1e558cef9d438642dba1fd3a53ea88b95604f113cca60d85f1352
---

---
action:
POSS | JobG8 | London | London | £22.24 per hour (PAYE) | Careline Business Support Officer
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225945360
title: Careline Business Support Officer
employer: 
location: London
region: London
salary: £22.24 per hour (PAYE)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: business support officer; manual review required: annualised upper salary £43,368 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 2f977470884be5f80ffd8289536b8a4244e1c369357be65e15e871b77cad6c6c
---

---
action:
POSS | JobG8 | London | London | £23.65 per hour | Change & Training Support Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225912584
title: Change & Training Support Administrator
employer: 
location: London
region: London
salary: £23.65 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 1d92b33e8f6232278be1524a59dc458b06c143429fd9952c1ef76a69004951bb
---

---
action:
POSS | JobG8 | London | London | £21 per hour | Complaints Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_224235157
title: Complaints Administrator
employer: 
location: London
region: London
salary: £21 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - title register: high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 5a4db79e6331a15a942fc82c411f652bf0dd7bfdc301de719f29c209ba9a5524
---

---
action:
POSS | JobG8 | London | London | £22 per hour | Complaints Handler
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225924952
title: Complaints Handler
employer: 
location: London
region: London
salary: £22 per hour
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: complaints handler; manual review required: annualised upper salary £42,900 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 2e7d1eb1a53cd9e3825ea12be16792e2aca1a1c716d1389db7a9ea83dcbb6f1f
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
POSS | JobG8 | London | London | £23.62 per hour | Early Years High Needs Co-ordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225899574
title: Early Years High Needs Co-ordinator
employer: 
location: London
region: London
salary: £23.62 per hour
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: co-ordinator; manual review required: annualised upper salary £46,059 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 948ab63efbad12ceb5296838291564f86385496a5bb030583df393c358e757a8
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
POSS | JobG8 | London | London | Competitive | Executive Assistant & Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225943394
title: Executive Assistant & Office Manager
employer: 
location: London
region: London
salary: Competitive
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time earnings are unclear
source_url: 
hub_fingerprint: 3f62e1f21d928af4e5df0eea2348452205bb664df2e6e02d469b72b0dbbf5df3
---

---
action:
POSS | JobG8 | London | London | £42000 - £45000 per year | Finance Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225892539
title: Finance Manager
employer: 
location: London
region: London
salary: £42000 - £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: salary over £40k under normal selection rules
source_url: 
hub_fingerprint: 0018c12f08f4795b6bd46cc0389042144dd062061ae295683ec8a9523c87021f
---

---
action:
POSS | JobG8 | London | London | £25 - £27 per hour | Housing Support Officer
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225900005
title: Housing Support Officer
employer: 
location: London
region: London
salary: £25 - £27 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 1153de7582bb06589c391f3a03aab09b21475863ad8e8fae818207cc1e5cc970
---

---
action:
POSS | JobG8 | London | London | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566085
title: Junior Project Coordinator
employer: 
location: London
region: London
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 608fca150219f9b0a9181de2f87f8f1bd75d294e59a49d2c933fd8e72dbba6e6
---

---
action:
POSS | JobG8 | London | London | £95 - £130 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225744702
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £95 - £130 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: b5b3b1d5655ecd6118430980893e7345fc3a9a7377712f4025affa82c8ceb1c7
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
POSS | JobG8 | London | London | £120 - £130 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225896244
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £120 - £130 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 26eea91f21342599dcb3523f2e80ad35e559732e19025b75370a500595bd40a9
---

---
action:
POSS | JobG8 | London | London | £100 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225925834
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £100 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: e5e517627a5335e1cace1d054c2d2bad97d4585da69403daef7fbb7617663674
---

---
action:
POSS | JobG8 | London | London | £90 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225933348
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £90 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: dbc342c71039a144c15ff3ccaabbf34c4af8d536d60021a4afc871719a276a75
---

---
action:
POSS | JobG8 | London | London | £114 - £129 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225934634
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £114 - £129 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: d57e34b2af8d8cc41b47ee65587da62e6b066dc1450d6599e8a3c2983d9b2155
---

---
action:
POSS | JobG8 | London | London | £100 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225939080
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £100 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: cfb05199ed3daf360d0019a5f41f3ea2b1c14552285de3e95908d93027cf9476
---

---
action:
POSS | JobG8 | London | London | £450 - £525 per weekly | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225939744
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £450 - £525 per weekly
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 0e7fef52bd7c915b82f9e70c1d0281614ea9b1b20dd0c6facab415707f773f44
---

---
action:
POSS | JobG8 | London | London | £100 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225943049
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £100 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: beefddbdda03bfa6f1917da4c353f0ccfe9b6926f31eb9a4ff84890db2e22120
---

---
action:
POSS | JobG8 | London | London | £100 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225948561
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £100 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 3a784d62ef110e9ce61d8d9269d59ffb18c09f9f802ce25e62db6978f86133fc
---

---
action:
POSS | JobG8 | London | London | £100 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225950714
title: Learning Support Assistant
employer: 
location: London
region: London
salary: £100 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: f23cc6dc6291bbc84c93a6e9d2dfaf3dcbbe24abec33a2c00201f8b1e89245d5
---

---
action:
POSS | JobG8 | London | London | £28000 - £30000 per year | Logistics Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225916962
title: Logistics Administrator
employer: 
location: London
region: London
salary: £28000 - £30000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Logistics administration is eligible unless specialist logistics expertise is mandatory; manual review required: description appears to make specialist qualifications or substantial prior experience mandatory
source_url: 
hub_fingerprint: 0030f77508d4a15493e77d0a6447d5221919ac8946b5ef269f9c3d26fe407f3d
---

---
action:
POSS | JobG8 | London | London | £50000 per year (Salary) | Payroll Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225937421
title: Payroll Coordinator
employer: 
location: London
region: London
salary: £50000 per year (Salary)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: payroll coordinator; manual review required: annualised upper salary £50,000 exceeds regional review point £42,000
source_url: 
hub_fingerprint: e072f339ad04f44d0829ca760313b13eb6fe10e1fda48448aeffb1a76f70438c
---

---
action:
POSS | JobG8 | London | London | £38000 - £43000 per year | Personal Assistant to the Executive Team
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225937673
title: Personal Assistant to the Executive Team
employer: 
location: London
region: London
salary: £38000 - £43000 per year
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: b080dece0c9130300c4e25b56fca8ff71846904a8f422a5981aee54f089921a9
---

---
action:
POSS | JobG8 | London | London | £24 per hour | Repairs Planner
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225856114
title: Repairs Planner
employer: 
location: London
region: London
salary: £24 per hour
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: planner; manual review required: annualised upper salary £46,800 exceeds regional review point £42,000
source_url: 
hub_fingerprint: e3efa039de734fe5a82ba1f3a29b1a6c7f6764e65407ba3476caf82dfbd4d205
---

---
action:
POSS | JobG8 | London | London | £50000 per year | Service Advisor Supervisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2683700
title: Service Advisor Supervisor
employer: 
location: London
region: London
salary: £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: service advisor; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 881997b24329cfc6a0bde821d179eb9a06f240f13893a632224348030881e98d
---

---
action:
POSS | JobG8 | London | London | £18834 per year (Leave, benefits, discount) | Service Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225916683
title: Service Manager
employer: 
location: London
region: London
salary: £18834 per year (Leave, benefits, discount)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: c80eb86b0758428489892a00efb4059ab0040b6205a5dca47c5b094c06c7b38e
---

---
action:
POSS | JobG8 | London | London | £19 per hour | Social Care Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225404276
title: Social Care Worker
employer: 
location: London
region: London
salary: £19 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 8ed1575ee0c38885ebfad95c6f5228cbe5267c8510ffc384bf5bae2627e7385b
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
POSS | JobG8 | London | London | £23.26 per hour | Travel & Logistics Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225946549
title: Travel & Logistics Coordinator
employer: 
location: London
region: London
salary: £23.26 per hour
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £45,357 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 8aec2e245051bff63d85c50bc65dc24c39dae51aa81d8820efbabad146c16ca2
---

---
action:
POSS | JobG8 | London | Morden | £21.65 per hour | Early Help Support Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225921523
title: Early Help Support Coordinator
employer: 
location: Morden
region: London
salary: £21.65 per hour
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £42,218 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 1d02d7070955fc6713ca9fa84a526a6a8c813a05ac87c42cfd4dc633a2a629f1
---

---
action:
POSS | JobG8 | London | Newham | £95 - £115 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225951283
title: Learning Support Assistant
employer: 
location: Newham
region: London
salary: £95 - £115 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: a48ca0a6330a6de7df4d7ebe8372afa2d1a1344f4d74c2002c3743b7f72183f4
---

---
action:
POSS | JobG8 | London | Romford | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566086
title: Junior Project Coordinator
employer: 
location: Romford
region: London
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 91d93df8e68200579028824c0697e28bb45aea2ed1f2c29cbd4b5e285b785b2a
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
POSS | JobG8 | London | Southwark | £100 - £110 per daily | Behaviour Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225915202
title: Behaviour Support Worker
employer: 
location: Southwark
region: London
salary: £100 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 0ddc817112ac65bdb5b108d8f9b09077ec1c20f86db5329941294600453fc623
---

---
action:
POSS | JobG8 | London | Uxbridge | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566087
title: Junior Project Coordinator
employer: 
location: Uxbridge
region: London
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 6062d8cbe7dd4dc957be8d43c7be5ee922f35798b8922c7cda57450d9fe770e7
---

---
action:
POSS | JobG8 | London | Uxbridge | £90 - £95 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225949875
title: Learning Support Assistant
employer: 
location: Uxbridge
region: London
salary: £90 - £95 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 65252a43b9b4aef1e460c9eee3ec75a5b8c954c0ad9cf651b4192fd822bbfcaf
---

---
action:
POSS | JobG8 | London | Wembley | £18 - £20 per hour | Specialist Support Workers
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225882265
title: Specialist Support Workers
employer: 
location: Wembley
region: London
salary: £18 - £20 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: b0295f39e9a06ba07e60c7894a597beada8462fede90be95f18555f56fc7e458
---

---
action:
POSS | JobG8 | Merseyside - Liverpool | Liverpool | £38000 per year | Financial Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225908630
title: Financial Coordinator
employer: 
location: Liverpool
region: Merseyside - Liverpool
salary: £38000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £38,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 5506c1c161970c690f37af55578ba8c1e0948c83d915c3645b0d13cf7f1e4505
---

---
action:
POSS | JobG8 | Merseyside - Liverpool | Liverpool | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569250
title: Junior Project Coordinator
employer: 
location: Liverpool
region: Merseyside - Liverpool
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: ccec4ced80facbf27ec62f0f5d0b6d64b7a35b2a8e7cc2e77f005b06801fcba8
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
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | Darlington | £15.58 per hour | Care Assistant - Bank - Care Home
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225912672
title: Care Assistant - Bank - Care Home
employer: 
location: Darlington
region: North East - County Durham & Darlington/Hartlepool
salary: £15.58 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: c3bb3a0a24edeaeea24926c6ceab46fa9c99e52fb833acf2bcbbe94cfaadf520
---

---
action:
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | Darlington | £12.85 per hour | Female Support Worker (Driver)
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 108450439
title: Female Support Worker (Driver)
employer: 
location: Darlington
region: North East - County Durham & Darlington/Hartlepool
salary: £12.85 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 0a7b785ee875523fef7ce58f7dc7b2a405f55479ce15a87fe7bf6d6e07cd013f
---

---
action:
POSS | JobG8 | North East - County Durham & Darlington/Hartlepool | Durham | £82.62 - £120 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225919064
title: Learning Support Assistant
employer: 
location: Durham
region: North East - County Durham & Darlington/Hartlepool
salary: £82.62 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: e3e393ef45c84dfb3b3483c70027727b0bfe3231938896980ddff17df3a72e61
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
POSS | JobG8 | North East - Tyneside, Wearside & Northumberland | South Shields | £92.5 - £120 per hour | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225944355
title: Learning Support Assistant
employer: 
location: South Shields
region: North East - Tyneside, Wearside & Northumberland
salary: £92.5 - £120 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 153140a88a18a39c9b5e7b9d2f97921639b57e1663344f7d06a40930f4aa8042
---

---
action:
POSS | JobG8 | North East - Tyneside, Wearside & Northumberland | Tyne And Wear | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569283
title: Junior Project Coordinator
employer: 
location: Tyne And Wear
region: North East - Tyneside, Wearside & Northumberland
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 4ccab877734b68aecb8122a3cb017e5af3ac863e26890cb7b304b147a37b1874
---

---
action:
POSS | JobG8 | North Scotland | Aberdeen | £38999 - £39000 per year | Supply Chain Data & Migration Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225921576
title: Supply Chain Data & Migration Coordinator
employer: 
location: Aberdeen
region: North Scotland
salary: £38999 - £39000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £39,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: f41fb9c00aa1cb053751bff42d8f6c1afe1dcc822016dcd72831b57b7da76d91
---

---
action:
POSS | JobG8 | North Scotland | Inverness | £23 per hour (Umbrella - DOE) | Site Administrator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225940859
title: Site Administrator
employer: 
location: Inverness
region: North Scotland
salary: £23 per hour (Umbrella - DOE)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - title register: high-confidence title pattern: administrator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 8810a75bf7f6f8a861acea9e6c2e5d180c008bf369c457e5a5c839faf1238419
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
POSS | JobG8 | Northern Ireland - East | Belfast | £21.34 per hour | Business Support Officer (HR and Administration)
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225897299
title: Business Support Officer (HR and Administration)
employer: 
location: Belfast
region: Northern Ireland - East
salary: £21.34 per hour
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: business support officer; manual review required: annualised upper salary £41,613 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 7a15608c5d0b0044bc4962e77affba3129a796aef160eae3e5c5b91048e9f29b
---

---
action:
POSS | JobG8 | Northern Ireland - East | Belfast | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569371
title: Junior Project Coordinator
employer: 
location: Belfast
region: Northern Ireland - East
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 3534f227a0af6b8bfe98a4b207633b40f98594457746406ea22b8a3231d6c891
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
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569239
title: Junior Project Coordinator
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 57604f110c96966b46f8c6dcb5b5c8e2decbed592b5f60f401cb99bb469c0392
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £10000 per year (/month) | Part Time HR Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225934967
title: Part Time HR Manager
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £10000 per year (/month)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: c14b82cc565f92c0e3a6f04e8f0ec3b749b77feb491ea8956df3af7a7b3a1118
---

---
action:
POSS | JobG8 | Nottinghamshire | Nottinghamshire | £40000 - £45000 per year (negotiable) | Sales Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225940965
title: Sales Coordinator
employer: 
location: Nottinghamshire
region: Nottinghamshire
salary: £40000 - £45000 per year (negotiable)
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £45,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 7212ca7e12434751df88d61525afcdd95808d14709ba33dfcd46271c1a983a39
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
POSS | JobG8 | Nottinghamshire | Sutton-in-ashfield | £95 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225931878
title: Learning Support Assistant
employer: 
location: Sutton-in-ashfield
region: Nottinghamshire
salary: £95 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: ea26d64a898baf9a47fa0ebae0e33c457011810d036a0636f5f001fd89d124c1
---

---
action:
POSS | JobG8 | Oxfordshire | Kidlington | £90 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225907898
title: Learning Support Assistant
employer: 
location: Kidlington
region: Oxfordshire
salary: £90 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 1d57c1966609e8bb4aa96ce2a64477ffe37706b99d1556c3faebf3df4060b259
---

---
action:
POSS | JobG8 | Oxfordshire | Oxford | £16.25 per hour | Hourly Care Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225890891
title: Hourly Care Assistant
employer: 
location: Oxford
region: Oxfordshire
salary: £16.25 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 5ef609f8728e6ed152ff2012d3d065b31acb7ac32f48bdd83a2dc2518a2c8e64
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
POSS | JobG8 | Oxfordshire | Oxfordshire | £45000 - £50000 per year (Benefits) | Bookkeeper
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225891123
title: Bookkeeper
employer: 
location: Oxfordshire
region: Oxfordshire
salary: £45000 - £50000 per year (Benefits)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: bookkeeper; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 53525b2602785210d8e8a6bf55eeda2db24fdf7bf4c9b84021826fc5f2063fb8
---

---
action:
POSS | JobG8 | Oxfordshire | Oxfordshire | £40000 - £45000 per year (Access to excellent benefits package) | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225897529
title: Executive Assistant
employer: 
location: Oxfordshire
region: Oxfordshire
salary: £40000 - £45000 per year (Access to excellent benefits package)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: annualised upper salary £45,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 5a36a91362673e69f36d6ad7c94b838982a525959aaed291477bf2c4fa9ee894
---

---
action:
POSS | JobG8 | Scotland Central - Edinburgh & Lothians | Edinburgh | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569350
title: Junior Project Coordinator
employer: 
location: Edinburgh
region: Scotland Central - Edinburgh & Lothians
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 97595894f254156363226a22a0e5d86683ad6306359043db6ced5ab7e2d97d5c
---

---
action:
POSS | JobG8 | Scotland West - Glasgow | Glasgow | £44069 - £49350 per year | Administrative and Finance Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225925693
title: Administrative and Finance Manager
employer: 
location: Glasgow
region: Scotland West - Glasgow
salary: £44069 - £49350 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: actual part-time annual earnings over £40k
source_url: 
hub_fingerprint: 5ad04b142476bdd88271556630c7939b093b476b376ac76042fecc593b6af5cf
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
POSS | JobG8 | Scotland West - Glasgow | Glasgow | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569349
title: Junior Project Coordinator
employer: 
location: Glasgow
region: Scotland West - Glasgow
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 09b3aa5cebe991df594220808fbc6ca840f1e1895613f7d107753b1bc95b2540
---

---
action:
POSS | JobG8 | Shropshire | Wellington | £35000 per year | Office Manager (Part Time)
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225898817
title: Office Manager (Part Time)
employer: 
location: Wellington
region: Shropshire
salary: £35000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 70436a6adf9239a67710f3cf8218f3377615823d6d249ffac4e38a8a0d8e404c
---

---
action:
POSS | JobG8 | Shropshire | Wellington | £35000 per year | Part Time Finance & Office Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225945986
title: Part Time Finance & Office Manager
employer: 
location: Wellington
region: Shropshire
salary: £35000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 22dd946007c39463b982fb3f54c59774cd5e63fb0e36e0724380103fb5020668
---

---
action:
POSS | JobG8 | Shropshire | Wellington | £35000 per year | Part Time Finance Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225930183
title: Part Time Finance Manager
employer: 
location: Wellington
region: Shropshire
salary: £35000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 6c4e663b8d3cf9baead300dd4f551f0b6300b9ca798c2c2540e07bdaee01edfc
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
POSS | JobG8 | Somerset | Somerset | £40000 - £45000 per year | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225901207
title: Executive Assistant
employer: 
location: Somerset
region: Somerset
salary: £40000 - £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: annualised upper salary £45,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 0be874fe09e180fa017250a4153e6a323122c81056557cc933331dc48321a05c
---

---
action:
POSS | JobG8 | Staffordshire | Staffordshire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569237
title: Junior Project Coordinator
employer: 
location: Staffordshire
region: Staffordshire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: b61d49fc1d442ed82c4602b975a7ddfa3a2bbed73cb93074fa89be2cc81b7c3e
---

---
action:
POSS | JobG8 | Suffolk | Suffolk | £35000 - £45000 per year | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225910451
title: Executive Assistant
employer: 
location: Suffolk
region: Suffolk
salary: £35000 - £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: description appears to make specialist qualifications or substantial prior experience mandatory
source_url: 
hub_fingerprint: 70649bc915c6dac0612416902066bc292d93b9f079a5ecd5a7588cb74a16c74a
---

---
action:
POSS | JobG8 | Suffolk | Suffolk | £41000 per year (Many company perks) | Learning and Development Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225947542
title: Learning and Development Coordinator
employer: 
location: Suffolk
region: Suffolk
salary: £41000 per year (Many company perks)
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £41,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 7a8a9a78e487760bd40d31bc7f0a8611047626bc9368086ea6fd67a959a75622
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
POSS | JobG8 | Surrey | Camberley | £90 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225903735
title: Learning Support Assistant
employer: 
location: Camberley
region: Surrey
salary: £90 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: e6734cad9ef16a6186e3bb7bbd38ffb2b394ddd4eea9b9f2cbd97839ef93c7d9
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
POSS | JobG8 | Surrey | Guildford | £12.85 - £18.4 per hour (weekly pay* Higher rate for Bank Holi) | Housing Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225938462
title: Housing Support Worker
employer: 
location: Guildford
region: Surrey
salary: £12.85 - £18.4 per hour (weekly pay* Higher rate for Bank Holi)
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: a86bf17d1bb5c5784d3e8e11dc74f669c832f6062727899ce37cbe87b65e6555
---

---
action:
POSS | JobG8 | Surrey | Haslemere | £95 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225915425
title: Learning Support Assistant
employer: 
location: Haslemere
region: Surrey
salary: £95 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 018f3589b5b0fe309fdc23ceb0d76003e5c783f7282728d17152ecca21a07b94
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
POSS | JobG8 | Surrey | Oxted | £95 - £100 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225928549
title: Learning Support Assistant
employer: 
location: Oxted
region: Surrey
salary: £95 - £100 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 5ab893f60ffd1e0bd48df2757cf42c2a2d41a234f6a479fe8db29ced1c6abd2e
---

---
action:
POSS | JobG8 | Surrey | Surrey | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2566091
title: Junior Project Coordinator
employer: 
location: Surrey
region: Surrey
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: c33cf452240d9750f8f9398cc780b822c4014b34af0a0a6a6380a1c91eb9b265
---

---
action:
POSS | JobG8 | Surrey | Surrey | £45000 - £50000 per year | Personal Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225942046
title: Personal Assistant
employer: 
location: Surrey
region: Surrey
salary: £45000 - £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-approved only for explicit executive or office PA descriptions; direct-care and legal PA work stays excluded; agreed context rule satisfied; manual review required: annualised upper salary £50,000 exceeds regional review point £42,000
source_url: 
hub_fingerprint: 5108b6fe3a36e93bc3c12a444d431b5abd5870ea8d003da46185fb35bf053e2c
---

---
action:
POSS | JobG8 | Surrey | Surrey | £43000 - £48000 per year (£36000 basic, £48800 OTE) | Service Advisor
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225905229
title: Service Advisor
employer: 
location: Surrey
region: Surrey
salary: £43000 - £48000 per year (£36000 basic, £48800 OTE)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - owner-approved ordinary office role; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 2cd4777bd92477ec3226188b6735f6dbce8ca99bfd33f64d6491a2e127c935ae
---

---
action:
POSS | JobG8 | Sussex | Sussex | £20 - £23 per hour | Recovery Coordinator Brighton
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225907202
title: Recovery Coordinator Brighton
employer: 
location: Sussex
region: Sussex
salary: £20 - £23 per hour
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £44,850 exceeds regional review point £37,000
source_url: 
hub_fingerprint: 2b1a9745e71712ea76f4be20ecf47ab4c62ae130ac490d24423cb374ba34eeaa
---

---
action:
POSS | JobG8 | Sussex | Sussex | £21 - £23 per hour | Substance Misuse Recovery Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225208527
title: Substance Misuse Recovery Coordinator
employer: 
location: Sussex
region: Sussex
salary: £21 - £23 per hour
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: annualised upper salary £44,850 exceeds regional review point £37,000
source_url: 
hub_fingerprint: f32c61ebdbab26e0d427383b911611ea5af0c404fde585b08456c4c80e8b159c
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
POSS | JobG8 | Wales South - Cardiff & Vale | Cardiff | £28000 - £30527 per year | IDSVA Service Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225948077
title: IDSVA Service Manager
employer: 
location: Cardiff
region: Wales South - Cardiff & Vale
salary: £28000 - £30527 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: bd4b6bcb02259cdef19af5edcd279c9a0aec3f07d5927fe28d88e53edb697174
---

---
action:
POSS | JobG8 | Wales South - Swansea Bay | Port Talbot | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569234
title: Junior Project Coordinator
employer: 
location: Port Talbot
region: Wales South - Swansea Bay
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 9dbcdbfb3fabc567b2f1e43267247a58892dc92488877af7caad12669b0017ad
---

---
action:
POSS | JobG8 | Wales South - Valleys | Caerphilly | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569230
title: Junior Project Coordinator
employer: 
location: Caerphilly
region: Wales South - Valleys
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 61498fd4758a76d741d873b503746292f41d29c66ebdfdb0c327d375d52895d0
---

---
action:
POSS | JobG8 | West Midlands - Birmingham & Solihull | Birmingham | £46000 - £47000 per year | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225943434
title: Executive Assistant
employer: 
location: Birmingham
region: West Midlands - Birmingham & Solihull
salary: £46000 - £47000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: annualised upper salary £47,000 exceeds regional review point £42,000
source_url: 
hub_fingerprint: ac24811cae4b1a4945e78ac2b34ae28dd2565091b33a7e65e94bcfeae47c295a
---

---
action:
POSS | JobG8 | West Midlands - Birmingham & Solihull | Birmingham | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569235
title: Junior Project Coordinator
employer: 
location: Birmingham
region: West Midlands - Birmingham & Solihull
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 9d1f9dcac676758addbd8798818ad6efbdc93b339f8d53859e4001074845423e
---

---
action:
POSS | JobG8 | West Midlands - Birmingham & Solihull | Shirley | Dependent on experience | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225917167
title: Executive Assistant
employer: 
location: Shirley
region: West Midlands - Birmingham & Solihull
salary: Dependent on experience
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: description appears to make specialist qualifications or substantial prior experience mandatory
source_url: 
hub_fingerprint: 54c1010cd92494833b8e11465d680a0e776a27f5aa33c174a922d83863f9f756
---

---
action:
POSS | JobG8 | West Midlands - Coventry & Warwickshire | Warwickshire | £42000 per year | Job description Service Advisor - Mercedes-Benz Stratford Upon Avon
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2670819
title: Job description Service Advisor - Mercedes-Benz Stratford Upon Avon
employer: 
location: Warwickshire
region: West Midlands - Coventry & Warwickshire
salary: £42000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: service advisor; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: af68286ae34a2cc95e3dea521e05f46a9e20e1639eefe576080f70a4bcb8e083
---

---
action:
POSS | JobG8 | West Midlands - Coventry & Warwickshire | Warwickshire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569236
title: Junior Project Coordinator
employer: 
location: Warwickshire
region: West Midlands - Coventry & Warwickshire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 0cccae65faa5bf7606e146fe1e1ef82c639baee4a3bad03ccaa7d4fbd48936f9
---

---
action:
POSS | JobG8 | Wiltshire | Salisbury | £92.63 - £110 per daily | Learning Support Assistant
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225938422
title: Learning Support Assistant
employer: 
location: Salisbury
region: Wiltshire
salary: £92.63 - £110 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 511f8f5f306a4beb475819e0e6f308e67505f982cec5e4f25facb040286298d5
---

---
action:
POSS | JobG8 | Wiltshire | Trowbridge | £16.2 per hour | Care Assistant - Bank - Care Home
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225895021
title: Care Assistant - Bank - Care Home
employer: 
location: Trowbridge
region: Wiltshire
salary: £16.2 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 10ed53266bb99f35d3d4f49b13e3acd63bc3776af524381ceae658430e612074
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
POSS | JobG8 | Worcestershire | Worcestershire | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569238
title: Junior Project Coordinator
employer: 
location: Worcestershire
region: Worcestershire
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 35e5094041d88824b1c0024cdd2eadbacd8bfea5b658c7605cbcf34af0926d24
---

---
action:
POSS | JobG8 | Yorkshire - East | Hull | £45000 - £48000 per year (Pro Rata) | Payroll Operations Lead
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225897682
title: Payroll Operations Lead
employer: 
location: Hull
region: Yorkshire - East
salary: £45000 - £48000 per year (Pro Rata)
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: salary over £40k under normal selection rules
source_url: 
hub_fingerprint: 0526dc446cb47f6b0f1b22c669976e6b1644468be091e751fb56dbb382fbb474
---

---
action:
POSS | JobG8 | Yorkshire - South | Doncaster | £13.6 - £17.55 per hour | Housing Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225946628
title: Housing Support Worker
employer: 
location: Doncaster
region: Yorkshire - South
salary: £13.6 - £17.55 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 45cf388e540149a3a9d69678b5132b56bc97f512bce9d7bc642884de89865975
---

---
action:
POSS | JobG8 | Yorkshire - South | Doncaster | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569282
title: Junior Project Coordinator
employer: 
location: Doncaster
region: Yorkshire - South
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: f3e9344fd54b3b76aa01294239796117b9f10aa1bacbe24585f6c8e0a35a4dd5
---

---
action:
POSS | JobG8 | Yorkshire - South | Sheffield | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569253
title: Junior Project Coordinator
employer: 
location: Sheffield
region: Yorkshire - South
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: 0070179a76fa221960160682da48fb9c228a2e27d6e50d0138a0e65a2d16746c
---

---
action:
POSS | JobG8 | Yorkshire - South | Sheffield | £45000 per year | Service Controller
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 108376413
title: Service Controller
employer: 
location: Sheffield
region: Yorkshire - South
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Engineer scheduling, customer service and maintenance coordination are administrative.; manual review required: annualised upper salary £45,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: eaaec064395fdf0e4136feee59b7ad13470a661d7146fb44b1ee6b6eee2c64ca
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
POSS | JobG8 | Yorkshire - West | Bradford | £45000 - £50000 per year | Executive Assistant
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225924678
title: Executive Assistant
employer: 
location: Bradford
region: Yorkshire - West
salary: £45000 - £50000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - Owner-reviewed adverts confirm corporate executive office support; manual review required: annualised upper salary £50,000 exceeds regional review point £37,000
source_url: 
hub_fingerprint: b88523fe5bf48534bf5ff35ab98a03d79ee50e943064f4a8b0dc7d6d6bc8c6f6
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
POSS | JobG8 | Yorkshire - West | Huddersfield | £30 per hour | Communication Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225898282
title: Communication Support Worker
employer: 
location: Huddersfield
region: Yorkshire - West
salary: £30 per hour
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: c788c19a9ef7cc2016201ff1853a61b5f6e6d4498c45dfc95dce95b9ce1c71aa
---

---
action:
POSS | JobG8 | Yorkshire - West | Leeds | £45000 per year | Junior Project Coordinator
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 2569252
title: Junior Project Coordinator
employer: 
location: Leeds
region: Yorkshire - West
salary: £45000 per year
closing_date: 
reason: manual review required: title classification: ELASTIC_FIT - elastic-fit title pattern: coordinator; manual review required: Office/finance role salary over £40k
source_url: 
hub_fingerprint: cde2c295a01ead544b17cd17fb954d0296ee2a2fe3d22ae03d7c4c3f8570dac7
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
POSS | JobG8 | Yorkshire - West | Wakefield | £95 - £120 per daily | Behaviour Support Worker
source_key: jobg8
source: JobG8
category: support_worker
source_job_id: 23643_225897656
title: Behaviour Support Worker
employer: 
location: Wakefield
region: Yorkshire - West
salary: £95 - £120 per daily
closing_date: 
reason: JobG8 selector marked this vacancy POSS
source_url: 
hub_fingerprint: 906c4274710a6c0ba6b31676bab29166d9857f97273699b675a178fe4d0dc303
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

---
action:
POSS | JobG8 | Yorkshire - West | Wakefield | £44500 per year | Offender Service Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 23643_225923607
title: Offender Service Manager
employer: 
location: Wakefield
region: Yorkshire - West
salary: £44500 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: ea07aa62a822e1c4b237d8744bb9907f9e285ff38ddfb346bc5b9be30c430c0a
---

## NHS Jobs — 0 to review

_No new or changed human decisions required._
