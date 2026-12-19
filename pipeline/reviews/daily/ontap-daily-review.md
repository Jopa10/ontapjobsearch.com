# Ontap daily job review

> **NOT READY TO REVIEW — waiting for: NEJobs**
> Do not start reviewing yet. Rebuild this review after those source refreshes complete.

review_date: 2026-12-19
generated_at: 2026-12-19T15:29:38+00:00

**320 job(s) await a human decision; 0 already answered (320 review rows).**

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
| JobG8 | OK | 2026-12-19 | 212 | — |
| NEJobs | STALE | 2026-09-18 | 0 | — |
| VONNE | OK | 2026-12-19 | 5 | — |
| Teaching Vacancies | OK | 2026-12-19 | 103 | — |
| NHS Jobs | OK | 2026-12-19 | 0 | automatic Tier A/B publish; NHS POSS stays in the NHS-specific review and is optional |

> **Attention:** one or more active source reviews are stale or missing. Those sources contribute no jobs to this file and must not be treated as zero inventory.

## JobG8 — 212 to review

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
reason: manual review required: title classification: HIGH_CONFIDENCE - salary-backed office management function; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 3c51d3f5a4fb744d3c62c1ce6a4686cf1053b0190e2bbec51245ae34399d5414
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
reason: manual review required: title classification: HIGH_CONFIDENCE - salary-backed office management function; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: d59175bae2ebc65aa7cd0fe382fcd6fcbb6f4a18f1cfffed0f030f4d40bf03d4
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
reason: manual review required: title classification: HIGH_CONFIDENCE - salary-backed office management function; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 84a59ece9296a227fcf9ce7d2465f4899ba326a9e18d808d16b6bd2ba6326d1b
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
POSS | JobG8 | London | London | £18835 per year | Service Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 108442219
title: Service Manager
employer: 
location: London
region: London
salary: £18835 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 2e61aa232153e92c5b32411702e24b95eecc0dd929541f281ee9bb8dd261f768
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
reason: manual review required: title classification: HIGH_CONFIDENCE - high-confidence title pattern: administrator, payroll administrator; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 5691a19e72607267d6c30299cb7f23b3a9e2f2d03381a826ed9369b30e12f025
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
reason: manual review required: title classification: HIGH_CONFIDENCE - salary-backed office management function; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: 02de82e017e60d6d16243bc83f6fcb7077cd1a4eeef930b5d495796071bc0aa9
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
reason: manual review required: title classification: HIGH_CONFIDENCE - salary-backed office management function; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: a8d7d94385dea3d2aaea64b319fa6f528d2bf89554565b8eedbc108e57421bd6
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
POSS | JobG8 | Wales South - Valleys | Caerphilly | £30000 per year | Payroll Manager
source_key: jobg8
source: JobG8
category: admin_service
source_job_id: 108479371
title: Payroll Manager
employer: 
location: Caerphilly
region: Wales South - Valleys
salary: £30000 per year
closing_date: 
reason: manual review required: title classification: HIGH_CONFIDENCE - explicit part-time finance role rule; manual review required: part-time manager role requires owner review
source_url: 
hub_fingerprint: edfd0515153cf875c5143cc95bfd49f8cb1617e01adbf2d51d1e632fad533132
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

## VONNE — 5 to review

---
action:
POSS | VONNE | North East - County Durham & Darlington/Hartlepool | Flexible | £ Per Annum | Macmillan Welfare Benefits Adviser
source_key: vonne
source: VONNE
category: admin_service
source_job_id: 173857
title: Macmillan Welfare Benefits Adviser
employer: Citizens Advice Darlington Re…
location: Flexible
region: North East - County Durham & Darlington/Hartlepool
salary: £ Per Annum
closing_date: 15 January 2027
reason: North East geography is generic or derived and requires review
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173857
hub_fingerprint: ccfdd707ac24324d97f0447089c54f233052e4d47f4f889a503e497335a62c6e
---

---
action:
POSS | VONNE | North East - Tyneside, Wearside & Northumberland | Hybrid | £34,434 Pro Rata | ISVA (Independent Sexual Violence Advisor)
source_key: vonne
source: VONNE
category: admin_service
source_job_id: 173870
title: ISVA (Independent Sexual Violence Advisor)
employer: Rape Crisis Tyneside and Nort…
location: Hybrid
region: North East - Tyneside, Wearside & Northumberland
salary: £34,434 Pro Rata
closing_date: 22 January 2027
reason: North East geography is generic or derived and requires review
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173870
hub_fingerprint: 7922a10c47286ebc7ab8643717231821dcc5dc2955136771eb076c7c4d5bcd74
---

---
action:
POSS | VONNE | North East - Tyneside, Wearside & Northumberland | Northumberland | £30,000 to 32,000 Per Annum | Youth Programme Coordinator
source_key: vonne
source: VONNE
category: admin_service
source_job_id: 173853
title: Youth Programme Coordinator
employer: YMCA Northumberland
location: Northumberland
region: North East - Tyneside, Wearside & Northumberland
salary: £30,000 to 32,000 Per Annum
closing_date: Friday, January 22, 2027 - 17:00
reason: annualised upper salary £32,000 exceeds North East review point £30,000
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173853
hub_fingerprint: 61616a11c833ff3738edde4fa76aedccd66e6b6e3faca448b8389edf2648cfd5
---

---
action:
POSS | VONNE | North East - Tyneside, Wearside & Northumberland | Tyne and Wear | £29,199 Per Annum | Project Coordinator
source_key: vonne
source: VONNE
category: admin_service
source_job_id: 173841
title: Project Coordinator
employer: Citizens Advice Gateshead
location: Tyne and Wear
region: North East - Tyneside, Wearside & Northumberland
salary: £29,199 Per Annum
closing_date: Monday, January 11, 2027 - 09:00
reason: provisional transferable-office review
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173841
hub_fingerprint: 2d2d0cd438ef499437cb7a516d2492484814bad9f3c6d643ab8159192f336a21
---

---
action:
POSS | VONNE | North East - Tyneside, Wearside & Northumberland | Tyne and Wear | £27,000 to 28,000 Per Annum | SEN & Disability Coordinator
source_key: vonne
source: VONNE
category: admin_service
source_job_id: 173846
title: SEN & Disability Coordinator
employer: Foundation of Light
location: Tyne and Wear
region: North East - Tyneside, Wearside & Northumberland
salary: £27,000 to 28,000 Per Annum
closing_date: Monday, January 4, 2027 - 00:00
reason: provisional transferable-office review
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173846
hub_fingerprint: 06126d0d8349ccd1ec2b541576822781bdf0cc410ede4eccdcb0024ecb2a0f32
---

## Teaching Vacancies — 103 to review

---
action:
POSS | Teaching Vacancies | Bedfordshire | Bedford, East of England, MK42 6BH | £31,015.00 - £33,672.00 Annually (Actual) | School Operations Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: school-operations-officer-lakeview-school
title: School Operations Officer
employer: Lakeview School
location: Bedford, East of England, MK42 6BH
region: Bedfordshire
salary: £31,015.00 - £33,672.00 Annually (Actual)
closing_date: 2026-12-30T09:00:00+00:00
reason: Borderline school administration title: operations officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/school-operations-officer-lakeview-school
hub_fingerprint: dee991c8fd38e07112aa7eef5d460f765dff38db97674dfd922350ea0c8d9ef2
---

---
action:
POSS | Teaching Vacancies | Bristol & Bath | Bristol, South West, BS37 6EW | £12,482.00 - £12,681.00 Annually (Actual) NJC SCP 6 to SCP 7 | SEND Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: send-administrator-250c2370-257c-44e4-a46b-416a6da254a6
title: SEND Administrator
employer: Chipping Sodbury School
location: Bristol, South West, BS37 6EW
region: Bristol & Bath
salary: £12,482.00 - £12,681.00 Annually (Actual) NJC SCP 6 to SCP 7
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/send-administrator-250c2370-257c-44e4-a46b-416a6da254a6
hub_fingerprint: 9de6b0b66f2cc6d2a9c2ac60fecdf7a94d0022d33350ad40ecd588948ceb388b
---

---
action:
POSS | Teaching Vacancies | Bristol & Bath | Bristol, South West, BS5 0TJ | £26,847.00 Annually (FTE) | School Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: school-administrator-st-nicholas-of-tolentine-catholic-primary-school-bristol
title: School Administrator
employer: St Nicholas of Tolentine Catholic Primary School
location: Bristol, South West, BS5 0TJ
region: Bristol & Bath
salary: £26,847.00 Annually (FTE)
closing_date: 2027-01-04T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/school-administrator-st-nicholas-of-tolentine-catholic-primary-school-bristol
hub_fingerprint: 41e96987b379e4263526fd200e1b6b36d1cf0a7850475a05c456ee58f564d4a6
---

---
action:
POSS | Teaching Vacancies | Buckinghamshire | Aylesbury, HP21 8PE | £27,807.00 - £32,283.00 Annually (Actual) Bucks Pay Range 3/4 – actual salary £27,807 to £32,283 (equivalent to £29,114 to £33,735 for full time) | Human Resources Officer (Employee Relations)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: human-resources-officer-employee-relations-insignis-academy-trust
title: Human Resources Officer (Employee Relations)
employer: Insignis Academy Trust
location: Aylesbury, HP21 8PE
region: Buckinghamshire
salary: £27,807.00 - £32,283.00 Annually (Actual) Bucks Pay Range 3/4 – actual salary £27,807 to £32,283 (equivalent to £29,114 to £33,735 for full time)
closing_date: 2027-01-03T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/human-resources-officer-employee-relations-insignis-academy-trust
hub_fingerprint: 83a34263cf96c3b03ca289ed3a453b37591b6439073c5a234de61be9ba123602
---

---
action:
POSS | Teaching Vacancies | Buckinghamshire | High Wycombe, South East, HP15 7UB | £21,628.00 - £23,200.00 Annually (Actual) Salary – Bucks Pay Range 3 £21,628 - £23,200 (full time equivalent £29,114 - £31,230) | Office Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: office-administrator-019d0e2c-babe-4ef9-ae0c-8ce11a0932c9
title: Office Administrator
employer: Sir William Ramsay School
location: High Wycombe, South East, HP15 7UB
region: Buckinghamshire
salary: £21,628.00 - £23,200.00 Annually (Actual) Salary – Bucks Pay Range 3 £21,628 - £23,200 (full time equivalent £29,114 - £31,230)
closing_date: 2027-01-05T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/office-administrator-019d0e2c-babe-4ef9-ae0c-8ce11a0932c9
hub_fingerprint: 160c1c48387665a6036150af3fb29fdb1eaaf1d43aa7f60db2a52a91291ab8f8
---

