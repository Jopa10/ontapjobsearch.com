# Liverpool marketing jobs city-page review

- Parent regional page: `app/_city-pages/configured-slices/merseyside-liverpool/marketing-jobs.json`
- Live route: `/liverpool/marketing-jobs`
- Mode: `publish`
- Minimum live-job threshold: 6
- Effective included jobs: 2
- Threshold currently met: no

## How to review
Edit only the `action:` line inside a job block.
Use `action: exclude` to remove a current include, or `action: select` to include a review/exclude job.
Leave `action:` blank to accept the automatic decision. A blank review remains omitted from the live page.
Jobs are grouped include first, review second and exclude last, then alphabetically by title.
JobG8 identifiers are prefixed `jobg8-` in review files only; live job IDs are unchanged.

## Counts
- automatic include: 2
- automatic review: 0
- automatic exclude: 1
- effective include: 2
- effective review: 0
- effective exclude: 1

## INCLUDE (2)

---
action: 
decision: include
automatic_decision: include
title: Engagement and Employment Coach
company: Transform Lives Company - Agency - Permanent
location: Liverpool
source: JobG8
job_id: jobg8-2673260
reason: Exact approved Liverpool workplace.
---

---
action: 
decision: include
automatic_decision: include
title: Senior PPC Executive
company: Aspire Recruitment
location: liverpool
source: WhatJobs
job_id: whatjobs-151476adeaab7e2dfae9037b93d08caf85a5116c98cb6fc630ea0d1ec76b1f53
reason: Exact approved Liverpool workplace.
---

## REVIEW (0)

## EXCLUDE (1)

---
action: 
decision: exclude
automatic_decision: exclude
title: Trainee Digital Marketing Manager No experience needed (Ref: 6901)
company: Qualify Nation Recruitment - Agency - Permanent
location: Merseyside
source: JobG8
job_id: jobg8-2705800
reason: Only an exact stated city locality is approved; no wider catchment or sibling-family supplements.
---
