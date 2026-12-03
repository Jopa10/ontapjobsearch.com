# JobG8 Warehouse & Logistics Operations family discovery

Feed: **2026-12-03.xlsx**
Jobs in feed: **43,243**
Raw broad possible universe before exclusions/dedupe: **1,607**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **1,607**
Additional cross-reference content duplicates: **10**
Content-unique broad universe: **1,597**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £45,000 = OUT; exactly £45,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **186**
Provisional BORDERLINE: **257**
Provisional OUT (specialist/salary): **1,154**
Estimated genuine inventory before deep advert review: **~314** (working range **186–443**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO / SCALE CLEAR**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| OUT_SPECIALIST | 935 |
| BORDERLINE | 257 |
| OUT_SALARY | 219 |
| LIKELY_IN | 186 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| £25k–£30k | 605 |
| £30k–£40k | 383 |
| >£45,000 OUT | 215 |
| <£25k | 190 |
| missing/unknown | 163 |
| £40k–£45,000 | 41 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| Transport & Logistics | 1,442 |
| Administration | 61 |
| Sales & Marketing | 47 |
| I.T. & Communications | 10 |
| Accounting | 8 |
| Call Centre / CustomerService | 7 |
| Healthcare & Medical | 5 |
| Real Estate & Property | 4 |
| Government & Defence | 3 |
| Advert / Media / Entertainment | 3 |
| HR / Recruitment | 3 |
| Legal | 2 |
| Banking & Financial Services | 2 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **1,355**.
Content-unique candidates outside it or unresolved: **242**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| Other / Unknown | 212 | NO |
| London | 113 | YES |
| West Midlands - Coventry & Warwickshire | 79 | YES |
| Northamptonshire | 77 | YES |
| Leicestershire | 67 | YES |
| Essex | 61 | YES |
| Staffordshire | 52 | YES |
| Suffolk | 51 | YES |
| Hampshire | 50 | YES |
| Greater Manchester - Manchester & Salford | 46 | YES |
| Kent | 43 | YES |
| Berkshire | 40 | YES |
| Oxfordshire | 39 | YES |
| Hertfordshire | 38 | YES |
| North East | 33 | YES |
| Sussex | 32 | YES |
| Yorkshire - West | 32 | YES |
| Surrey | 30 | YES |
| Bedfordshire | 27 | YES |
| Buckinghamshire | 26 | YES |
| Nottinghamshire | 26 | YES |
| Gloucestershire | 26 | YES |
| West Midlands - Birmingham & Solihull | 26 | YES |
| West Midlands | 25 | NO |
| Derbyshire | 21 | YES |
| Worcestershire | 20 | YES |
| Dorset | 19 | YES |
| Yorkshire - South | 19 | YES |
| Cheshire - Warrington & Halton | 17 | YES |
| Somerset | 15 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