---
action:
POSS | Teaching Vacancies | Buckinghamshire | Milton Keynes, South East, MK10 9JQ | £16,600.00 Annually (Actual) Term time only, Mandatory training days to be paid in addition | Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrator-oakgrove-school
title: Administrator
employer: Oakgrove School
location: Milton Keynes, South East, MK10 9JQ
region: Buckinghamshire
salary: £16,600.00 Annually (Actual) Term time only, Mandatory training days to be paid in addition
closing_date: 2027-01-11T08:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrator-oakgrove-school
hub_fingerprint: 59a0c5a9638b7508e85cb600671765b886ec8178fc14c941a43f5c2e0ebe1ec4
---

---
action:
POSS | Teaching Vacancies | Buckinghamshire | Newport Pagnell, South East, MK16 0BJ | £22,462.23 - £23,948.23 Annually (Actual) NJC 8-12 | Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrator-e-act-ousedale-school-newport-pagnell-buckinghamshire
title: Administrator
employer: E-Act Ousedale School
location: Newport Pagnell, South East, MK16 0BJ
region: Buckinghamshire
salary: £22,462.23 - £23,948.23 Annually (Actual) NJC 8-12
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrator-e-act-ousedale-school-newport-pagnell-buckinghamshire
hub_fingerprint: 024629c9bac71d533a7cfe9799d368ae29c75115c287bdfccf568f4b76956c58
---

---
action:
POSS | Teaching Vacancies | Cambridgeshire | Huntingdon, PE28 5TQ | £29,176.57 - £32,226.45 Annually (Actual) | Legal Support Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: legal-support-officer-meridian-trust
title: Legal Support Officer
employer: Meridian Trust
location: Huntingdon, PE28 5TQ
region: Cambridgeshire
salary: £29,176.57 - £32,226.45 Annually (Actual)
closing_date: 2027-01-06T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/legal-support-officer-meridian-trust
hub_fingerprint: 724ec0d426a7e3bf50781334caf469fe8efccfb6be36906104da7234f9824719
---

---
action:
POSS | Teaching Vacancies | Cambridgeshire | Peterborough, East of England, PE1 4DZ | £17,836.00 - £18,402.00 Annually (Actual) Grade 4 FTE £25,614-£26,427 | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-greater-peterborough-utc
title: Receptionist
employer: Greater Peterborough UTC
location: Peterborough, East of England, PE1 4DZ
region: Cambridgeshire
salary: £17,836.00 - £18,402.00 Annually (Actual) Grade 4 FTE £25,614-£26,427
closing_date: 2027-01-07T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-greater-peterborough-utc
hub_fingerprint: f2eea78be5fcf9e0cdf873457b318379ce633ecab0b372c40612ba775eab9a3d
---

---
action:
POSS | Teaching Vacancies | Cambridgeshire | Peterborough, East of England, PE7 8HR | £19,985.00 - £22,406.00 Annually (Actual) Grade 7 (£29,541 to £33,119 FTE) | SEN Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: sen-administration-assistant-hampton-gardens-secondary-school-peterborough-cambridgeshire
title: SEN Administration Assistant
employer: Hampton Gardens Secondary School
location: Peterborough, East of England, PE7 8HR
region: Cambridgeshire
salary: £19,985.00 - £22,406.00 Annually (Actual) Grade 7 (£29,541 to £33,119 FTE)
closing_date: 2027-01-04T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/sen-administration-assistant-hampton-gardens-secondary-school-peterborough-cambridgeshire
hub_fingerprint: bdb554b5e8b1582946b7fef52985e87b473ef4846845cff67038def05b101aec
---

---
action:
POSS | Teaching Vacancies | Cheshire - Warrington & Halton | Warrington, North West, WA2 0LN | £18,435.00 - £18,728.00 Annually (Actual) | Administrative Support Officer (General Admin Role)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrative-support-officer-general-admin-role
title: Administrative Support Officer (General Admin Role)
employer: Padgate Academy
location: Warrington, North West, WA2 0LN
region: Cheshire - Warrington & Halton
salary: £18,435.00 - £18,728.00 Annually (Actual)
closing_date: 2027-01-07T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrative-support-officer-general-admin-role
hub_fingerprint: 2b178bbd9102e998a422c55b2d97b061decadfa54a9b9f7b6f482179596c8012
---

---
action:
POSS | Teaching Vacancies | Cheshire - Warrington & Halton | Warrington, North West, WA5 3AL | Grade 2-3, Point 4-6 - FTE £26,016 - £26,847 - Actual Salary - £21,803.48 - £22,499.93 | Administration & Reception Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administration-reception-assistant-chapelford-village-primary-school
title: Administration & Reception Assistant
employer: Chapelford Village Primary School
location: Warrington, North West, WA5 3AL
region: Cheshire - Warrington & Halton
salary: Grade 2-3, Point 4-6 - FTE £26,016 - £26,847 - Actual Salary - £21,803.48 - £22,499.93
closing_date: 2027-01-15T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/administration-reception-assistant-chapelford-village-primary-school
hub_fingerprint: 5fdba49f2efe5ee30fb502150be2bf49c1aefb53a73cf00f6c8990280afdc3bf
---

---
action:
POSS | Teaching Vacancies | Cornwall | Liskeard, PL14 3EA | £26,016.00 Annually (FTE) Actual salary approx. £9,400 pa | Assistant Governance Professional
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: assistant-governance-professional-south-east-cornwall-multi-academy-regional-trust
title: Assistant Governance Professional
employer: South East Cornwall Multi Academy Regional Trust
location: Liskeard, PL14 3EA
region: Cornwall
salary: £26,016.00 Annually (FTE) Actual salary approx. £9,400 pa
closing_date: 2027-01-05T23:59:00+00:00
reason: Borderline school administration title: governance professional
source_url: https://teaching-vacancies.service.gov.uk/jobs/assistant-governance-professional-south-east-cornwall-multi-academy-regional-trust
hub_fingerprint: 64994974d0078876b043bcd768db3c5925c6ef9cbc4454660eed0ea921997431
---

---
action:
POSS | Teaching Vacancies | Derbyshire | Bakewell, East Midlands, DE45 1JA | £26,016.00 - £26,427.00 Annually (FTE) Actual Salary £19,656 to £19,967 per annum | Inclusion Assistant (re-advertisement)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: inclusion-assistant-re-advertisement
title: Inclusion Assistant (re-advertisement)
employer: Lady Manners School
location: Bakewell, East Midlands, DE45 1JA
region: Derbyshire
salary: £26,016.00 - £26,427.00 Annually (FTE) Actual Salary £19,656 to £19,967 per annum
closing_date: 2027-01-10T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/inclusion-assistant-re-advertisement
hub_fingerprint: 0e363c35a2ca68a1ebed0fdb0d47bcae1ac82109c590dff381b75da84077b4cf
---

---
action:
POSS | Teaching Vacancies | Derbyshire | Derby, East Midlands, DE23 2FS | £23,121.00 - £24,234.00 Annually (Actual) NJC3 - NJC6 | Inclusion Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: inclusion-administration-assistant-derby-moor-spencer-academy
title: Inclusion Administration Assistant
employer: Derby Moor Spencer Academy
location: Derby, East Midlands, DE23 2FS
region: Derbyshire
salary: £23,121.00 - £24,234.00 Annually (Actual) NJC3 - NJC6
closing_date: 2027-01-04T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/inclusion-administration-assistant-derby-moor-spencer-academy
hub_fingerprint: 0f43050449fee5eae319357d6c8fb6bc72aa5a435fbc124b62d3d36a001fe3b9
---

---
action:
POSS | Teaching Vacancies | Dorset | Bournemouth, South West, BH11 9JJ | £14,896.00 Annually (Actual) | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-oak-academy
title: Receptionist
employer: Oak Academy
location: Bournemouth, South West, BH11 9JJ
region: Dorset
salary: £14,896.00 Annually (Actual)
closing_date: 2027-01-10T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-oak-academy
hub_fingerprint: e4c3a4e54f6911a6bff33ccab90d2a9a694c0fffd4e8c64d6bf2d8d58165e9ce
---

---
action:
POSS | Teaching Vacancies | Essex | Grays, East of England, RM16 2SS | £17,477.00 - £18,934.00 Annually (Actual) | Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administration-assistant-deneholm-primary-school
title: Administration Assistant
employer: Deneholm Primary School
location: Grays, East of England, RM16 2SS
region: Essex
salary: £17,477.00 - £18,934.00 Annually (Actual)
closing_date: 2027-01-04T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administration-assistant-deneholm-primary-school
hub_fingerprint: dff1e8cd902532c581b51a3285ffb41b811f74c297262f3963250ec39b3bdd18
---

---
action:
POSS | Teaching Vacancies | Gloucestershire | Lydney, GL15 5JH | £49,817 – £53,051 FTE, pro rata for part-time work | Finance and Payroll Manager
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-and-payroll-manager-severn-federation-academy-trust
title: Finance and Payroll Manager
employer: Severn Federation Academy Trust
location: Lydney, GL15 5JH
region: Gloucestershire
salary: £49,817 – £53,051 FTE, pro rata for part-time work
closing_date: 2027-01-11T09:00:59+00:00
reason: Part-time finance requires actual earnings/hours and qualification checks
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-and-payroll-manager-severn-federation-academy-trust
hub_fingerprint: e1b1de1e34129f19ad4dda767f28d0649fb30f087e4105c04f56703d50dff127
---

---
action:
POSS | Teaching Vacancies | Greater Manchester - Manchester & Salford | Manchester, North West, M43 7LJ | £22,806 - £23,920 (Actual salary) | Reception and Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: reception-and-administration-assistant-laurus-ryecroft-manchester
title: Reception and Administration Assistant
employer: Laurus Ryecroft
location: Manchester, North West, M43 7LJ
region: Greater Manchester - Manchester & Salford
salary: £22,806 - £23,920 (Actual salary)
closing_date: 2027-01-05T09:00:59+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/reception-and-administration-assistant-laurus-ryecroft-manchester
hub_fingerprint: 388b81c11f7e2744b917f7b35c4705620c0fab08139e3f55f0a9c98f4a42316e
---

