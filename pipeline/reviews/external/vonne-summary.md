# VONNE ETL proof-of-concept review

review_date: 2026-11-30
review_fingerprint: 1f7136e469a65a117658946963bfa17723f7df49abd8c498cc6ce940c31a5aa9

This implementation is review-only. It has no approved-JSON or publishing mode.

Edit only the `action:` line in editable blocks:
- `action: select` promotes a POSS vacancy for discussion.
- `action: exclude` rejects a POSS vacancy or removes an HC vacancy.
- Actions are remembered while the same vacancy review facts remain unchanged; this review still does not publish anything.

Run generated: 2026-11-30T19:39:02+00:00
Listing input: https://www.vonne.org.uk/vonne-jobs
JobG8 comparison rows: 539
Approved NEJobs comparison rows: 0

## Funnel
- VONNE listings read: 15
- Detail-page candidates: 4
- Detail pages fetched successfully: 4
- Detail failures/listing fallbacks: 0
- Obvious hard passes not detail-fetched: 11
- Tees Valley explicitly excluded: 3
- Outside or unmapped geography excluded: 2
- Generic/derived geography rows requiring review: 2
- Retained target candidates: 10

## Outcomes
- HC: 0
- POSS: 5
- HARD_PASS: 5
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
POSS | North East - County Durham & Darlington/Hartlepool | County Durham | £28,000 to 30,000 Per Annum | Service Support Coordinator – Durham and Darlington Women’s Diversion Service
employer: One Small Thing
closing_date: Wednesday, December 16, 2026 - 12:00
geography: CONFIRMED — location: approved location fallback
reason: provisional transferable-office review
source: VONNE
tracking_key: vonne-173798
vacancy_fingerprint: 6ff203e830963988c1f705ee7ee1b5cfbb187fa7416f465a9351c7f1236599f2
source_job_id: 173798
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173798
---
---
action:
POSS | North East - Tyneside, Wearside & Northumberland | Northumberland | £25,878 to 34,240 Per Annum | Criminal Justice Recovery Coordinator
employer: Waythrough
closing_date: Thursday, December 10, 2026 - 00:00
geography: CONFIRMED — location: approved location fallback
reason: annualised upper salary £34,240 exceeds North East review point £30,000
source: VONNE
tracking_key: vonne-173799
vacancy_fingerprint: b28bf79e9ddb7f063026dea14181d075857a155467b3a1481a3b2fb8cceb2610
source_job_id: 173799
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173799
---
---
action:
POSS | North East - Tyneside, Wearside & Northumberland | Northumberland | £24,000 Per Annum | Strategic Network Lead
employer: Northumberland Youth Work Network (NYWN)
closing_date: 08 January 2027
geography: CONFIRMED — location: approved location fallback
reason: transferable title with specialist or borderline wording: lead
source: VONNE
tracking_key: vonne-173793
vacancy_fingerprint: 84f590da44e53115376d842e9f242c9e380b58a9b0cbc25612b621dae0e2b447
source_job_id: 173793
source_url: https://www.vonne.org.uk/vonne-jobs-details?cid=173793
---
## EXCLUDED BY REVIEW

- None.

## HARD_PASS

- [Dementia Support Worker (20hours)](https://www.vonne.org.uk/vonne-jobs-details?cid=172791) — out-of-scope VONNE occupation.
- [Mentor Advocacy](https://www.vonne.org.uk/vonne-jobs-details?cid=173802) — insufficient service-admin evidence.
- [Service Manager - Durham and Darlington Women’s Diversion Service](https://www.vonne.org.uk/vonne-jobs-details?cid=173787) — out-of-scope VONNE occupation.
- [Trainee Debt Adviser](https://www.vonne.org.uk/vonne-jobs-details?cid=173801) — insufficient service-admin evidence.
- [Women’s Support and Engagement Practitioner](https://www.vonne.org.uk/vonne-jobs-details?cid=173797) — out-of-scope VONNE occupation.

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
