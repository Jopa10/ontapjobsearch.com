# VONNE ETL proof-of-concept review

review_date: 2026-12-04
review_fingerprint: 08c2ee2a71f48c6497c8fa3422336e9f9eb7615f77da528d145ab2587063bd93

This implementation is review-only. It has no approved-JSON or publishing mode.

Edit only the `action:` line in editable blocks:
- `action: select` promotes a POSS vacancy for discussion.
- `action: exclude` rejects a POSS vacancy or removes an HC vacancy.
- Actions are remembered while the same vacancy review facts remain unchanged; this review still does not publish anything.

Run generated: 2026-12-04T15:14:25+00:00
Listing input: https://www.vonne.org.uk/vonne-jobs
JobG8 comparison rows: 1067
Approved NEJobs comparison rows: 0

## Funnel
- VONNE listings read: 15
- Detail-page candidates: 2
- Detail pages fetched successfully: 2
- Detail failures/listing fallbacks: 0
- Obvious hard passes not detail-fetched: 13
- Tees Valley explicitly excluded: 2
- Outside or unmapped geography excluded: 4
- Generic/derived geography rows requiring review: 2
- Retained target candidates: 9

## Outcomes
- HC: 0
- POSS: 3
- HARD_PASS: 6
- Final selected after remembered/manual actions: 0
- Final POSS awaiting decision: 3
- Manually excluded: 0
## Detail diagnostics
- No unresolved detail-page failures.

## SELECTED

- None.

## POSS — choose SELECT or EXCLUDE

---
action:
POSS | North East | Regionwide | £30,150 Per Annum | HR Administrator
employer: Handcrafted
closing_date: Wednesday, December 9, 2026 - 17:00
geography: GENERIC_REVIEW — generic VONNE location requires manual North East check
reason: possible cross-source duplicate requires review
source: VONNE
tracking_key: vonne-173816
vacancy_fingerprint: 5f82338fd74308d405602761c9c9cdb0095869aa2a9d39c874e63e2556c562d4
source_job_id: 173816
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173816
---
---
action:
POSS | North East | Hybrid. Home based and quarterly at The Copthorne Hotel. | £3,000 Per Annum | Trust Administrator (Freelance)
employer: St Nicholas' Educational Trust
closing_date: Friday, January 8, 2027 - 09:00
geography: GENERIC_REVIEW — generic VONNE location requires manual North East check
reason: North East geography is generic or derived and requires review
source: VONNE
tracking_key: vonne-173824
vacancy_fingerprint: 5b2f2362891a67af7b5767bee69b3b6db79bd9975f2a27410f5f64da4c6a15e9
source_job_id: 173824
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173824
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
- [Dementia Support Worker (20hours)](https://www.vonne.org.uk/vonne-jobs-details?cid=172791) — out-of-scope VONNE occupation.
- [Head of Finance, Governance & Resources](https://www.vonne.org.uk/vonne-jobs-details?cid=173512) — out-of-scope VONNE occupation.
- [Mentor Advocacy](https://www.vonne.org.uk/vonne-jobs-details?cid=173802) — insufficient service-admin evidence.
- [Trainee Debt Adviser](https://www.vonne.org.uk/vonne-jobs-details?cid=173801) — insufficient service-admin evidence.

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
