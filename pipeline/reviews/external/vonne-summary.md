# VONNE ETL proof-of-concept review

review_date: 2026-12-19
review_fingerprint: e9a02424d19afe534fdbed55457cd6b13dde108024c675029d930f851842d1e5

This implementation is review-only. It has no approved-JSON or publishing mode.

Edit only the `action:` line in editable blocks:
- `action: select` promotes a POSS vacancy for discussion.
- `action: exclude` rejects a POSS vacancy or removes an HC vacancy.
- Actions are remembered while the same vacancy review facts remain unchanged; this review still does not publish anything.

Run generated: 2026-12-19T12:39:45+00:00
Listing input: https://www.vonne.org.uk/vonne-jobs
JobG8 comparison rows: 761
Approved NEJobs comparison rows: 0

## Funnel
- VONNE listings read: 15
- Detail-page candidates: 4
- Detail pages fetched successfully: 4
- Detail failures/listing fallbacks: 0
- Obvious hard passes not detail-fetched: 11
- Tees Valley explicitly excluded: 0
- Outside or unmapped geography excluded: 2
- Generic/derived geography rows requiring review: 2
- Retained target candidates: 13

## Outcomes
- HC: 1
- POSS: 5
- HARD_PASS: 7
- Final selected after remembered/manual actions: 1
- Final POSS awaiting decision: 5
- Manually excluded: 0
## Detail diagnostics
- No unresolved detail-page failures.

## SELECTED

---
action:
SELECTED | North East - Tyneside, Wearside & Northumberland | Tyne and Wear | £27,476 Per Annum | Administrative Assistant
employer: Sunderland Counselling Service
closing_date: Sunday, January 10, 2027 - 11:59
geography: CONFIRMED — location: approved location fallback
reason: clear transferable title: administrative assistant
source: VONNE
tracking_key: vonne-173869
vacancy_fingerprint: 2a04681082a1a2f7b6ba47cd861dc2c8135debeef092ea2302746e5db3c79195
source_job_id: 173869
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173869
---
## POSS — choose SELECT or EXCLUDE

---
action:
POSS | North East - County Durham & Darlington/Hartlepool | Flexible | £ Per Annum | Macmillan Welfare Benefits Adviser
employer: Citizens Advice Darlington Redcar and Cleveland
closing_date: 15 January 2027
geography: DERIVED_REVIEW — employer-derived geography: area found in address: darlington
reason: North East geography is generic or derived and requires review
source: VONNE
tracking_key: vonne-173857
vacancy_fingerprint: 15954a7505bc78144a84e78d3f2212f3818b37ced3c6e4ae0ec79ffc3c418ec8
source_job_id: 173857
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173857
---
---
action:
POSS | North East - Tyneside, Wearside & Northumberland | Hybrid | £34,434 Pro Rata | ISVA (Independent Sexual Violence Advisor)
employer: Rape Crisis Tyneside and Northumberland
closing_date: 22 January 2027
geography: DERIVED_REVIEW — employer-derived geography: geography phrase: northumberland
reason: North East geography is generic or derived and requires review
source: VONNE
tracking_key: vonne-173870
vacancy_fingerprint: 8b3a7058210aaa07f9ad0a9fa457d0e4a384e7b7fe368282273df7f992392342
source_job_id: 173870
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173870
---
---
action:
POSS | North East - Tyneside, Wearside & Northumberland | Tyne and Wear | £29,199 Per Annum | Project Coordinator
employer: Citizens Advice Gateshead
closing_date: Monday, January 11, 2027 - 09:00
geography: CONFIRMED — location: approved location fallback
reason: provisional transferable-office review
source: VONNE
tracking_key: vonne-173841
vacancy_fingerprint: 09dda5001204e189a2287478e672c307e3bb1123bd90f3f402544a8af3db04d4
source_job_id: 173841
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173841
---
---
action:
POSS | North East - Tyneside, Wearside & Northumberland | Tyne and Wear | £27,000 to 28,000 Per Annum | SEN & Disability Coordinator
employer: Foundation of Light
closing_date: Monday, January 4, 2027 - 00:00
geography: CONFIRMED — location: approved location fallback
reason: provisional transferable-office review
source: VONNE
tracking_key: vonne-173846
vacancy_fingerprint: d7f4db96b9cc7e3dce2001e1dbecd8476a7f42d2e58b66eb8a8f7553d8def14a
source_job_id: 173846
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173846
---
---
action:
POSS | North East - Tyneside, Wearside & Northumberland | Northumberland | £30,000 to 32,000 Per Annum | Youth Programme Coordinator
employer: YMCA Northumberland
closing_date: Friday, January 22, 2027 - 17:00
geography: CONFIRMED — location: approved location fallback
reason: annualised upper salary £32,000 exceeds North East review point £30,000
source: VONNE
tracking_key: vonne-173853
vacancy_fingerprint: 1a35c7d9970fdb9b4576795a097515e000dc4526e9cc3abdcc60c2b9c6680076
source_job_id: 173853
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173853
---
## EXCLUDED BY REVIEW

- None.

## HARD_PASS

- [Children & Young People’s Outreach Counsellor/Play Therapist (Maternity Cover)](https://www.vonne.org.uk/vonne-jobs-details?cid=173851) — insufficient service-admin evidence.
- [English Functional Skills Tutor (Maternity Cover)](https://www.vonne.org.uk/vonne-jobs-details?cid=173859) — insufficient service-admin evidence.
- [Head of Advice Services (Legal and Regulated)](https://www.vonne.org.uk/vonne-jobs-details?cid=173844) — confirmed JobG8 duplicate.
- [Inclusion Manager](https://www.vonne.org.uk/vonne-jobs-details?cid=173847) — out-of-scope VONNE occupation.
- [Independent Advocate](https://www.vonne.org.uk/vonne-jobs-details?cid=173863) — insufficient service-admin evidence.
- [Individual Giving Manager](https://www.vonne.org.uk/vonne-jobs-details?cid=173850) — out-of-scope VONNE occupation.
- [Maths Functional Skills Tutor (Maternity Cover)](https://www.vonne.org.uk/vonne-jobs-details?cid=173858) — insufficient service-admin evidence.

## Safety boundary
- The script writes CSV and Markdown review outputs only.
- There is no command-line option or function that writes approved or live JSON.
- It does not change `pipeline/output-external`, `pipeline/output-admin-service`, `app`, or existing workflows.
- Only factual fields are retained; full VONNE role descriptions are not stored.
- Source attribution remains `VONNE`, with stable `vonne-<cid>` tracking keys and original source URLs.
- VONNE's website terms prohibit unauthorised reproduction; this POC is intentionally bounded and review-only.
- Generic `Hybrid`, `Home-based` and `Regionwide` locations are forced to POSS unless a target geography is confirmed.
- Tees Valley wording is explicitly excluded using Ontap's existing North East rules.
- Monday/Thursday operation is not scheduled in this POC; it can be aligned later if the review proves reliable.