---
action:
POSS | Teaching Vacancies | Greater Manchester - South | Cheadle, SK8 7JY | £27,275 - £28,608 (Actual salary) | HR Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: hr-administrator-the-laurus-trust-cheadle-not-recorded
title: HR Administrator
employer: The Laurus Trust
location: Cheadle, SK8 7JY
region: Greater Manchester - South
salary: £27,275 - £28,608 (Actual salary)
closing_date: 2027-01-07T09:00:59+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/hr-administrator-the-laurus-trust-cheadle-not-recorded
hub_fingerprint: 642f3675422a0960b3c173283d523261e53e6185df02c3f11d93f99109e931f5
---

---
action:
POSS | Teaching Vacancies | Hampshire | Alton, South East, GU34 2BZ | £26,018.00 - £27,111.00 Annually (FTE) | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-amery-hill-school
title: Finance Assistant
employer: Amery Hill School
location: Alton, South East, GU34 2BZ
region: Hampshire
salary: £26,018.00 - £27,111.00 Annually (FTE)
closing_date: 2027-01-11T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-amery-hill-school
hub_fingerprint: 9637b6fa5d15642a4ff6879ba00a405ac365eaf2f8b7617e41e24417884cb659
---

---
action:
POSS | Teaching Vacancies | Hampshire | Bordon, South East, GU35 0JB | £13,328.80 Annually (Actual) | Admin Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: admin-assistant-bordon-infant-school
title: Admin Assistant
employer: Bordon Infant School
location: Bordon, South East, GU35 0JB
region: Hampshire
salary: £13,328.80 Annually (Actual)
closing_date: 2027-01-02T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/admin-assistant-bordon-infant-school
hub_fingerprint: a5245fa99b27ce8cb6879b9fba9a76ab745184c039991c18fd40c5323edcc94a
---

---
action:
POSS | Teaching Vacancies | Hertfordshire | Hatfield, East of England, AL9 7BN | £26,847.00 - £28,154.00 Annually (FTE) Pay Range: H4 (SCP 6 - 9) | Administrative & Reprographics Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrative-reprographics-assistant-chancellor-s-school
title: Administrative & Reprographics Assistant
employer: Chancellor's School
location: Hatfield, East of England, AL9 7BN
region: Hertfordshire
salary: £26,847.00 - £28,154.00 Annually (FTE) Pay Range: H4 (SCP 6 - 9)
closing_date: 2026-12-21T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrative-reprographics-assistant-chancellor-s-school
hub_fingerprint: 47d95b5e39cc2d30459eb8922a767884ba876315833075fa8c98818bdedc29ad
---

---
action:
POSS | Teaching Vacancies | Kent | Gravesend, South East, DA11 8AQ | £6,379.00 - £6,570.00 Annually (Actual) Kent Scheme Grade C | Receptionist & Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-administrator-northfleet-school-for-girls
title: Receptionist & Administrator
employer: Northfleet School for Girls
location: Gravesend, South East, DA11 8AQ
region: Kent
salary: £6,379.00 - £6,570.00 Annually (Actual) Kent Scheme Grade C
closing_date: 2027-01-03T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-administrator-northfleet-school-for-girls
hub_fingerprint: ad04e6fe7286170dad85985e066993d3c39f1a992f7046cae07cd68bfad8761d
---

---
action:
POSS | Teaching Vacancies | Leicestershire | Leicester, LE9 9JL | £27,715 - £29,075 FTE | HR Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: hr-administrator-life-multi-academy-trust-leicester-not-recorded
title: HR Administrator
employer: Life Multi Academy Trust
location: Leicester, LE9 9JL
region: Leicestershire
salary: £27,715 - £29,075 FTE
closing_date: 2027-01-06T09:00:59+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/hr-administrator-life-multi-academy-trust-leicester-not-recorded
hub_fingerprint: abacfc49eb86c978c39b9b1af74dc90597095ae885362ad170ba51cf55fae0cd
---

---
action:
POSS | Teaching Vacancies | Leicestershire | Loughborough, East Midlands, LE11 4SQ | £34,811.00 Annually (FTE) | Exams and Data Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: exams-and-data-officer-charnwood-college
title: Exams and Data Officer
employer: Charnwood College
location: Loughborough, East Midlands, LE11 4SQ
region: Leicestershire
salary: £34,811.00 Annually (FTE)
closing_date: 2027-01-04T23:59:00+00:00
reason: Borderline school administration title: data officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/exams-and-data-officer-charnwood-college
hub_fingerprint: 23b5dc0bf350ce5199f0d538e6c93898e8704adc985f90d8da6f4752d2f5fda9
---

---
action:
POSS | Teaching Vacancies | Lincolnshire | Grimsby, Yorkshire and the Humber, DN31 2ES | £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 14 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £23,156.51. | SEN Support Officer (SENSO) (8121)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: sen-support-officer-senso-8121
title: SEN Support Officer (SENSO) (8121)
employer: Macaulay Primary Academy
location: Grimsby, Yorkshire and the Humber, DN31 2ES
region: Lincolnshire
salary: £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 14 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £23,156.51.
closing_date: 2027-01-01T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/sen-support-officer-senso-8121
hub_fingerprint: a7b70f109f8c36e33476363b56763c3b4e462cab7b3640c6c2b4e86fcf1b3ad5
---

---
action:
POSS | Teaching Vacancies | Lincolnshire | Louth, LN11 0HG | £31,866.00 - £35,449.00 Annually (Actual) | HR & Payroll Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: hr-payroll-administrator-lincolnshire-gateway-academies-trust
title: HR & Payroll Administrator
employer: Lincolnshire Gateway Academies Trust
location: Louth, LN11 0HG
region: Lincolnshire
salary: £31,866.00 - £35,449.00 Annually (Actual)
closing_date: 2027-01-11T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/hr-payroll-administrator-lincolnshire-gateway-academies-trust
hub_fingerprint: 383bcb5d316edf2215e787494d785e9d92f2a66fbdf5f8e193bdf95d8b17a8ab
---

---
action:
POSS | Teaching Vacancies | Lincolnshire | Louth, LN11 8RS | £25,899.00 - £27,254.00 Annually (FTE) Term Time Only | Governance Professional
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: governance-professional-inspire-connected-communities-trust
title: Governance Professional
employer: Inspire Connected Communities Trust
location: Louth, LN11 8RS
region: Lincolnshire
salary: £25,899.00 - £27,254.00 Annually (FTE) Term Time Only
closing_date: 2027-01-29T23:59:00+00:00
reason: Borderline school administration title: governance professional
source_url: https://teaching-vacancies.service.gov.uk/jobs/governance-professional-inspire-connected-communities-trust
hub_fingerprint: 350c610219c650aa286c80f04701fedba9b571f11d6116cf0b5cadde52f8f2a7
---

---
action:
POSS | Teaching Vacancies | Lincolnshire | Spalding, East Midlands, PE12 7PU | £23,547.00 - £24,692.00 Annually (Actual) | Safeguarding Team Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: safeguarding-team-assistant
title: Safeguarding Team Assistant
employer: University Academy Holbeach
location: Spalding, East Midlands, PE12 7PU
region: Lincolnshire
salary: £23,547.00 - £24,692.00 Annually (Actual)
closing_date: 2027-01-25T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/safeguarding-team-assistant
hub_fingerprint: 3546f5d6d41aadfd5d4ec0e10685ec0febe337e5f1a27d7fa5ef99c69e39bcf4
---

---
action:
POSS | Teaching Vacancies | London | Beckenham, London, BR3 1RF | £30,843.00 - £32,655.00 Annually (FTE) | Administration Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administration-officer-9a036e50-f3dd-4ece-a25f-6a2dc9d41428
title: Administration Officer
employer: Worsley Bridge Primary School
location: Beckenham, London, BR3 1RF
region: London
salary: £30,843.00 - £32,655.00 Annually (FTE)
closing_date: 2027-01-15T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/administration-officer-9a036e50-f3dd-4ece-a25f-6a2dc9d41428
hub_fingerprint: 72bed44b6bf3cc23c07b1fa52e562f74fd55432d956e60ec8818a63a1f5a85a3
---

---
action:
POSS | Teaching Vacancies | London | Beckenham, London, BR3 3BP | £15,511.00 - £16,188.00 Annually (Actual) | Finance Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-officer-langley-park-school-for-boys
title: Finance Officer
employer: Langley Park School for Boys
location: Beckenham, London, BR3 3BP
region: London
salary: £15,511.00 - £16,188.00 Annually (Actual)
closing_date: 2027-01-10T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-officer-langley-park-school-for-boys
hub_fingerprint: d6ea73eeaa128ea9e024996e066c30f83985296164984aa5602376872e926682
---

---
action:
POSS | Teaching Vacancies | London | Bromley, London, BR2 9EH | £26,008.00 - £26,760.00 Annually (Actual) NJC Scale 3 Points 5 - 7 | Sixth Form Attendance & Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: sixth-form-attendance-administration-assistant-orion-ravensbourne
title: Sixth Form Attendance & Administration Assistant
employer: Orion Ravensbourne
location: Bromley, London, BR2 9EH
region: London
salary: £26,008.00 - £26,760.00 Annually (Actual) NJC Scale 3 Points 5 - 7
closing_date: 2026-12-31T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/sixth-form-attendance-administration-assistant-orion-ravensbourne
hub_fingerprint: 730bbb34499b66d6662b13ad16992a0b88c2b74e148c68721e9fa5c5ab3dd7a2
---

---
action:
POSS | Teaching Vacancies | London | Enfield, London, EN1 4RQ | £27,799 - £28,454 Inclusive of London Weighting | Customer Support Services & Reception Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: customer-support-services-reception-assistant
title: Customer Support Services & Reception Assistant
employer: Capel Manor College
location: Enfield, London, EN1 4RQ
region: London
salary: £27,799 - £28,454 Inclusive of London Weighting
closing_date: 2026-12-20T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/customer-support-services-reception-assistant
hub_fingerprint: 7e8203f35cbb34942bc21052c4e7da5551dd3b1e2d09c50ac00ebc128fa619ca
---

