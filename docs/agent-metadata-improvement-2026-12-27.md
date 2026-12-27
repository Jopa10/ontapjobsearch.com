# Evidence extraction improvement — 27 December 2026

Research-only, no production integration. Previous merged pilot identified 22 of 48 labelled vacancy-field combinations on the 36-advert holdout. Scope: qualification, explicit duration of experience, work arrangement, and named facility mention (not employer). Improved handling of long paragraphs by splitting bounded sentences/section cues; clinical experience durations/ranges with specialties and slash-separated alternatives; contract/schedule phrasing, including explicit conditional offers and tentative hours; named facility patterns. Preserve source excerpts, do not infer employer or datePosted. Reject boilerplate, company history, script/style content and conflation of qualifications with preferred experience.

## Method and results
Read-only Neon descriptions from both sites; no earlier IDs in either new sample, no overlap between them. All samples stratified by stored role family (UK Core4, US five clinical families). Labels assigned by reading source descriptions before running the comparison, at vacancy/field level by one reviewer; not individual-statement labels. The first new sample of 27 (UK12/US15) was used for a second development iteration after measuring initial improvements; do not count it or the original 36 as independent final validation. The final untouched sample of 18 (UK8/US10) was compared with the previous main version; one subsequent safety-only change to tentative and mixed statuses did not alter any field counts. No raw adverts committed. Not population estimates.

| Dataset | Market | Labelled | Previous found | Improved found | Improved false-positive fields |
|---|---|---:|---:|---:|---:|
| Original replay | UK | 13 | 7 | 13 | 0 |
| Original replay | US | 35 | 15 | 34 | 0 |
| First new development sample | UK | 13 | 5 | 13 | 0 |
| First new development sample | US | 26 | 16 | 26 | 0 |
| Final held-out sample | UK | 8 | 5 | 7 | 0 |
| Final held-out sample | US | 20 | 12 | 17 | 0 |

Original replay 22/48 (46%) to 47/48 (98%), recovering 25/26 (96%) original missing fields. First new sample: initial improved version had 27/39 versus previous 21/39; after second iteration 39/39, development only. Final holdout 17/28 (61%) to 24/28 (86%), recovering 7 of 11 (64%) originally missed on the unseen sample. Final field-level breakdown UK: qualification 2/2, experience 1/2, work arrangement 4/4, facility 0/0; US: qualification 8/8, experience 5/5, work arrangement 4/6, facility 0/1. Zero false-positive vacancy-field combinations on these labelled samples is not proof of statement accuracy. Some mixed clauses, role-specific credential alternatives, or facility mentions remain unsuitable for automated eligibility decisions. Missed examples: experience phrased as "working in marketing for at least five years", FT/PT abbreviations, a 40-hour schedule without explicit qualifier, and rehabilitation/nursing facility without recognised name pattern. Stay isolated until independent statement-level review and better coverage, and do not expose unverified employer or date.

23 synthetic regression tests pass. No changes to existing selection engine, schema, live vacancy pages, QA/public release, or commercial activation.
