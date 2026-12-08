# VONNE ETL proof-of-concept review

review_date: 2026-12-08
review_fingerprint: 53076542c6ea9959161f52802ec683e6cf739473ecb7956928cb22c60c7a8a50

This implementation is review-only. It has no approved-JSON or publishing mode.

Edit only the `action:` line in editable blocks:
- `action: select` promotes a POSS vacancy for discussion.
- `action: exclude` rejects a POSS vacancy or removes an HC vacancy.
- Actions are remembered while the same vacancy review facts remain unchanged; this review still does not publish anything.

Run generated: 2026-12-08T18:57:38+00:00
Listing input: https://www.vonne.org.uk/vonne-jobs
JobG8 comparison rows: 1055
Approved NEJobs comparison rows: 0

## Funnel
- VONNE listings read: 15
- Detail-page candidates: 2
- Detail pages fetched successfully: 2
- Detail failures/listing fallbacks: 0
- Obvious hard passes not detail-fetched: 13
- Tees Valley explicitly excluded: 2
- Outside or unmapped geography excluded: 4
- Generic/derived geography rows requiring review: 1
- Retained target candidates: 9

## Outcomes
- HC: 0
- POSS: 5
- HARD_PASS: 4
- Final selected after remembered/manual actions: 0
- Final POSS awaiting decision: 5
- Manually excluded: 0
## Detail diagnostics
- No unresolved detail-page failures.

## SELECTED

- None.

## POSS — choose SELECT or EXCLUDE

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
POSS | North East - Tyneside, Wearside & Northumberland | Gateshead | £ Per Annum | Lead change. Shape services. Make a lasting difference.
employer: Head of Advice Services (Legal and Regulated)
closing_date: 08 January 2027
geography: CONFIRMED — location: exact area
reason: transferable title with specialist or borderline wording: lead
source: VONNE
tracking_key: vonne-173844
vacancy_fingerprint: 0fe444f9d7a267842055bcb4f5080000cd0647b4697bb33227978bc8da09bdc3
source_job_id: 173844
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173844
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
- [Head of Finance, Governance & Resources](https://www.vonne.org.uk/vonne-jobs-details?cid=173512) — out-of-scope VONNE occupation.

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