---
action:
POSS | Teaching Vacancies | London | London, London, E17 5DP | Between £32,000-£36,000 | Pastoral Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: pastoral-administrator-walthamstow-academy
title: Pastoral Administrator
employer: Walthamstow Academy
location: London, London, E17 5DP
region: London
salary: Between £32,000-£36,000
closing_date: 2027-01-10T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/pastoral-administrator-walthamstow-academy
hub_fingerprint: 5fc628134c11e8cccc95c1cea5abf9bfa2ff9c7f8e8cd9aff7f1d9c829c186e3
---

---
action:
POSS | Teaching Vacancies | London | London, London, N11 1NP | £5,239.00 - £5,545.00 Annually (Actual) | SEND Administrative Support Assistant (1 Day per Week (7.5 hours))
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: send-administrative-support-assistant-1-day-per-week-7-5-hours
title: SEND Administrative Support Assistant (1 Day per Week (7.5 hours))
employer: St Andrew the Apostle Greek Orthodox School
location: London, London, N11 1NP
region: London
salary: £5,239.00 - £5,545.00 Annually (Actual)
closing_date: 2027-01-04T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/send-administrative-support-assistant-1-day-per-week-7-5-hours
hub_fingerprint: 85d319ea932b80b36fbc8586b7eb765cd5eba205a14a0eb845e7823b9ea53d8c
---

---
action:
POSS | Teaching Vacancies | London | London, London, N17 6AR | £28,441.00 - £29,683.00 Annually (Actual) | Receptionist / Administrative Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-administrative-assistant-776847d0-4392-4d2b-8b91-2350d7bc2a55
title: Receptionist / Administrative Assistant
employer: The Grove
location: London, London, N17 6AR
region: London
salary: £28,441.00 - £29,683.00 Annually (Actual)
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-administrative-assistant-776847d0-4392-4d2b-8b91-2350d7bc2a55
hub_fingerprint: b9269c622566b4f2c0c1307e655b2a997e1edcea455d24127c174c715687e9bd
---

---
action:
POSS | Teaching Vacancies | London | London, London, NW2 1TR | £34,116.00 - £36,627.00 Annually (Actual) | Finance Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-officer-clarion
title: Finance Officer
employer: Clarion
location: London, London, NW2 1TR
region: London
salary: £34,116.00 - £36,627.00 Annually (Actual)
closing_date: 2027-01-11T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-officer-clarion
hub_fingerprint: c9922279e7b7bf0687c86aec497789a3cade7067668dfcea8ee8d864ff459efa
---

---
action:
POSS | Teaching Vacancies | London | London, London, NW7 2EP | SCP 15 £29,291 to SCP 18 £30,612 | Attendance Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: attendance-officer-copthall-school
title: Attendance Officer
employer: Copthall School
location: London, London, NW7 2EP
region: London
salary: SCP 15 £29,291 to SCP 18 £30,612
closing_date: 2027-01-04T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/attendance-officer-copthall-school
hub_fingerprint: f500744d24bfe5a2192e749120214f852cd8255e8ab3f07dcbf69c80235e785b
---

---
action:
POSS | Teaching Vacancies | London | London, London, SW11 6BF | £30,222 - £31,976 per year | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-ark-bolingbroke-academy
title: Receptionist
employer: Ark Bolingbroke Academy
location: London, London, SW11 6BF
region: London
salary: £30,222 - £31,976 per year
closing_date: 2027-01-04T00:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-ark-bolingbroke-academy
hub_fingerprint: 2e61cc244ac4322b7de3804f17e514a0058ad1c2747b758292498267c5965916
---

---
action:
POSS | Teaching Vacancies | London | London, London, SW18 5JR | £57,180 | Accountant (Part-time)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: accountant-part-time
title: Accountant (Part-time)
employer: Saint Cecilia's Church of England School
location: London, London, SW18 5JR
region: London
salary: £57,180
closing_date: 2027-01-04T09:00:00+00:00
reason: Part-time finance requires actual earnings/hours and qualification checks
source_url: https://teaching-vacancies.service.gov.uk/jobs/accountant-part-time
hub_fingerprint: a90f06892939df796f3b5c4ecc0fb41a9ffba42f9ba2ad50219d419e5ea981c9
---

---
action:
POSS | Teaching Vacancies | London | London, SE14 5SF | £34,029.00 - £40,153.00 Annually (FTE) | Trust Finance Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: trust-finance-officer-haberdashers-aske-s-federation-trust
title: Trust Finance Officer
employer: Haberdashers' Aske's Federation Trust
location: London, SE14 5SF
region: London
salary: £34,029.00 - £40,153.00 Annually (FTE)
closing_date: 2026-12-31T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/trust-finance-officer-haberdashers-aske-s-federation-trust
hub_fingerprint: 1d3719c1e7b21f9cc1e39e0b0652bc6b3964bb3e02ccd777e539bacb2b12e72f
---

---
action:
POSS | Teaching Vacancies | London | London, SE28 8AT | £30,408.00 - £32,655.00 Annually (Actual) | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-bee7c77d-cfaf-449c-9ce6-9d756e6ad677
title: Finance Assistant
employer: Polymat
location: London, SE28 8AT
region: London
salary: £30,408.00 - £32,655.00 Annually (Actual)
closing_date: 2027-01-03T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-bee7c77d-cfaf-449c-9ce6-9d756e6ad677
hub_fingerprint: 33286c47aa0bbc3bda8038b3c2a6acad45a823ed94da221761763e9ec2fd461d
---

---
action:
POSS | Teaching Vacancies | London | Loughton, East of England, IG10 1HR | £9,338.44 Annually (Actual) | Admin Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: admin-assistant-staples-road-primary-school
title: Admin Assistant
employer: Staples Road Primary School
location: Loughton, East of England, IG10 1HR
region: London
salary: £9,338.44 Annually (Actual)
closing_date: 2027-01-01T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/admin-assistant-staples-road-primary-school
hub_fingerprint: 708badc5f6f10c5b5c06e6ae531d1e0eb71ed74a83a4d191ed8223285bb1f8f4
---

---
action:
POSS | Teaching Vacancies | London | Romford, RM6 4TR | £31,284.00 - £32,653.00 Annually (FTE) OUTL4 (SCP 7-10) | Recruitment Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: recruitment-administrator-astrum-multi-academy-trust
title: Recruitment Administrator
employer: Astrum Multi Academy Trust
location: Romford, RM6 4TR
region: London
salary: £31,284.00 - £32,653.00 Annually (FTE) OUTL4 (SCP 7-10)
closing_date: 2027-01-06T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/recruitment-administrator-astrum-multi-academy-trust
hub_fingerprint: b4e9c7e522742428f2a2e027464053204e1de7915fe532670675a117ed4b3db2
---

---
action:
POSS | Teaching Vacancies | London | Southall, London, UB1 2GU | £11,025.00 - £11,503.00 Annually (Actual) 14 hrs per week plus 2 inset days. 3 extra days to be taken as leave during term time. | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-greenford-high-school
title: Finance Assistant
employer: Greenford High School
location: Southall, London, UB1 2GU
region: London
salary: £11,025.00 - £11,503.00 Annually (Actual) 14 hrs per week plus 2 inset days. 3 extra days to be taken as leave during term time.
closing_date: 2027-01-14T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-greenford-high-school
hub_fingerprint: e04caaba7763727f86b4cb26fddf2773278cccbdf51b6f10a20b322a9d4da223
---

---
action:
POSS | Teaching Vacancies | London | West Wickham, London, BR4 0BA | £17,125.00 - £23,353.00 Annually (Actual) BR5 SCP 13-17 | Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administration-assistant-f0faa9e8-3efb-4b39-b683-6a596013dbed
title: Administration Assistant
employer: Hawes Down Primary School
location: West Wickham, London, BR4 0BA
region: London
salary: £17,125.00 - £23,353.00 Annually (Actual) BR5 SCP 13-17
closing_date: 2027-01-04T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administration-assistant-f0faa9e8-3efb-4b39-b683-6a596013dbed
hub_fingerprint: eadbda665f789d38853357b9e5a1544dfd3b442f5426a3e9b68ab26ff3379874
---

---
action:
POSS | Teaching Vacancies | Merseyside - Liverpool | Liverpool, North West, L12 1LF | £24,106.00 Annually (Actual) 28153 FTE | Student Services Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: student-services-assistant-st-edward-s-college-liverpool-merseyside
title: Student Services Assistant
employer: St Edward's College
location: Liverpool, North West, L12 1LF
region: Merseyside - Liverpool
salary: £24,106.00 Annually (Actual) 28153 FTE
closing_date: 2027-01-08T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/student-services-assistant-st-edward-s-college-liverpool-merseyside
hub_fingerprint: 501f351a115558af2bb86b7a05c9b2512fa23833d8110bbd93f3e7af902ecf2e
---

---
action:
POSS | Teaching Vacancies | Merseyside - St Helens & Knowsley | St. Helens, North West, WA10 4QH | £28,739.97 - £31,117.14 Annually (Actual) | Exams and Data Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: exams-and-data-officer-de-la-salle-school
title: Exams and Data Officer
employer: De La Salle School
location: St. Helens, North West, WA10 4QH
region: Merseyside - St Helens & Knowsley
salary: £28,739.97 - £31,117.14 Annually (Actual)
closing_date: 2027-01-04T16:00:00+00:00
reason: Borderline school administration title: data officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/exams-and-data-officer-de-la-salle-school
hub_fingerprint: bcd13976f074a33c65fd9c590b1f7d777cac8681c6d89b7ee7af0d40d27a6183
---

---
action:
POSS | Teaching Vacancies | Norfolk | Norwich, East of England, NR2 2LJ | £25,255 - £27,373 per annum | Apprenticeship Data Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: apprenticeship-data-officer
title: Apprenticeship Data Officer
employer: Norwich City College of Further and Higher Education
location: Norwich, East of England, NR2 2LJ
region: Norfolk
salary: £25,255 - £27,373 per annum
closing_date: 2027-01-04T23:59:00+00:00
reason: Borderline school administration title: data officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/apprenticeship-data-officer
hub_fingerprint: 7f746db42fc15982e6fc3b1a3253cf12f0517cbb216967c3171bbc61a441f3a0
---

