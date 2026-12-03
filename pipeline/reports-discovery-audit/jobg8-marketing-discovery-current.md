# JobG8 Marketing family discovery

Feed: **2026-12-03.xlsx**
Jobs in feed: **43,243**
Raw broad possible universe before exclusions/dedupe: **696**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **696**
Additional cross-reference content duplicates: **54**
Content-unique broad universe: **642**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £50,000 = OUT; exactly £50,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **331**
Provisional BORDERLINE: **167**
Provisional OUT (specialist/salary): **144**
Estimated genuine inventory before deep advert review: **~415** (working range **331–498**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO / SCALE CLEAR**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| LIKELY_IN | 331 |
| BORDERLINE | 167 |
| OUT_SALARY | 127 |
| OUT_SPECIALIST | 17 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| missing/unknown | 204 |
| £30k–£40k | 165 |
| >£50,000 OUT | 127 |
| £40k–£50,000 | 81 |
| £25k–£30k | 55 |
| <£25k | 10 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| Sales & Marketing | 580 |
| I.T. & Communications | 21 |
| Advert / Media / Entertainment | 15 |
| Administration | 5 |
| Legal | 5 |
| Healthcare & Medical | 3 |
| HR / Recruitment | 3 |
| Community & Sport | 3 |
| Accounting | 2 |
| Education | 2 |
| Government & Defence | 1 |
| Transport & Logistics | 1 |
| Banking & Financial Services | 1 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **602**.
Content-unique candidates outside it or unresolved: **40**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| London | 177 | YES |
| Other / Unknown | 35 | NO |
| Greater Manchester - Manchester & Salford | 34 | YES |
| Surrey | 33 | YES |
| West Midlands - Birmingham & Solihull | 27 | YES |
| Berkshire | 24 | YES |
| Kent | 22 | YES |
| Yorkshire - West | 20 | YES |
| Hertfordshire | 19 | YES |
| North East | 19 | YES |
| Buckinghamshire | 14 | YES |
| Sussex | 14 | YES |
| Leicestershire | 14 | YES |
| Hampshire | 12 | YES |
| Nottinghamshire | 11 | YES |
| Derbyshire | 10 | YES |
| Oxfordshire | 10 | YES |
| Yorkshire - South | 9 | YES |
| Shropshire | 9 | YES |
| Norfolk | 8 | YES |
| Essex | 8 | YES |
| Cambridgeshire | 8 | YES |
| Merseyside - Liverpool | 6 | YES |
| West Midlands - Coventry & Warwickshire | 6 | YES |
| Bedfordshire | 6 | YES |
| Scotland West - Glasgow | 5 | YES |
| Staffordshire | 5 | YES |
| Yorkshire - North | 5 | YES |
| Cheshire - Warrington & Halton | 5 | YES |
| Lancashire - Central | 5 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
