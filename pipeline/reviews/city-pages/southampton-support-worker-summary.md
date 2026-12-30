# Southampton support worker jobs city-page review

- Parent regional page: `app/hampshire/support-worker.json`
- Live route: `/southampton/support-worker`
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
- automatic review: 2
- automatic exclude: 0
- effective include: 2
- effective review: 2
- effective exclude: 0

## INCLUDE (2)

---
action: 
decision: include
automatic_decision: include
title: Female Support Worker
company: Cygnet - Agency - Permanent
location: Southampton
source: JobG8
job_id: jobg8-2751629
reason: Approved Southampton catchment.
---

---
action: 
decision: include
automatic_decision: include
title: Support Worker (Days)
company: Cygnet - Agency - Permanent
location: Southampton
source: JobG8
job_id: jobg8-2750414
reason: Approved Southampton catchment.
---

## REVIEW (2)

---
action: 
decision: review
automatic_decision: review
title: Care Assistant
company: Caring Homes Group - Agency - Permanent
location: Waterlooville
source: JobG8
job_id: jobg8-2658228
reason: No approved Southampton catchment rule matched; local review required.
---

---
action: 
decision: review
automatic_decision: review
title: Healthcare Assistant
company: Avon Search & Selection Ltd - Agency - Permanent
location: Waterlooville
source: JobG8
job_id: jobg8-2736664
reason: No approved Southampton catchment rule matched; local review required.
---

## EXCLUDE (0)