---
action:
POSS | Teaching Vacancies | North East | Durham, North East, DH1 5ES | Support Grade C03; £29,320 per annum | Organisational Development and Staff Engagement Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: organisational-development-and-staff-engagement-assistant-new-college-durham
title: Organisational Development and Staff Engagement Assistant
employer: New College Durham
location: Durham, North East, DH1 5ES
region: North East
salary: Support Grade C03; £29,320 per annum
closing_date: 2027-01-03T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/organisational-development-and-staff-engagement-assistant-new-college-durham
hub_fingerprint: 661522d471b33341192557e6d80a0cb42eccc16b07be8331e77d5e846245a9c5
---

---
action:
POSS | Teaching Vacancies | Northamptonshire | Kettering, East Midlands, NN14 1HD | £26,846.00 - £27,274.00 Annually (FTE) Will be pro-rata | Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrator-isham-church-of-england-primary-school
title: Administrator
employer: Isham Church of England Primary School
location: Kettering, East Midlands, NN14 1HD
region: Northamptonshire
salary: £26,846.00 - £27,274.00 Annually (FTE) Will be pro-rata
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrator-isham-church-of-england-primary-school
hub_fingerprint: 77b2ee55ea981fce0cb7f719362d591a1371bb1593748f13327716ce61484944
---

---
action:
POSS | Teaching Vacancies | Northamptonshire | Kettering, East Midlands, NN16 9NS | £16,424.04 - £17,314.50 Annually (Actual) Salary: £16,424.04 – £17,314.50 per annum (actual), equivalent to £25,896 – £27,300 FTE, depending on skills and experience. | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-kettering-buccleuch-academy
title: Finance Assistant
employer: Kettering Buccleuch Academy
location: Kettering, East Midlands, NN16 9NS
region: Northamptonshire
salary: £16,424.04 - £17,314.50 Annually (Actual) Salary: £16,424.04 – £17,314.50 per annum (actual), equivalent to £25,896 – £27,300 FTE, depending on skills and experience.
closing_date: 2027-01-14T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-kettering-buccleuch-academy
hub_fingerprint: a7f7385c4b10729ae17798a1005df32dd84e1f639027bbafc402f1d627f0822a
---

---
action:
POSS | Teaching Vacancies | Nottinghamshire | Mansfield, East Midlands, NG19 6BW | £8,359.00 - £8,624.00 Annually (Actual) | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-all-saints-catholic-voluntary-academy
title: Receptionist
employer: All Saints' Catholic Voluntary Academy
location: Mansfield, East Midlands, NG19 6BW
region: Nottinghamshire
salary: £8,359.00 - £8,624.00 Annually (Actual)
closing_date: 2027-01-08T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-all-saints-catholic-voluntary-academy
hub_fingerprint: c2a278c89889baf0e73bd220419d9b7f54554237e62bf593325cf14830eadf96
---

---
action:
POSS | Teaching Vacancies | Nottinghamshire | Mansfield, East Midlands, NG19 8DF | £25,614.00 - £26,016.00 Annually (FTE) GAT 3, 37 hours per week, Monday - Friday, Term Time only (salary pro-rata) | Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrator-the-bramble-academy-mansfield-nottinghamshire
title: Administrator
employer: The Bramble Academy
location: Mansfield, East Midlands, NG19 8DF
region: Nottinghamshire
salary: £25,614.00 - £26,016.00 Annually (FTE) GAT 3, 37 hours per week, Monday - Friday, Term Time only (salary pro-rata)
closing_date: 2027-01-10T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrator-the-bramble-academy-mansfield-nottinghamshire
hub_fingerprint: c2d8a1ff33847f3704ab255cf806df2d11702e1fc28f343344dc2520aaa2ae0c
---

---
action:
POSS | Teaching Vacancies | Nottinghamshire | Mansfield, East Midlands, NG19 8QA | £9,634.00 - £10,100.00 Annually (Actual) Grade 2: £9,634 - £10,100 per annum (£26,016 - £27,274 FTE) | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-2bc00f76-59ea-4621-907f-23618be7d88d
title: Receptionist
employer: The Manor Academy
location: Mansfield, East Midlands, NG19 8QA
region: Nottinghamshire
salary: £9,634.00 - £10,100.00 Annually (Actual) Grade 2: £9,634 - £10,100 per annum (£26,016 - £27,274 FTE)
closing_date: 2027-01-03T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-2bc00f76-59ea-4621-907f-23618be7d88d
hub_fingerprint: 5a12f90a4d80fdfd1177124ece615dcfc209325811f6e02f65efdc49dd88375c
---

---
action:
POSS | Teaching Vacancies | Nottinghamshire | Nottingham, East Midlands, NG10 4WT | £21,567.00 - £22,610.00 Annually (Actual) Grade 2: £21,567 - £22,610 actual salary per annum pro rata (£25,185 - £26,403 FTE) | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-419f4bcb-6243-452b-beba-feec8444718c
title: Receptionist
employer: Wilsthorpe School
location: Nottingham, East Midlands, NG10 4WT
region: Nottinghamshire
salary: £21,567.00 - £22,610.00 Annually (Actual) Grade 2: £21,567 - £22,610 actual salary per annum pro rata (£25,185 - £26,403 FTE)
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-419f4bcb-6243-452b-beba-feec8444718c
hub_fingerprint: c04024ddfdd173c1af1ec125f4b3903dcb0b21cc6e71e2e795439788d051c37b
---

---
action:
POSS | Teaching Vacancies | Nottinghamshire | Nottingham, East Midlands, NG17 8HP | £22,279.00 - £23,356.00 Annually (Actual) Grade 2: £22,279 - £23,356 pro rata per annum (£26,016 - £27,274 FTE) | Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrator-ashfield-comprehensive-school
title: Administrator
employer: Ashfield Comprehensive School
location: Nottingham, East Midlands, NG17 8HP
region: Nottinghamshire
salary: £22,279.00 - £23,356.00 Annually (Actual) Grade 2: £22,279 - £23,356 pro rata per annum (£26,016 - £27,274 FTE)
closing_date: 2027-01-03T16:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrator-ashfield-comprehensive-school
hub_fingerprint: 23c9cd9da60d94e928594904520f5a0b0eaf2b273bdac9a6945963df420e1386
---

---
action:
POSS | Teaching Vacancies | Nottinghamshire | Nottingham, East Midlands, NG8 2FT | £25,666.00 - £27,970.00 Annually (FTE) | Finance Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-administrator-fernwood-school-nottingham-nottinghamshire
title: Finance Administrator
employer: Fernwood School
location: Nottingham, East Midlands, NG8 2FT
region: Nottinghamshire
salary: £25,666.00 - £27,970.00 Annually (FTE)
closing_date: 2027-01-18T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-administrator-fernwood-school-nottingham-nottinghamshire
hub_fingerprint: 161e09c6a9152ce8d88a3cc3d12c08afa5ddbcb1ef0af29ee2e9d6785d5d38ee
---

---
action:
POSS | Teaching Vacancies | Oxfordshire | Banbury, South East, OX16 0ET | £26,017.00 - £26,017.00 Annually (FTE) | School Office Assitant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: school-office-assitant
title: School Office Assitant
employer: St Joseph's Catholic Primary School, Banbury
location: Banbury, South East, OX16 0ET
region: Oxfordshire
salary: £26,017.00 - £26,017.00 Annually (FTE)
closing_date: 2027-01-08T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/school-office-assitant
hub_fingerprint: 213a6a8053b452bcd0cb7d90a07c1d70004f1dc1753bff4f17eb10f649f1c1d6
---

---
action:
POSS | Teaching Vacancies | Oxfordshire | Carterton, South East, OX18 1BU | G5.7 FTE £27,275 Temp fixed term contract - maternity cover to end of March 28. | Finance assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-carterton-community-college
title: Finance assistant
employer: Carterton Community College
location: Carterton, South East, OX18 1BU
region: Oxfordshire
salary: G5.7 FTE £27,275 Temp fixed term contract - maternity cover to end of March 28.
closing_date: 2027-01-11T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-carterton-community-college
hub_fingerprint: 8dc7f618ca462f34f3a386fee5fd4a0ee2913e78dbd3c07aca723b2c6fff795b
---

---
action:
POSS | Teaching Vacancies | Oxfordshire | Faringdon, SN7 7LB | £30,023.00 - £32,045.00 Monthly Support Staff NJC Grade 7. 2.25 hours per week per school. Actual Annual Salary in the region of £1,530 - £1,633 | Clerk to Local Governing Commitee
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: clerk-to-local-governing-commitee
title: Clerk to Local Governing Commitee
employer: Cambrian Learning Trust
location: Faringdon, SN7 7LB
region: Oxfordshire
salary: £30,023.00 - £32,045.00 Monthly Support Staff NJC Grade 7. 2.25 hours per week per school. Actual Annual Salary in the region of £1,530 - £1,633
closing_date: 2027-01-15T23:59:00+00:00
reason: Salary period needs verification
source_url: https://teaching-vacancies.service.gov.uk/jobs/clerk-to-local-governing-commitee
hub_fingerprint: 555a05678943a464bb46da2a500006eb96df2fcc3d20db344ec75434aa68ac89
---

---
action:
POSS | Teaching Vacancies | Oxfordshire | Oxford, South East, OX33 1QH | £4,946.00 - £5,359.00 Annually (Actual) Grade 6 Pro rata £4946 - £5359 (Full time equivalent £27710 - £30025) | Access Arrangements Coordinator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: access-arrangements-coordinator-wheatley-park-school
title: Access Arrangements Coordinator
employer: Wheatley Park School
location: Oxford, South East, OX33 1QH
region: Oxfordshire
salary: £4,946.00 - £5,359.00 Annually (Actual) Grade 6 Pro rata £4946 - £5359 (Full time equivalent £27710 - £30025)
closing_date: 2027-01-06T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/access-arrangements-coordinator-wheatley-park-school
hub_fingerprint: 31bc2444ada9700896d1c98cf5fa8b0964400e4b74a0859b031d2d762cac7282
---

