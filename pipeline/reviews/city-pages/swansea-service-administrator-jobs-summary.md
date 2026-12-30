# Swansea admin and office jobs city-page review

- Parent regional page: `app/_city-pages/configured-slices/swansea-bay/service-administrator-jobs.json`
- Live route: `/swansea/service-administrator-jobs`
- Mode: `publish`
- Minimum live-job threshold: 4
- Effective included jobs: 3
- Threshold currently met: no

## How to review
Edit only the `action:` line inside a job block.
Use `action: exclude` to remove a current include, or `action: select` to include a review/exclude job.
Leave `action:` blank to accept the automatic decision. A blank review remains omitted from the live page.
Jobs are grouped include first, review second and exclude last, then alphabetically by title.
JobG8 identifiers are prefixed `jobg8-` in review files only; live job IDs are unchanged.

## Counts
- automatic include: 3
- automatic review: 1
- automatic exclude: 0
- effective include: 3
- effective review: 1
- effective exclude: 0

## INCLUDE (3)

---
action: 
decision: include
automatic_decision: include
title: Finance Officer
company: Hays Specialist Recruitment Limited - Agency - Permanent
location: Swansea
source: JobG8
job_id: jobg8-2741593
reason: Exact approved Swansea workplace.
---

---
action: 
decision: include
automatic_decision: include
title: Financial Administrator
company: Pertemps Cardiff - Agency - Permanent
location: Swansea
source: JobG8
job_id: jobg8-2698258
reason: Exact approved Swansea workplace.
---

---
action: 
decision: include
automatic_decision: include
title: Part-Time Finance Officer
company: Môrwell Talent Solutions - Agency - Permanent
location: Swansea
source: JobG8
job_id: jobg8-2750461
reason: Exact approved Swansea workplace.
---

## REVIEW (1)

---
action: 
decision: review
automatic_decision: review
title: Office Manager
company: Robert Half - Agency - Permanent
location: Bridgend
source: JobG8
job_id: jobg8-2737596
reason: No approved Swansea employment-market rule matched the stated location; local geographic review is required.
---

## EXCLUDE (0)
