# Southampton support worker jobs city-page review

- Parent regional page: `app/hampshire/support-worker.json`
- Live route: `/southampton/support-worker`
- Mode: `publish`
- Minimum live-job threshold: 6
- Effective included jobs: 1
- Threshold currently met: no

## How to review
Edit only the `action:` line inside a job block.
Use `action: exclude` to remove a current include, or `action: select` to include a review/exclude job.
Leave `action:` blank to accept the automatic decision. A blank review remains omitted from the live page.
Jobs are grouped include first, review second and exclude last, then alphabetically by title.
JobG8 identifiers are prefixed `jobg8-` in review files only; live job IDs are unchanged.

## Counts
- automatic include: 1
- automatic review: 4
- automatic exclude: 4
- effective include: 1
- effective review: 4
- effective exclude: 4

## INCLUDE (1)

---
action: 
decision: include
automatic_decision: include
title: Emergency Bed Support Worker
company: The Society of St James - Agency - Permanent
location: Southampton
source: JobG8
job_id: jobg8-2583364
reason: Approved Southampton catchment.
---

## REVIEW (4)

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

---
action: 
decision: review
automatic_decision: review
title: Healthcare Assistant
company: Connect2Hampshire - Agency - Temporary
location: Alton
source: JobG8
job_id: jobg8-23643_225948161
reason: Broad location; review before city inclusion.
---

---
action: 
decision: review
automatic_decision: review
title: Support Worker
company: Nurseplus UK Ltd - Agency - Temporary
location: Alton
source: JobG8
job_id: jobg8-23643_225943120
reason: No approved Southampton catchment rule matched; local review required.
---

## EXCLUDE (4)

---
action: 
decision: exclude
automatic_decision: exclude
title: ASD Support Worker
company: Academics - Agency - Permanent
location: Aldershot
source: JobG8
job_id: jobg8-2608530
reason: Separate employment market.
---

---
action: 
decision: exclude
automatic_decision: exclude
title: Support Worker
company: Red 5 People Ltd - Agency - Permanent
location: Portsmouth
source: JobG8
job_id: jobg8-2655889
reason: Separate employment market.
---

---
action: 
decision: exclude
automatic_decision: exclude
title: Support Worker - Full Time
company: Enham Trust - Agency - Permanent
location: Andover
source: JobG8
job_id: jobg8-23643_225943648
reason: Separate employment market.
---

---
action: 
decision: exclude
automatic_decision: exclude
title: Support Worker - Part Time Hours
company: Enham Trust - Agency - Permanent
location: Andover
source: JobG8
job_id: jobg8-23643_225943668
reason: Separate employment market.
---
