# JobG8 HR / Recruitment family discovery

Feed: **2026-12-04.xlsx**
Jobs in feed: **43,010**
Raw broad possible universe before exclusions/dedupe: **1,194**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **1,194**
Additional cross-reference content duplicates: **9**
Content-unique broad universe: **1,185**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £50,000 = OUT; exactly £50,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **132**
Provisional BORDERLINE: **242**
Provisional OUT (specialist/salary): **811**
Estimated genuine inventory before deep advert review: **~253** (working range **132–374**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO / SCALE CLEAR**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| OUT_SPECIALIST | 652 |
| BORDERLINE | 242 |
| OUT_SALARY | 159 |
| LIKELY_IN | 132 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| £30k–£40k | 358 |
| £25k–£30k | 322 |
| missing/unknown | 188 |
| >£50,000 OUT | 158 |
| £40k–£50,000 | 134 |
| <£25k | 25 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| HR / Recruitment | 1,063 |
| Administration | 33 |
| Sales & Marketing | 30 |
| Accounting | 22 |
| Education | 9 |
| Healthcare & Medical | 7 |
| Banking & Financial Services | 4 |
| Community & Sport | 4 |
| Call Centre / CustomerService | 3 |
| I.T. & Communications | 2 |
| Transport & Logistics | 2 |
| Government & Defence | 2 |
| Legal | 2 |
| Real Estate & Property | 2 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **1,002**.
Content-unique candidates outside it or unresolved: **183**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| London | 181 | YES |
| Other / Unknown | 163 | NO |
| Hampshire | 44 | YES |
| Greater Manchester - Manchester & Salford | 39 | YES |
| Yorkshire - West | 37 | YES |
| Devon | 37 | YES |
| West Midlands - Birmingham & Solihull | 35 | YES |
| Surrey | 35 | YES |
| Hertfordshire | 34 | YES |
| Bristol & Bath | 34 | YES |
| Leicestershire | 31 | YES |
| Staffordshire | 28 | YES |
| Essex | 27 | YES |
| Kent | 25 | YES |
| Nottinghamshire | 23 | YES |
| Northamptonshire | 22 | YES |
| West Midlands - Coventry & Warwickshire | 22 | YES |
| Berkshire | 21 | YES |
| Sussex | 21 | YES |
| Gloucestershire | 17 | YES |
| Derbyshire | 16 | YES |
| Norfolk | 14 | YES |
| West Midlands - Black Country | 14 | YES |
| Buckinghamshire | 14 | YES |
| West Midlands | 14 | NO |
| North East | 14 | YES |
| Suffolk | 13 | YES |
| Oxfordshire | 13 | YES |
| Merseyside - Liverpool | 13 | YES |
| Scotland West - Glasgow | 12 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