---
action:
POSS | Teaching Vacancies | Oxfordshire | Wantage, South East, OX12 0GR | £26,016.00 - £26,427.00 Annually (FTE) £15076- £15,315 | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-st-johns-cofe-academy
title: Receptionist
employer: St Johns CofE Academy
location: Wantage, South East, OX12 0GR
region: Oxfordshire
salary: £26,016.00 - £26,427.00 Annually (FTE) £15076- £15,315
closing_date: 2027-01-08T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-st-johns-cofe-academy
hub_fingerprint: 835985c86c8fff0382d87f17091e108b4b58c27d5fafa4967f10f1b916b4d873
---

---
action:
POSS | Teaching Vacancies | Oxfordshire | Witney, South East, OX28 5JZ | £26,847.00 - £29,542.00 Annually (FTE) Actual salary £24,435 - £26,888 | Office Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: office-administrator-fbbfa4a9-0038-4a4a-a262-6457e0e04bc6
title: Office Administrator
employer: Our Lady of Lourdes Catholic Primary School, Witney
location: Witney, South East, OX28 5JZ
region: Oxfordshire
salary: £26,847.00 - £29,542.00 Annually (FTE) Actual salary £24,435 - £26,888
closing_date: 2027-01-11T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/office-administrator-fbbfa4a9-0038-4a4a-a262-6457e0e04bc6
hub_fingerprint: 96471a6b51801394372c53cd8bce4199ef743c57bd0d7ebfbfa78ab516e8253c
---

---
action:
POSS | Teaching Vacancies | Shropshire | Telford, TF2 9TW | £27,898.00 - £29,810.00 Annually (Actual) | HR Co-ordinator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: hr-co-ordinator-learning-community-trust
title: HR Co-ordinator
employer: Learning Community Trust
location: Telford, TF2 9TW
region: Shropshire
salary: £27,898.00 - £29,810.00 Annually (Actual)
closing_date: 2027-01-11T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/hr-co-ordinator-learning-community-trust
hub_fingerprint: 001f6d0e747d6529d500cd5613bf3ba0673160c2c1a374cb257360d5d9dd4dcf
---

---
action:
POSS | Teaching Vacancies | Somerset | Radstock, South West, BA3 3NQ | £20,017 - £20,996 | Trust Estates Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: trust-estates-administration-assistant
title: Trust Estates Administration Assistant
employer: Writhlington School
location: Radstock, South West, BA3 3NQ
region: Somerset
salary: £20,017 - £20,996
closing_date: 2027-01-03T23:59:59+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/trust-estates-administration-assistant
hub_fingerprint: 3b8971e3faa508cf40b2ffddc3307a5d43b5fcf948054159d3932cac9410cd45
---

---
action:
POSS | Teaching Vacancies | Suffolk | Ipswich, East of England, IP5 2PB | £26,016.00 - £29,071.00 Annually (FTE) The pro rata salary (15 hours, 39 weeks) is £8995.76 - £10,052 | Curriculum Support Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: curriculum-support-assistant-kesgrave-high-school-ipswich-suffolk
title: Curriculum Support Assistant
employer: Kesgrave High School
location: Ipswich, East of England, IP5 2PB
region: Suffolk
salary: £26,016.00 - £29,071.00 Annually (FTE) The pro rata salary (15 hours, 39 weeks) is £8995.76 - £10,052
closing_date: 2027-01-13T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/curriculum-support-assistant-kesgrave-high-school-ipswich-suffolk
hub_fingerprint: 03d7e229c5aa86ec830daa7b4ba839c9bad83203b71e94b510a4e273171671cc
---

---
action:
POSS | Teaching Vacancies | Suffolk | Woodbridge, IP13 0RP | £41,177.00 - £45,166.00 Annually (FTE) | Trust Finance Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: trust-finance-officer-east-anglian-schools-trust-ltd-woodbridge-not-recorded
title: Trust Finance Officer
employer: East Anglian Schools Trust Ltd
location: Woodbridge, IP13 0RP
region: Suffolk
salary: £41,177.00 - £45,166.00 Annually (FTE)
closing_date: 2027-01-31T23:59:00+00:00
reason: Office/finance salary over £40k
source_url: https://teaching-vacancies.service.gov.uk/jobs/trust-finance-officer-east-anglian-schools-trust-ltd-woodbridge-not-recorded
hub_fingerprint: fd13a469efeb8e09dced19e43a19452c39d5c594ec5d72c3cc3c6a67c2857e5d
---

---
action:
POSS | Teaching Vacancies | Surrey | Epsom, South East, KT18 7AD | £15,406.00 - £16,803.00 Annually (Actual) PS5 FTE range £28,769 - £30,819 | Attendance & Communications Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: attendance-communications-officer-st-martin-s-church-of-england-junior-school
title: Attendance & Communications Officer
employer: St Martin's Church of England Junior School
location: Epsom, South East, KT18 7AD
region: Surrey
salary: £15,406.00 - £16,803.00 Annually (Actual) PS5 FTE range £28,769 - £30,819
closing_date: 2027-01-12T09:00:00+00:00
reason: Borderline school administration title: communications officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/attendance-communications-officer-st-martin-s-church-of-england-junior-school
hub_fingerprint: fc3160d0dc1b227fc820421b621f9bc86ceaeb32b2308d8ef9a4379ca1d39bbe
---

---
action:
POSS | Teaching Vacancies | Surrey | Godalming, South East, GU8 4DX | Grade S3, scale point 20.1 – 23; FTE £29,583.00 - £31,491.00; Actual: £25,331.89 - £26,965.71; Dependent on qualifications and experience | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-st-dominic-s-school
title: Receptionist
employer: St Dominic's School
location: Godalming, South East, GU8 4DX
region: Surrey
salary: Grade S3, scale point 20.1 – 23; FTE £29,583.00 - £31,491.00; Actual: £25,331.89 - £26,965.71; Dependent on qualifications and experience
closing_date: 2027-01-10T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-st-dominic-s-school
hub_fingerprint: 654e07b9dd22412c2d725305bd7fdfcd93ab849292c4cfdf088de61d19666015
---

---
action:
POSS | Teaching Vacancies | Surrey | Sunbury-on-Thames, South East, TW16 6LF | £24,570.00 - £26,730.00 Annually (Actual) P5 (FTE £28,700 to £31,224pa) | SEND Adminstrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: send-adminstrator-sunbury-manor-school
title: SEND Adminstrator
employer: Sunbury Manor School
location: Sunbury-on-Thames, South East, TW16 6LF
region: Surrey
salary: £24,570.00 - £26,730.00 Annually (Actual) P5 (FTE £28,700 to £31,224pa)
closing_date: 2027-01-10T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/send-adminstrator-sunbury-manor-school
hub_fingerprint: 93ed11e28449043f9160ecf646060c188ff04e7e7349aadc6abfae000a39e478
---

---
action:
POSS | Teaching Vacancies | Surrey | Weybridge, South East, KT13 8UZ | £34,659.00 - £36,943.00 Annually (FTE) Actual Salary: £9,786 - £10,430 per annum | Clerk to the Local Advisory Board
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: clerk-to-the-local-advisory-board-heathside-school
title: Clerk to the Local Advisory Board
employer: Heathside School
location: Weybridge, South East, KT13 8UZ
region: Surrey
salary: £34,659.00 - £36,943.00 Annually (FTE) Actual Salary: £9,786 - £10,430 per annum
closing_date: 2027-01-11T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/clerk-to-the-local-advisory-board-heathside-school
hub_fingerprint: c7fb60ce7a7fdcdad87821f1e3a36820257b62fa8d4d3945f147c6f686bcefb4
---

---
action:
POSS | Teaching Vacancies | Sussex | Crawley, South East, RH11 0DB | £35,934.72 - £39,317.98 Annually (Actual) Working 40 weeks per year (term time, plus two additional weeks), with salary paid in 12 equal monthly instalments, calculated over 46.2 weeks inclusive of annual leave. | Data and Admissions Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: data-and-admissions-officer-ifield-community-college
title: Data and Admissions Officer
employer: Ifield Community College
location: Crawley, South East, RH11 0DB
region: Sussex
salary: £35,934.72 - £39,317.98 Annually (Actual) Working 40 weeks per year (term time, plus two additional weeks), with salary paid in 12 equal monthly instalments, calculated over 46.2 weeks inclusive of annual leave.
closing_date: 2027-01-11T12:00:00+00:00
reason: Salary period needs verification
source_url: https://teaching-vacancies.service.gov.uk/jobs/data-and-admissions-officer-ifield-community-college
hub_fingerprint: f8320aacd5d985717fde06e096d7c2d5d5ca36d02fb15e341505fba2b7a24d61
---

---
action:
POSS | Teaching Vacancies | West Midlands - Birmingham & Solihull | Birmingham, West Midlands, B28 8RY | £21,775.00 - £23,933.00 Annually (Actual) | School Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: school-administrator-lakey-lane-primary-school-birmingham-west-midlands
title: School Administrator
employer: Lakey Lane Primary School
location: Birmingham, West Midlands, B28 8RY
region: West Midlands - Birmingham & Solihull
salary: £21,775.00 - £23,933.00 Annually (Actual)
closing_date: 2027-01-05T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/school-administrator-lakey-lane-primary-school-birmingham-west-midlands
hub_fingerprint: 0599f4b617a7e719011948216b71ba04aa3c5adf08d820be1f81ded05192b2be
---

---
action:
POSS | Teaching Vacancies | West Midlands - Birmingham & Solihull | Birmingham, West Midlands, B31 2DJ | £25,664.00 - £27,763.00 Annually (FTE) This is a term time only role | School Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: school-receptionist-st-laurence-church-junior-school
title: School Receptionist
employer: St Laurence Church Junior School
location: Birmingham, West Midlands, B31 2DJ
region: West Midlands - Birmingham & Solihull
salary: £25,664.00 - £27,763.00 Annually (FTE) This is a term time only role
closing_date: 2027-01-04T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/school-receptionist-st-laurence-church-junior-school
hub_fingerprint: 8af48ccd6f3244b8d7fd2b44b7a2c8339c4b73aed6556f08d208b5cf31b706da
---

