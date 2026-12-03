# JobG8 Accounts & Finance Operations family discovery

Feed: **2026-12-03.xlsx**
Jobs in feed: **43,243**
Raw broad possible universe before exclusions/dedupe: **4,416**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **4,416**
Additional cross-reference content duplicates: **190**
Content-unique broad universe: **4,226**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £45,000 = OUT; exactly £45,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **1,185**
Provisional BORDERLINE: **0**
Provisional OUT (specialist/salary): **3,041**
Estimated genuine inventory before deep advert review: **~1,185** (working range **1,185–1,185**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO / SCALE CLEAR**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| OUT_SPECIALIST | 1,522 |
| OUT_SALARY | 1,357 |
| LIKELY_IN | 1,185 |
| OUT_BOUNDARY | 162 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| missing/unknown | 1,452 |
| >£45,000 OUT | 1,354 |
| £30k–£40k | 801 |
| £25k–£30k | 456 |
| £40k–£45,000 | 128 |
| <£25k | 35 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| Accounting | 3,155 |
| Sales & Marketing | 469 |
| Banking & Financial Services | 290 |
| Insurance & Superannuation | 131 |
| Administration | 57 |
| HR / Recruitment | 35 |
| Legal | 27 |
| I.T. & Communications | 26 |
| Call Centre / CustomerService | 12 |
| Transport & Logistics | 8 |
| Healthcare & Medical | 4 |
| Real Estate & Property | 4 |
| Education | 3 |
| Advert / Media / Entertainment | 2 |
| Community & Sport | 2 |
| Government & Defence | 1 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **3,921**.
Content-unique candidates outside it or unresolved: **305**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| London | 665 | YES |
| Other / Unknown | 238 | NO |
| Yorkshire - West | 201 | YES |
| Greater Manchester - Manchester & Salford | 187 | YES |
| West Midlands - Birmingham & Solihull | 147 | YES |
| Surrey | 139 | YES |
| Kent | 126 | YES |
| Hampshire | 118 | YES |
| Sussex | 107 | YES |
| Hertfordshire | 104 | YES |
| Berkshire | 98 | YES |
| Nottinghamshire | 94 | YES |
| West Midlands - Coventry & Warwickshire | 92 | YES |
| Essex | 85 | YES |
| Leicestershire | 84 | YES |
| Oxfordshire | 81 | YES |
| Cambridgeshire | 70 | YES |
| Suffolk | 70 | YES |
| North East | 69 | YES |
| Buckinghamshire | 67 | YES |
| Bristol & Bath | 66 | YES |
| Northamptonshire | 64 | YES |
| Norfolk | 61 | YES |
| Gloucestershire | 61 | YES |
| Yorkshire - South | 60 | YES |
| West Midlands - Black Country | 55 | YES |
| Bedfordshire | 54 | YES |
| Cheshire - Warrington & Halton | 52 | YES |
| Devon | 51 | YES |
| Scotland West - Glasgow | 48 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
