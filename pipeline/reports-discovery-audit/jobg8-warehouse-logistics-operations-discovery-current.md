# JobG8 Warehouse & Logistics Operations family discovery

Feed: **2026-12-04.xlsx**
Jobs in feed: **43,010**
Raw broad possible universe before exclusions/dedupe: **1,574**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **1,574**
Additional cross-reference content duplicates: **11**
Content-unique broad universe: **1,563**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £45,000 = OUT; exactly £45,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **182**
Provisional BORDERLINE: **249**
Provisional OUT (specialist/salary): **1,132**
Estimated genuine inventory before deep advert review: **~306** (working range **182–431**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO / SCALE CLEAR**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| OUT_SPECIALIST | 910 |
| BORDERLINE | 249 |
| OUT_SALARY | 222 |
| LIKELY_IN | 182 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| £25k–£30k | 584 |
| £30k–£40k | 375 |
| >£45,000 OUT | 218 |
| <£25k | 185 |
| missing/unknown | 162 |
| £40k–£45,000 | 39 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| Transport & Logistics | 1,418 |
| Administration | 57 |
| Sales & Marketing | 43 |
| I.T. & Communications | 10 |
| Accounting | 9 |
| Call Centre / CustomerService | 6 |
| Healthcare & Medical | 4 |
| Real Estate & Property | 4 |
| Government & Defence | 3 |
| Advert / Media / Entertainment | 3 |
| HR / Recruitment | 3 |
| Banking & Financial Services | 2 |
| Legal | 1 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **1,330**.
Content-unique candidates outside it or unresolved: **233**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| Other / Unknown | 205 | NO |
| London | 114 | YES |
| West Midlands - Coventry & Warwickshire | 82 | YES |
| Northamptonshire | 74 | YES |
| Leicestershire | 64 | YES |
| Essex | 55 | YES |
| Staffordshire | 53 | YES |
| Suffolk | 51 | YES |
| Hampshire | 46 | YES |
| Greater Manchester - Manchester & Salford | 45 | YES |
| Berkshire | 42 | YES |
| Kent | 42 | YES |
| Oxfordshire | 39 | YES |
| Hertfordshire | 36 | YES |
| Yorkshire - West | 34 | YES |
| North East | 32 | YES |
| Sussex | 30 | YES |
| Gloucestershire | 29 | YES |
| Surrey | 28 | YES |
| Bedfordshire | 27 | YES |
| Nottinghamshire | 26 | YES |
| Buckinghamshire | 25 | YES |
| West Midlands - Birmingham & Solihull | 25 | YES |
| West Midlands | 24 | NO |
| Derbyshire | 21 | YES |
| Yorkshire - South | 20 | YES |
| Worcestershire | 18 | YES |
| Cheshire - Warrington & Halton | 17 | YES |
| Somerset | 16 | YES |
| Dorset | 16 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
