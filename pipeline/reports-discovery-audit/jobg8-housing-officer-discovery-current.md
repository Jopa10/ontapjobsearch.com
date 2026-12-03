# JobG8 Housing Officer family discovery

Feed: **2026-12-03.xlsx**
Jobs in feed: **43,243**
Raw broad possible universe before exclusions/dedupe: **330**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **330**
Additional cross-reference content duplicates: **1**
Content-unique broad universe: **329**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £50,000 = OUT; exactly £50,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **57**
Provisional BORDERLINE: **117**
Provisional OUT (specialist/salary): **155**
Estimated genuine inventory before deep advert review: **~115** (working range **57–174**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO TO BOUNDARY SAMPLE / SCALE PLAUSIBLE**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| BORDERLINE | 117 |
| OUT_SALARY | 107 |
| LIKELY_IN | 57 |
| OUT_SPECIALIST | 48 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| >£50,000 OUT | 107 |
| £30k–£40k | 87 |
| £25k–£30k | 52 |
| £40k–£50,000 | 41 |
| missing/unknown | 29 |
| <£25k | 13 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| Real Estate & Property | 184 |
| Community & Sport | 47 |
| Healthcare & Medical | 35 |
| Legal | 23 |
| Call Centre / CustomerService | 13 |
| Banking & Financial Services | 11 |
| Administration | 9 |
| I.T. & Communications | 4 |
| Accounting | 2 |
| HR / Recruitment | 1 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **278**.
Content-unique candidates outside it or unresolved: **51**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| London | 59 | YES |
| Other / Unknown | 37 | NO |
| Greater Manchester - Manchester & Salford | 21 | YES |
| West Midlands - Coventry & Warwickshire | 10 | YES |
| Northamptonshire | 10 | YES |
| Essex | 9 | YES |
| Yorkshire - West | 9 | YES |
| West Midlands | 9 | NO |
| Hampshire | 9 | YES |
| North East | 8 | YES |
| Bedfordshire | 8 | YES |
| Kent | 7 | YES |
| Berkshire | 7 | YES |
| Oxfordshire | 7 | YES |
| Merseyside - Liverpool | 7 | YES |
| Suffolk | 6 | YES |
| Hertfordshire | 6 | YES |
| Greater Manchester - Wigan & Bolton | 6 | YES |
| Sussex | 6 | YES |
| West Midlands - Birmingham & Solihull | 6 | YES |
| Surrey | 6 | YES |
| Bristol & Bath | 4 | YES |
| Norfolk | 4 | YES |
| Somerset | 4 | YES |
| East Midlands | 4 | NO |
| Staffordshire | 4 | YES |
| Shropshire | 4 | YES |
| Buckinghamshire | 4 | YES |
| Scotland West - Glasgow | 4 | YES |
| Leicestershire | 3 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
