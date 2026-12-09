# VONNE ETL proof-of-concept review

review_date: 2026-12-09
review_fingerprint: 184c67eea060d7b90e69029610f2ef274d464783879d20ea0e0b4ca045138752

This implementation is review-only. It has no approved-JSON or publishing mode.

Edit only the `action:` line in editable blocks:
- `action: select` promotes a POSS vacancy for discussion.
- `action: exclude` rejects a POSS vacancy or removes an HC vacancy.
- Actions are remembered while the same vacancy review facts remain unchanged; this review still does not publish anything.

Run generated: 2026-12-09T21:32:49+00:00
Listing input: https://www.vonne.org.uk/vonne-jobs
JobG8 comparison rows: 1035
Approved NEJobs comparison rows: 0

## Funnel
- VONNE listings read: 15
- Detail-page candidates: 2
- Detail pages fetched successfully: 2
- Detail failures/listing fallbacks: 0
- Obvious hard passes not detail-fetched: 13
- Tees Valley explicitly excluded: 0
- Outside or unmapped geography excluded: 3
- Generic/derived geography rows requiring review: 0
- Retained target candidates: 12

## Outcomes
- HC: 0
- POSS: 4
- HARD_PASS: 8
- Final selected after remembered/manual actions: 0
- Final POSS awaiting decision: 4
- Manually excluded: 0
## Detail diagnostics
- No unresolved detail-page failures.

## SELECTED

- None.

## POSS — choose SELECT or EXCLUDE

---
action:
POSS | North East - Tyneside, Wearside & Northumberland | Gateshead | £33,323 | Energy Team Leader
employer: Citizens Advice Gateshead
closing_date: 18 December 2026
geography: CONFIRMED — location: exact area
reason: annualised upper salary £33,323 exceeds North East review point £30,000
source: VONNE
tracking_key: vonne-173839
vacancy_fingerprint: cc820d9942fa6eb3356f50165f5cc79523d9a26d10be0f46cdfecb8bc11c49df
source_job_id: 173839
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173839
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
POSS | North East - Tyneside, Wearside & Northumberland | Gateshead | £33,323 Per Annum | Team Leader
employer: Citizens Advice Gateshead
closing_date: 09 December 2026
geography: CONFIRMED — location: exact area
reason: annualised upper salary £33,323 exceeds North East review point £30,000
source: VONNE
tracking_key: vonne-173828
vacancy_fingerprint: af040e0398411c63c45fc06f4464690b22d2d0a08de6283bdd5186a538adae37
source_job_id: 173828
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173828
---
## EXCLUDED BY REVIEW

- None.

## HARD_PASS

- [Chief Executive](https://www.vonne.org.uk/vonne-jobs-details?cid=173826) — out-of-scope VONNE occupation.
- [Community Cohesion Manager (Premier League Programmes)](https://www.vonne.org.uk/vonne-jobs-details?cid=173833) — out-of-scope VONNE occupation.
- [Community Debt Adviser - Money Advice Team](https://www.vonne.org.uk/vonne-jobs-details?cid=173840) — insufficient service-admin evidence.
- [Head of Advice Services (Legal and Regulated)](https://www.vonne.org.uk/vonne-jobs-details?cid=173844) — out-of-scope VONNE occupation.
- [Head of Finance, Governance & Resources](https://www.vonne.org.uk/vonne-jobs-details?cid=173512) — out-of-scope VONNE occupation.
- [Inclusion Manager](https://www.vonne.org.uk/vonne-jobs-details?cid=173847) — out-of-scope VONNE occupation.
- [Individual Giving Manager](https://www.vonne.org.uk/vonne-jobs-details?cid=173850) — out-of-scope VONNE occupation.
- [MATERNITY COVER Children & Young People’s Outreach Counsellor/Play Therapist, Northumberland (Part-Time)](https://www.vonne.org.uk/vonne-jobs-details?cid=173851) — insufficient service-admin evidence.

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
