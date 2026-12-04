# JobG8 IT Support family discovery

Feed: **2026-12-04.xlsx**
Jobs in feed: **43,010**
Raw broad possible universe before exclusions/dedupe: **519**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **519**
Additional cross-reference content duplicates: **48**
Content-unique broad universe: **471**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £50,000 = OUT; exactly £50,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **258**
Provisional BORDERLINE: **121**
Provisional OUT (specialist/salary): **92**
Estimated genuine inventory before deep advert review: **~318** (working range **258–379**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO / SCALE CLEAR**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| LIKELY_IN | 258 |
| BORDERLINE | 121 |
| OUT_SALARY | 72 |
| OUT_SPECIALIST | 20 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| £30k–£40k | 124 |
| £25k–£30k | 86 |
| missing/unknown | 78 |
| <£25k | 76 |
| >£50,000 OUT | 70 |
| £40k–£50,000 | 37 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| I.T. & Communications | 428 |
| Administration | 15 |
| Call Centre / CustomerService | 5 |
| Government & Defence | 5 |
| Accounting | 4 |
| Real Estate & Property | 4 |
| Transport & Logistics | 3 |
| Education | 2 |
| Sales & Marketing | 2 |
| Healthcare & Medical | 1 |
| Community & Sport | 1 |
| Banking & Financial Services | 1 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **431**.
Content-unique candidates outside it or unresolved: **40**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| London | 65 | YES |
| Other / Unknown | 35 | NO |
| Yorkshire - South | 21 | YES |
| Berkshire | 20 | YES |
| Hampshire | 19 | YES |
| Kent | 15 | YES |
| Staffordshire | 14 | YES |
| Greater Manchester - Manchester & Salford | 14 | YES |
| West Midlands - Birmingham & Solihull | 14 | YES |
| West Midlands - Coventry & Warwickshire | 12 | YES |
| Northamptonshire | 11 | YES |
| Nottinghamshire | 11 | YES |
| Cambridgeshire | 10 | YES |
| North East | 10 | YES |
| Surrey | 10 | YES |
| Bristol & Bath | 10 | YES |
| Buckinghamshire | 10 | YES |
| Essex | 8 | YES |
| Yorkshire - North | 8 | YES |
| Devon | 8 | YES |
| Leicestershire | 8 | YES |
| Dorset | 7 | YES |
| Norfolk | 6 | YES |
| Sussex | 6 | YES |
| Yorkshire - West | 6 | YES |
| Scotland West - Glasgow | 6 | YES |
| Yorkshire - East | 6 | YES |
| Worcestershire | 6 | YES |
| North Scotland | 5 | YES |
| Hertfordshire | 5 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