---
action:
POSS | Teaching Vacancies | West Midlands - Birmingham & Solihull | Birmingham, West Midlands, B43 6LN | £26,427.00 - £26,847.00 Annually (FTE) Pro-rata Salary £12,341.74- £12,537.89 p.a. | School Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: school-administrator-holy-name-catholic-primary-school-birmingham-west-midlands
title: School Administrator
employer: Holy Name Catholic Primary School
location: Birmingham, West Midlands, B43 6LN
region: West Midlands - Birmingham & Solihull
salary: £26,427.00 - £26,847.00 Annually (FTE) Pro-rata Salary £12,341.74- £12,537.89 p.a.
closing_date: 2027-01-04T10:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/school-administrator-holy-name-catholic-primary-school-birmingham-west-midlands
hub_fingerprint: 31a727bb0ba6792a7bf270929200ce208e552e46fdc3fe33d25343d0e7f12bba
---

---
action:
POSS | Teaching Vacancies | West Midlands - Black Country | Dudley, West Midlands, DY1 4AS | FTE Salary: £31,868 - £34,621 per annum | Payroll Officer - full time and part time considered
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: payroll-officer-full-time-and-part-time-considered
title: Payroll Officer - full time and part time considered
employer: Dudley College of Technology
location: Dudley, West Midlands, DY1 4AS
region: West Midlands - Black Country
salary: FTE Salary: £31,868 - £34,621 per annum
closing_date: 2027-01-03T23:59:00+00:00
reason: Part-time finance requires actual earnings/hours and qualification checks
source_url: https://teaching-vacancies.service.gov.uk/jobs/payroll-officer-full-time-and-part-time-considered
hub_fingerprint: 3989d3a1ba1dd7c5956d5091ccfdb325bc09d144fc0e288577a81a1c8ca2843f
---

---
action:
POSS | Teaching Vacancies | West Midlands - Black Country | Walsall, West Midlands, WS6 7JQ | £22,477.00 - £23,564.00 Annually (Actual) | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-cheslyn-hay-academy
title: Receptionist
employer: Cheslyn Hay Academy
location: Walsall, West Midlands, WS6 7JQ
region: West Midlands - Black Country
salary: £22,477.00 - £23,564.00 Annually (Actual)
closing_date: 2027-01-04T16:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-cheslyn-hay-academy
hub_fingerprint: 9411381970525055fdb4b17c518ccca0a56f7d40aff0250b4fb46c4f2a1f4c4b
---

---
action:
POSS | Teaching Vacancies | West Midlands - Coventry & Warwickshire | Leamington Spa, West Midlands, CV31 1NJ | £4,734.00 - £5,045.00 Annually (Actual) Band F - SCP 7 - 10 | Office Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: office-administrator-st-anthony-s-catholic-primary-academy-leamington-spa-warwickshire
title: Office Administrator
employer: St Anthony's Catholic Primary Academy
location: Leamington Spa, West Midlands, CV31 1NJ
region: West Midlands - Coventry & Warwickshire
salary: £4,734.00 - £5,045.00 Annually (Actual) Band F - SCP 7 - 10
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/office-administrator-st-anthony-s-catholic-primary-academy-leamington-spa-warwickshire
hub_fingerprint: 171137a94eb993599dac0c442ecd575a30565fe3590c7d30e8ccdc488cfd3142
---

---
action:
POSS | Teaching Vacancies | West Midlands - Coventry & Warwickshire | Leamington Spa, West Midlands, CV31 2LJ | £22,278.00 - £22,630.00 Annually (Actual) Band D - SCP 4 -5 | Office Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: office-administrator-st-joseph-s-catholic-primary-academy-leamington-spa-warwickshire
title: Office Administrator
employer: St Joseph's Catholic Primary Academy
location: Leamington Spa, West Midlands, CV31 2LJ
region: West Midlands - Coventry & Warwickshire
salary: £22,278.00 - £22,630.00 Annually (Actual) Band D - SCP 4 -5
closing_date: 2027-01-15T16:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/office-administrator-st-joseph-s-catholic-primary-academy-leamington-spa-warwickshire
hub_fingerprint: 0e78959237637d75c0d056e75ae3dd0fd81ce9aaf38dc3f8f19fa452e02b03c6
---

---
action:
POSS | Teaching Vacancies | West Midlands - Coventry & Warwickshire | Stratford-upon-Avon, West Midlands, CV37 8QW | £26,428.00 - £26,847.00 Annually (FTE) Grade 3, points 5 to 6. Salary will be pro-rated based on hours/weeks worked. | Office Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: office-administrator-tudor-grange-primary-academy-meon-vale-stratford-upon-avon
title: Office Administrator
employer: Tudor Grange Primary Academy Meon Vale
location: Stratford-upon-Avon, West Midlands, CV37 8QW
region: West Midlands - Coventry & Warwickshire
salary: £26,428.00 - £26,847.00 Annually (FTE) Grade 3, points 5 to 6. Salary will be pro-rated based on hours/weeks worked.
closing_date: 2027-01-04T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/office-administrator-tudor-grange-primary-academy-meon-vale-stratford-upon-avon
hub_fingerprint: 631d10685e2b6e58912fcc4455d34a6131648f68ecbbf2c522f46be74692b06c
---

---
action:
POSS | Teaching Vacancies | Wiltshire | Calne, SN11 0DS | £26,427.00 - £27,274.00 Annually (FTE) NJC Grade C Pt 5 - 7 | [261207] Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: 261207-finance-assistant
title: [261207] Finance Assistant
employer: Reach South Academy Trust
location: Calne, SN11 0DS
region: Wiltshire
salary: £26,427.00 - £27,274.00 Annually (FTE) NJC Grade C Pt 5 - 7
closing_date: 2027-01-17T23:59:00+00:00
reason: Part-time finance requires actual earnings/hours and qualification checks
source_url: https://teaching-vacancies.service.gov.uk/jobs/261207-finance-assistant
hub_fingerprint: de7265cd189942a82a5e464e86156588430a9dd4d9e4460b8da1dedee9c9b70a
---

---
action:
POSS | Teaching Vacancies | Yorkshire - South | Barnsley, Yorkshire and the Humber, S70 2YW | Salary: £21,622per annum (£26,667 full time equivalent) Pay Award Pending | Work Placement Coordinator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: work-placement-coordinator-barnsley-college
title: Work Placement Coordinator
employer: Barnsley College
location: Barnsley, Yorkshire and the Humber, S70 2YW
region: Yorkshire - South
salary: Salary: £21,622per annum (£26,667 full time equivalent) Pay Award Pending
closing_date: 2027-01-03T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/work-placement-coordinator-barnsley-college
hub_fingerprint: 5bc94e82961df2d5296fe9635c736f6819ce551b53d0454af4438aa33a2b355c
---

---
action:
POSS | Teaching Vacancies | Yorkshire - South | Doncaster, Yorkshire and the Humber, DN12 3LZ | £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 14 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £22,215.66. | SEN Support Officer (SENSO) (7956)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: sen-support-officer-senso-7956-morley-place-academy
title: SEN Support Officer (SENSO) (7956)
employer: Morley Place Academy
location: Doncaster, Yorkshire and the Humber, DN12 3LZ
region: Yorkshire - South
salary: £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 14 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £22,215.66.
closing_date: 2027-01-08T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/sen-support-officer-senso-7956-morley-place-academy
hub_fingerprint: b18559bd5ed0356dd68c769f3a5efd5a41e5511c44986603eee384bc247c6a61
---

---
action:
POSS | Teaching Vacancies | Yorkshire - South | Rotherham, Yorkshire and the Humber, S60 4AG | SCP 5 - 6 £26,427 - £26,847 | School Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: school-administrator-whiston-worrygoose-junior-and-infant-school
title: School Administrator
employer: Whiston Worrygoose Junior and Infant School
location: Rotherham, Yorkshire and the Humber, S60 4AG
region: Yorkshire - South
salary: SCP 5 - 6 £26,427 - £26,847
closing_date: 2027-01-08T23:59:59+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/school-administrator-whiston-worrygoose-junior-and-infant-school
hub_fingerprint: 0f4a9dcdd5bfd07f4e033fb7c582445032f9ebb7346f354ed7f888c16711e905
---

---
action:
POSS | Teaching Vacancies | Yorkshire - South | Sheffield, S9 4LR | £31,015.00 - £33,673.00 Annually (Actual) Grade 5 SCP 15 to 20 | HR Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: hr-administrator-76734f7c-3279-40cc-a668-2ae6ecd2f9a1
title: HR Administrator
employer: Chorus Education Trust
location: Sheffield, S9 4LR
region: Yorkshire - South
salary: £31,015.00 - £33,673.00 Annually (Actual) Grade 5 SCP 15 to 20
closing_date: 2027-01-03T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/hr-administrator-76734f7c-3279-40cc-a668-2ae6ecd2f9a1
hub_fingerprint: bf5ddde0fecfcdc37d4981c6b047691ba2fa546b3b7c61fe92cfb81c40f15d18
---

---
action:
POSS | Teaching Vacancies | Yorkshire - South | Sheffield, Yorkshire and the Humber, S12 3AB | £12,998.02 | Office Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: office-administrator-birley-primary-academy
title: Office Administrator
employer: Birley Primary Academy
location: Sheffield, Yorkshire and the Humber, S12 3AB
region: Yorkshire - South
salary: £12,998.02
closing_date: 2027-01-05T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/office-administrator-birley-primary-academy
hub_fingerprint: 11194c0b8f4b13ebdd33dc3d596e2c790342292f78631d129ba56e269edad938
---

---
action:
POSS | Teaching Vacancies | Yorkshire - South | Sheffield, Yorkshire and the Humber, S26 4SF | £23,199.00 - £23,315.00 Annually (Actual) Band D Points 6 - 7. Based on full time salary of £26,340 - £26,472 - pay award pending. (plus an additional 1 week of pay if the appointee has 5 years or more continuous service with the Local Authority) | SEND Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: send-administrator-aa7fd2ca-797a-49b8-881c-a28b286209de
title: SEND Administrator
employer: Aston Academy
location: Sheffield, Yorkshire and the Humber, S26 4SF
region: Yorkshire - South
salary: £23,199.00 - £23,315.00 Annually (Actual) Band D Points 6 - 7. Based on full time salary of £26,340 - £26,472 - pay award pending. (plus an additional 1 week of pay if the appointee has 5 years or more continuous service with the Local Authority)
closing_date: 2027-01-11T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/send-administrator-aa7fd2ca-797a-49b8-881c-a28b286209de
hub_fingerprint: 2507d8e1f75f552905b5a782d8ac84b5e66b654daeae19fbc4b80d5fc7d1e41c
---

