# JobG8 HR / Recruitment family discovery

Feed: **2026-12-03.xlsx**
Jobs in feed: **43,243**
Raw broad possible universe before exclusions/dedupe: **1,204**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **1,204**
Additional cross-reference content duplicates: **9**
Content-unique broad universe: **1,195**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £50,000 = OUT; exactly £50,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **139**
Provisional BORDERLINE: **242**
Provisional OUT (specialist/salary): **814**
Estimated genuine inventory before deep advert review: **~260** (working range **139–381**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO / SCALE CLEAR**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| OUT_SPECIALIST | 659 |
| BORDERLINE | 242 |
| OUT_SALARY | 155 |
| LIKELY_IN | 139 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| £30k–£40k | 361 |
| £25k–£30k | 327 |
| missing/unknown | 190 |
| >£50,000 OUT | 153 |
| £40k–£50,000 | 136 |
| <£25k | 28 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| HR / Recruitment | 1,071 |
| Administration | 35 |
| Sales & Marketing | 29 |
| Accounting | 23 |
| Education | 9 |
| Healthcare & Medical | 6 |
| Banking & Financial Services | 4 |
| Community & Sport | 4 |
| Call Centre / CustomerService | 3 |
| Real Estate & Property | 3 |
| Government & Defence | 2 |
| I.T. & Communications | 2 |
| Transport & Logistics | 2 |
| Legal | 2 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **1,013**.
Content-unique candidates outside it or unresolved: **182**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| London | 188 | YES |
| Other / Unknown | 164 | NO |
| Hampshire | 42 | YES |
| Greater Manchester - Manchester & Salford | 41 | YES |
| Surrey | 39 | YES |
| Bristol & Bath | 37 | YES |
| Hertfordshire | 36 | YES |
| West Midlands - Birmingham & Solihull | 36 | YES |
| Devon | 36 | YES |
| Yorkshire - West | 35 | YES |
| Leicestershire | 30 | YES |
| Essex | 26 | YES |
| Berkshire | 25 | YES |
| Staffordshire | 25 | YES |
| Kent | 24 | YES |
| Nottinghamshire | 23 | YES |
| West Midlands - Coventry & Warwickshire | 22 | YES |
| Sussex | 21 | YES |
| Northamptonshire | 21 | YES |
| Derbyshire | 19 | YES |
| North East | 18 | YES |
| Gloucestershire | 16 | YES |
| Suffolk | 14 | YES |
| West Midlands - Black Country | 14 | YES |
| West Midlands | 13 | NO |
| Norfolk | 13 | YES |
| Oxfordshire | 13 | YES |
| Buckinghamshire | 13 | YES |
| Scotland West - Glasgow | 12 | YES |
| Yorkshire - South | 11 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
