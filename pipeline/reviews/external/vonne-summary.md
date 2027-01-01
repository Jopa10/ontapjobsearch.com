# VONNE ETL proof-of-concept review

review_date: 2027-01-01
review_fingerprint: 5306877df66db88228491c47c27d9a619855e1bcdea508ef3e1e8d24b87005b2

This implementation is review-only. It has no approved-JSON or publishing mode.

Edit only the `action:` line in editable blocks:
- `action: select` promotes a POSS vacancy for discussion.
- `action: exclude` rejects a POSS vacancy or removes an HC vacancy.
- Actions are remembered while the same vacancy review facts remain unchanged; this review still does not publish anything.

Run generated: 2027-01-01T15:16:35+00:00
Listing input: https://www.vonne.org.uk/vonne-jobs
JobG8 comparison rows: 1038
Approved NEJobs comparison rows: 0

## Funnel
- VONNE listings read: 15
- Detail-page candidates: 2
- Detail pages fetched successfully: 2
- Detail failures/listing fallbacks: 0
- Obvious hard passes not detail-fetched: 13
- Tees Valley explicitly excluded: 0
- Outside or unmapped geography excluded: 2
- Generic/derived geography rows requiring review: 2
- Retained target candidates: 13

## Outcomes
- HC: 1
- POSS: 4
- HARD_PASS: 8
- Final selected after remembered/manual actions: 1
- Final POSS awaiting decision: 4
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
POSS | North East - County Durham & Darlington/Hartlepool | Durham | £30,150 Pro Rata | Key Support Worker
employer: Hummingbird Key Support Worker
closing_date: 06 January 2027
geography: CONFIRMED — location: exact area
reason: possible cross-source duplicate requires review
source: VONNE
tracking_key: vonne-173879
vacancy_fingerprint: 4f9c410495f28b81a216c22f8a1b65892b81a0216983437aafc51be661a206b4
source_job_id: 173879
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173879
---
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
POSS | North East - Tyneside, Wearside & Northumberland | Tyne and Wear | £26,893 Per Annum | Student Activities Coordinator
employer: Northumbria Students Union
closing_date: Wednesday, January 13, 2027 - 17:00
geography: CONFIRMED — location: approved location fallback
reason: provisional transferable-office review
source: VONNE
tracking_key: vonne-173876
vacancy_fingerprint: 24e1d2e2e85bcf89b373f75f8ea3b7e5a5614008b89cdfd96d4d0a798bac4057
source_job_id: 173876
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173876
---
## EXCLUDED BY REVIEW

- None.

## HARD_PASS

- [Delivery / Collections Driver (Part Time)](https://www.vonne.org.uk/vonne-jobs-details?cid=173874) — out-of-scope VONNE occupation.
- [eBay Sales Assistant (Part Time)](https://www.vonne.org.uk/vonne-jobs-details?cid=173872) — insufficient service-admin evidence.
- [English Functional Skills Tutor (Maternity Cover)](https://www.vonne.org.uk/vonne-jobs-details?cid=173859) — insufficient service-admin evidence.
- [Independent Advocate](https://www.vonne.org.uk/vonne-jobs-details?cid=173863) — insufficient service-admin evidence.
- [Maths Functional Skills Tutor (Maternity Cover)](https://www.vonne.org.uk/vonne-jobs-details?cid=173858) — insufficient service-admin evidence.
- [Outreach Worker (Part Time)](https://www.vonne.org.uk/vonne-jobs-details?cid=173881) — out-of-scope VONNE occupation.
- [Senior Business and Finance manager](https://www.vonne.org.uk/vonne-jobs-details?cid=173882) — out-of-scope VONNE occupation.
- [Supervisor (South Shields) (Part Time)](https://www.vonne.org.uk/vonne-jobs-details?cid=173873) — insufficient service-admin evidence.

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
