# JobG8 IT Support family discovery

Feed: **2026-12-03.xlsx**
Jobs in feed: **43,243**
Raw broad possible universe before exclusions/dedupe: **518**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **518**
Additional cross-reference content duplicates: **45**
Content-unique broad universe: **473**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £50,000 = OUT; exactly £50,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **254**
Provisional BORDERLINE: **121**
Provisional OUT (specialist/salary): **98**
Estimated genuine inventory before deep advert review: **~314** (working range **254–375**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO / SCALE CLEAR**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| LIKELY_IN | 254 |
| BORDERLINE | 121 |
| OUT_SALARY | 76 |
| OUT_SPECIALIST | 22 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| £30k–£40k | 124 |
| £25k–£30k | 86 |
| <£25k | 76 |
| >£50,000 OUT | 74 |
| missing/unknown | 74 |
| £40k–£50,000 | 39 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| I.T. & Communications | 426 |
| Administration | 15 |
| Call Centre / CustomerService | 8 |
| Government & Defence | 5 |
| Accounting | 4 |
| Real Estate & Property | 4 |
| Transport & Logistics | 3 |
| Education | 2 |
| Banking & Financial Services | 2 |
| Sales & Marketing | 2 |
| Healthcare & Medical | 1 |
| Community & Sport | 1 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **432**.
Content-unique candidates outside it or unresolved: **41**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| London | 67 | YES |
| Other / Unknown | 36 | NO |
| Yorkshire - South | 22 | YES |
| Hampshire | 20 | YES |
| Berkshire | 17 | YES |
| Kent | 16 | YES |
| Staffordshire | 14 | YES |
| Greater Manchester - Manchester & Salford | 14 | YES |
| West Midlands - Birmingham & Solihull | 13 | YES |
| Surrey | 11 | YES |
| Cambridgeshire | 11 | YES |
| West Midlands - Coventry & Warwickshire | 11 | YES |
| Bristol & Bath | 10 | YES |
| North East | 10 | YES |
| Northamptonshire | 10 | YES |
| Nottinghamshire | 10 | YES |
| Essex | 9 | YES |
| Buckinghamshire | 9 | YES |
| Leicestershire | 8 | YES |
| Yorkshire - East | 7 | YES |
| Dorset | 7 | YES |
| Yorkshire - North | 7 | YES |
| Sussex | 7 | YES |
| Devon | 7 | YES |
| Norfolk | 6 | YES |
| Yorkshire - West | 6 | YES |
| Worcestershire | 6 | YES |
| North Scotland | 5 | YES |
| Hertfordshire | 5 | YES |
| Suffolk | 5 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