---
action:
POSS | Teaching Vacancies | Yorkshire - South | Sheffield, Yorkshire and the Humber, S5 8GN | Grade 3, SCP 5 to 6 (£26,428 to £26,846) | Admin Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: admin-officer-meynell-nursery-primary-school-sheffield-south-yorkshire
title: Admin Officer
employer: Meynell Nursery & Primary School
location: Sheffield, Yorkshire and the Humber, S5 8GN
region: Yorkshire - South
salary: Grade 3, SCP 5 to 6 (£26,428 to £26,846)
closing_date: 2027-01-03T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/admin-officer-meynell-nursery-primary-school-sheffield-south-yorkshire
hub_fingerprint: 6fdbaeff145294f3cda511b6c46c294af905edb407478e55a8bbe9929f44035e
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Batley, WF17 0BJ | £14,749.00 Annually (Actual) Grade 7 | Governance Professional (X2 - Job Share)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: governance-professional-x2-job-share
title: Governance Professional (X2 - Job Share)
employer: Batley Multi Academy Trust
location: Batley, WF17 0BJ
region: Yorkshire - West
salary: £14,749.00 Annually (Actual) Grade 7
closing_date: 2027-01-11T09:00:00+00:00
reason: Borderline school administration title: governance professional
source_url: https://teaching-vacancies.service.gov.uk/jobs/governance-professional-x2-job-share
hub_fingerprint: fcc938989fdec0e21d2d6d5ce84fad13bfd074affa455aba75de288f991416a0
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Bradford, Yorkshire and the Humber, BD4 0LS | £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 12 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £23,156.51. | SEN Support Officer (SENSO) (8082)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: sen-support-officer-senso-8082
title: SEN Support Officer (SENSO) (8082)
employer: Ryecroft Primary Academy
location: Bradford, Yorkshire and the Humber, BD4 0LS
region: Yorkshire - West
salary: £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 12 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £23,156.51.
closing_date: 2027-01-01T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/sen-support-officer-senso-8082
hub_fingerprint: 839bdbe3cdbfb32dbcaed6af043e04edccddc3a88759aaaa345019731b82321c
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Brighouse, Yorkshire and the Humber, HD6 3JT | £27,274.00 - £29,071.00 Annually (FTE) NJC Scale Points 7 – 11: £27,274- £29,071 per annum (FTE). The actual salary will be £18,853 - £20,095 per annum based on working 35 hours, term time only. | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-field-lane-primary-school
title: Finance Assistant
employer: Field Lane Primary School
location: Brighouse, Yorkshire and the Humber, HD6 3JT
region: Yorkshire - West
salary: £27,274.00 - £29,071.00 Annually (FTE) NJC Scale Points 7 – 11: £27,274- £29,071 per annum (FTE). The actual salary will be £18,853 - £20,095 per annum based on working 35 hours, term time only.
closing_date: 2027-01-10T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-field-lane-primary-school
hub_fingerprint: b642b14ad465d50f88aa0315701e02f7a2f0882a2dcd6a8fb325e80556684038
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Dewsbury, Yorkshire and the Humber, WF12 0HE | £20,222.00 - £20,543.00 Annually (Actual) Band C SCP 5-6 | Admin Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: admin-assistant-thornhill-community-academy-a-share-academy-dewsbury
title: Admin Assistant
employer: Thornhill Community Academy, A Share Academy
location: Dewsbury, Yorkshire and the Humber, WF12 0HE
region: Yorkshire - West
salary: £20,222.00 - £20,543.00 Annually (Actual) Band C SCP 5-6
closing_date: 2027-01-06T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/admin-assistant-thornhill-community-academy-a-share-academy-dewsbury
hub_fingerprint: c62cc6dde76222232de5875c3a3df61c52cbf5eae94274b2c106ac89b27f5917
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Elland, HX5 0RY | £27,269.00 Annually (Actual) Scale 5, Point 12 (£29,542 FTE) | Operations Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: operations-administrator-great-heights-academy-trust
title: Operations Administrator
employer: Great Heights Academy Trust
location: Elland, HX5 0RY
region: Yorkshire - West
salary: £27,269.00 Annually (Actual) Scale 5, Point 12 (£29,542 FTE)
closing_date: 2027-01-05T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/operations-administrator-great-heights-academy-trust
hub_fingerprint: bff058933e0c9883ed4e10a30cb2f29500cf4369b99ccae49fbd1e0307f5edf2
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Halifax, Yorkshire and the Humber, HX2 0BA | £24,231.00 - £25,828.00 Annually (Actual) Scale 4, SCP 7-11 (FTE £27,274 - £29,071), Term Time Plus 10 Days, 37 Hours Per Week | Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrator-e6314fd5-3a3c-4a98-97b2-f253750e23e8
title: Administrator
employer: The Halifax Academy
location: Halifax, Yorkshire and the Humber, HX2 0BA
region: Yorkshire - West
salary: £24,231.00 - £25,828.00 Annually (Actual) Scale 4, SCP 7-11 (FTE £27,274 - £29,071), Term Time Plus 10 Days, 37 Hours Per Week
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrator-e6314fd5-3a3c-4a98-97b2-f253750e23e8
hub_fingerprint: c92ea3ff4a6ce40880fd716b8620a991715d37dffab65b692bb73d50358c0d49
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Halifax, Yorkshire and the Humber, HX2 0BA | £23,479.00 - £23,852.00 Annually (FTE) | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-the-halifax-academy
title: Receptionist
employer: The Halifax Academy
location: Halifax, Yorkshire and the Humber, HX2 0BA
region: Yorkshire - West
salary: £23,479.00 - £23,852.00 Annually (FTE)
closing_date: 2027-01-05T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-the-halifax-academy
hub_fingerprint: aabf7b917d505addcada23a13f55cf08d0c613ffdd6a8756660e3a11aa8d4921
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Huddersfield, Yorkshire and the Humber, HD2 2JT | £25,583.00 - £25,989.00 Annually (FTE) Kirklees Grade 5 | Business Support Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: business-support-officer-730515fe-0008-4a73-995a-3143228a533f
title: Business Support Officer
employer: All Saints Catholic College
location: Huddersfield, Yorkshire and the Humber, HD2 2JT
region: Yorkshire - West
salary: £25,583.00 - £25,989.00 Annually (FTE) Kirklees Grade 5
closing_date: 2027-01-05T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/business-support-officer-730515fe-0008-4a73-995a-3143228a533f
hub_fingerprint: eff3ae9729f994142f920e40828f30ca4eca02c25fca365822ab8f1916fea968
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Leeds, Yorkshire and the Humber, LS10 4HU | £20,839.00 - £21,842.00 Annually (Actual) A3-B1, SCP 3-6 (£25,614 - £26,846 per annum FTE) | Administrative Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrative-assistant-middleton-primary-school
title: Administrative Assistant
employer: Middleton Primary School
location: Leeds, Yorkshire and the Humber, LS10 4HU
region: Yorkshire - West
salary: £20,839.00 - £21,842.00 Annually (Actual) A3-B1, SCP 3-6 (£25,614 - £26,846 per annum FTE)
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrative-assistant-middleton-primary-school
hub_fingerprint: e4ec6f47f5da016819653d016666e00183ff0ee45fc82725c742ad939cd7c4d6
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Leeds, Yorkshire and the Humber, LS27 0LZ | B1 (SCP4-6) £26,016 - £26,846 Actual Salary: £22,376 - £23,090 | Administrative Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrative-assistant-bruntcliffe-academy
title: Administrative Assistant
employer: Bruntcliffe Academy
location: Leeds, Yorkshire and the Humber, LS27 0LZ
region: Yorkshire - West
salary: B1 (SCP4-6) £26,016 - £26,846 Actual Salary: £22,376 - £23,090
closing_date: 2027-12-18T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrative-assistant-bruntcliffe-academy
hub_fingerprint: 85782d2cdabdc99da2eab8a6861f58a3cea630c64e9caaae858edc91839fd4d9
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Leeds, Yorkshire and the Humber, LS6 2LG | £22,951.00 - £23,684.00 Annually (Actual) 37 hours per week, term time only plus 10 days | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-leeds-city-academy
title: Receptionist
employer: Leeds City Academy
location: Leeds, Yorkshire and the Humber, LS6 2LG
region: Yorkshire - West
salary: £22,951.00 - £23,684.00 Annually (Actual) 37 hours per week, term time only plus 10 days
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-leeds-city-academy
hub_fingerprint: 98cdfcc03b6245bc1d357b83410d03942174a0a38e94fa09bcd5b526cc9ec2ba
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Leeds, Yorkshire and the Humber, LS9 0JY | £13,475.00 - £14,618.00 Annually (Actual) Band C1. SCP 12 - 17 FTE: £29,542 - £32,046 per annum | Finance Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-administrator-meadowfield-primary-school
title: Finance Administrator
employer: Meadowfield Primary School
location: Leeds, Yorkshire and the Humber, LS9 0JY
region: Yorkshire - West
salary: £13,475.00 - £14,618.00 Annually (Actual) Band C1. SCP 12 - 17 FTE: £29,542 - £32,046 per annum
closing_date: 2027-01-06T09:00:00+00:00
reason: Part-time finance requires actual earnings/hours and qualification checks
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-administrator-meadowfield-primary-school
hub_fingerprint: 891368aa366c8c139bada12bcc6de979124349310208535a846bb260249723d7
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Wakefield, Yorkshire and the Humber, WF1 2DH | £28,316 to £29,754 | Receptionist
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: receptionist-heart-of-yorkshire-education-group
title: Receptionist
employer: Heart of Yorkshire Education Group
location: Wakefield, Yorkshire and the Humber, WF1 2DH
region: Yorkshire - West
salary: £28,316 to £29,754
closing_date: 2027-01-08T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/receptionist-heart-of-yorkshire-education-group
hub_fingerprint: 33de571d5c66256f88e61a697a91930dacd0a3105a74ed82e8685aa61c5b7f7d
---

## NHS Jobs — 0 to review

_No new or changed human decisions required._
