# Expanded vacancy description evidence pilot — 27 December 2026

Read-only Neon sample, deterministic MD5 ordering with seed validation-20261227. UK: 10 published preferred-supplier adverts from each of 4 stored role_family values (admin_service, finance_accounts, legal_assistant_paralegal, marketing); these are database classifications, not a guarantee of front-end taxonomy. US: 10 each of CRNA, physician, nurse practitioner, physician assistant, registered nurse from the latest accepted snapshot (37,006 total). All 90 have descriptions, unique IDs, no overlap with the earlier 27-advert pilot. This deliberately balanced sample is not representative of site-wide proportions.

| Evidence type | UK / 40 | US / 50 |
|---|---:|---:|
| Any extracted evidence | 19 | 37 |
| Qualification | 5 | 35 |
| Experience | 4 | 7 |
| Work arrangement | 11 | 1 |
| Facility mention only | 0 | 4 |

Fields overlap. Counts are per vacancy, not accuracy, conversion or recall. Reviewed positive evidence lines and corrected: generic Acute Care Hospital/Work Setting and Becker's Hospital Review are not facility identity; cost-covered certification, paid fellowship/training and bare headings are not qualifications; generic “most locum positions prefer…” is conditional, not mandatory. Initial US facility-mention count fell 9→4; qualification count 36→35. Actual examples after correction: UK AAT Level 3 desirable (alternative experience accepted), two years minimum private-client experience, hybrid three office days/two home. US explicit active state licence and ACLS/BLS requirements, conditional training/credential completion, named facility mentions such as Mercy Hospital Southeast and LewisGale Hospital Montgomery are only candidates, never employer identity. US descriptions only found one explicit work-pattern match; title/supplier fields should remain separate and authoritative rather than replacing them with text guesses. Experience phrases and credential lists still miss cases, and mixed requirements cannot be used as filters without item-level verification. Ten synthetic regression tests pass. No extraction in daily publication, scoring, ranking, JobPosting schema, or automated application decisions. No raw advert corpus committed. 
Next: label a separate blinded sample for precision and recall by field, including negatives; only then consider displaying verbatim attributable evidence, with required/preferred/conditional labels. No employer/date inference; obtain verified supplier fields.
