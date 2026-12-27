# Independent-source holdout review — 27 December 2026

Checked a new stratified read-only Neon sample, 16 UK (four per database Core4 family) and 20 US (four per clinical family), seed holdout-20261227-v2 excluding all 117 previously sampled IDs. Labels were assigned by reviewing source descriptions before running the extractor, at vacancy/field level, not by copying its results. No second human reviewer. Source fields counted only when stated in the description; generic experience without a duration, general scheduling/shift descriptions without explicit arrangement, and generic institution mentions were outside this label scope. US generalized locum requirements were annotated as conditional evidence. Candidate facility names are mentions, never verified employers.

| Market | Field | Labelled | Initial true positive | Final true positive | Final false positive | Final missed |
|---|---|---:|---:|---:|---:|---:|
| UK | Qualification | 3 | 2 | 3 | 0 | 0 |
| UK | Experience duration | 2 | 2 | 2 | 0 | 0 |
| UK | Work arrangement | 8 | 2 | 2 | 0 | 6 |
| UK | Facility mention | 0 | 0 | 0 | 0 | 0 |
| US | Qualification | 16 | 12 | 12 | 0 | 4 |
| US | Experience duration | 7 | 2 | 2 | 0 | 5 |
| US | Work arrangement | 8 | 1 | 1 | 0 | 7 |
| US | Facility mention | 4 | 0 | 0 | 0 | 4 |

Final extraction: 22 of 48 labelled vacancy-field pairs (46% recall); 22/22 emitted fields corresponded to labelled fields, **not** proof of accurate individual extracted statements. Initially 21 fields matched; one true field in the graduate RN advert was only captured via an irrelevant fellowship benefit rather than the actual nursing education requirement. Corrected the training-benefit false positive, identified the stated education requirement, guarded mixed credential preference and conditional alternatives, and rejected a bare credential heading; five additional synthetic tests pass (15 total). Re-running the same holdout after changes is a regression check, not a new independent estimate. Long paragraphs and conservative context gates miss evidence; these misses are acceptable for an isolated research pilot, not for a live candidate filter. A public schema, search filter, selection decision or eligibility judgement must not consume this pilot. JobPosting remains dependent on verified supplier fields. No raw advert corpus committed. No production dependencies, automated processing, database changes or commercial activation.

Decision: merge only the standalone, default-unused evidence research utility and test workflow. The accuracy/coverage gate for exposing extracted fields on either website remains closed. Future work: independently label a new sample at individual statement level and improve long-paragraph/schedule handling before live deployment. The source with an explicitly stated posting date is a lead for supplier verification, not a verified date.
