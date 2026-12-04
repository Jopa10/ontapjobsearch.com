# JobG8 Accounts & Finance Operations family discovery

Feed: **2026-12-04.xlsx**
Jobs in feed: **43,010**
Raw broad possible universe before exclusions/dedupe: **4,421**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **4,421**
Additional cross-reference content duplicates: **192**
Content-unique broad universe: **4,229**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £45,000 = OUT; exactly £45,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **1,194**
Provisional BORDERLINE: **0**
Provisional OUT (specialist/salary): **3,035**
Estimated genuine inventory before deep advert review: **~1,194** (working range **1,194–1,194**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO / SCALE CLEAR**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| OUT_SPECIALIST | 1,529 |
| OUT_SALARY | 1,344 |
| LIKELY_IN | 1,194 |
| OUT_BOUNDARY | 162 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| missing/unknown | 1,473 |
| >£45,000 OUT | 1,341 |
| £30k–£40k | 818 |
| £25k–£30k | 441 |
| £40k–£45,000 | 122 |
| <£25k | 34 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| Accounting | 3,169 |
| Sales & Marketing | 482 |
| Banking & Financial Services | 272 |
| Insurance & Superannuation | 125 |
| Administration | 60 |
| HR / Recruitment | 33 |
| I.T. & Communications | 26 |
| Legal | 26 |
| Call Centre / CustomerService | 13 |
| Transport & Logistics | 7 |
| Healthcare & Medical | 4 |
| Real Estate & Property | 4 |
| Education | 3 |
| Advert / Media / Entertainment | 2 |
| Community & Sport | 2 |
| Government & Defence | 1 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **3,931**.
Content-unique candidates outside it or unresolved: **298**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| London | 665 | YES |
| Other / Unknown | 229 | NO |
| Yorkshire - West | 204 | YES |
| Greater Manchester - Manchester & Salford | 183 | YES |
| Surrey | 145 | YES |
| West Midlands - Birmingham & Solihull | 142 | YES |
| Kent | 120 | YES |
| Hampshire | 119 | YES |
| Sussex | 111 | YES |
| Hertfordshire | 107 | YES |
| Berkshire | 101 | YES |
| West Midlands - Coventry & Warwickshire | 95 | YES |
| Nottinghamshire | 92 | YES |
| Leicestershire | 88 | YES |
| Essex | 81 | YES |
| Oxfordshire | 75 | YES |
| Suffolk | 72 | YES |
| North East | 70 | YES |
| Cambridgeshire | 68 | YES |
| Buckinghamshire | 68 | YES |
| Northamptonshire | 63 | YES |
| Gloucestershire | 63 | YES |
| Bristol & Bath | 63 | YES |
| Norfolk | 61 | YES |
| Bedfordshire | 58 | YES |
| Yorkshire - South | 56 | YES |
| Devon | 54 | YES |
| West Midlands - Black Country | 53 | YES |
| Cheshire - Warrington & Halton | 51 | YES |
| Merseyside - Liverpool | 49 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
