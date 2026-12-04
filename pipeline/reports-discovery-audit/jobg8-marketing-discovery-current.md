# JobG8 Marketing family discovery

Feed: **2026-12-04.xlsx**
Jobs in feed: **43,010**
Raw broad possible universe before exclusions/dedupe: **678**
Reference-key duplicates within broad universe: **0**
Reference-deduped broad universe: **678**
Additional cross-reference content duplicates: **53**
Content-unique broad universe: **625**

This is discovery evidence only. JobG8 classification is reported but never used as a candidate gate.
All source rows remain in the CSV with duplicate flags; viability, geography and recurrence use content-unique adverts.
Salary rule applied diagnostically: **over £50,000 = OUT; exactly £50,000 is not excluded; missing salary is retained.**

## Early volume viability gate

Provisional LIKELY_IN: **316**
Provisional BORDERLINE: **154**
Provisional OUT (specialist/salary): **155**
Estimated genuine inventory before deep advert review: **~393** (working range **316–470**).
Viability floor: **~100 genuine jobs nationally**.
Early verdict: **GO / SCALE CLEAR**.

## Provisional decision breakdown

| Decision | Content-unique jobs |
|---|---:|
| LIKELY_IN | 316 |
| BORDERLINE | 154 |
| OUT_SALARY | 128 |
| OUT_SPECIALIST | 27 |

## Salary distribution — content-unique broad universe

| Salary bucket | Jobs |
|---|---:|
| missing/unknown | 191 |
| £30k–£40k | 163 |
| >£50,000 OUT | 128 |
| £40k–£50,000 | 76 |
| £25k–£30k | 57 |
| <£25k | 10 |

## JobG8 classifications feeding the seam

Classification column: **/Job/Classification**

| JobG8 classification | Jobs |
|---|---:|
| Sales & Marketing | 563 |
| I.T. & Communications | 21 |
| Advert / Media / Entertainment | 16 |
| Administration | 5 |
| Legal | 5 |
| HR / Recruitment | 3 |
| Community & Sport | 3 |
| Healthcare & Medical | 3 |
| Accounting | 2 |
| Education | 2 |
| Government & Defence | 1 |
| Transport & Logistics | 1 |

## Geography — evidence only, not an occupational gate

Canonical UK assessment universe: **78 markets**.
Content-unique candidates mapping into that UK market universe: **584**.
Content-unique candidates outside it or unresolved: **41**.
The national occupational discovery count above is not reduced by geography. Geography is used only to describe spread after occupational candidate discovery.
Exact detail aliases are rolled up to their canonical UK assessment market; ambiguous generic geo values remain unresolved rather than being forced into the wrong market.

| Assessable market / geo result | Jobs | In UK market universe? |
|---|---:|---|
| London | 174 | YES |
| Other / Unknown | 37 | NO |
| Greater Manchester - Manchester & Salford | 34 | YES |
| Surrey | 31 | YES |
| West Midlands - Birmingham & Solihull | 26 | YES |
| Berkshire | 23 | YES |
| Yorkshire - West | 21 | YES |
| Kent | 20 | YES |
| Hertfordshire | 19 | YES |
| North East | 19 | YES |
| Leicestershire | 14 | YES |
| Buckinghamshire | 13 | YES |
| Hampshire | 13 | YES |
| Nottinghamshire | 12 | YES |
| Oxfordshire | 11 | YES |
| Yorkshire - South | 10 | YES |
| Sussex | 10 | YES |
| Derbyshire | 9 | YES |
| Essex | 9 | YES |
| Norfolk | 8 | YES |
| Cambridgeshire | 7 | YES |
| Shropshire | 6 | YES |
| Bedfordshire | 6 | YES |
| Merseyside - Liverpool | 5 | YES |
| Staffordshire | 5 | YES |
| West Midlands - Coventry & Warwickshire | 5 | YES |
| Yorkshire - North | 5 | YES |
| Lancashire - Central | 5 | YES |
| Cheshire - Warrington & Halton | 5 | YES |
| Yorkshire - East | 5 | YES |

## Next gate

If the early verdict is STOP / VERY THIN or CAUTION / LIKELY BELOW GATE, do not spend time on full advert-level boundary work yet.
If scale is plausible, use the candidate CSV for advert-level IN / BORDERLINE / OUT review, freeze reusable family rules, then validate the frozen selector against the whole feed before any 78-market UK recurrence/slice assessment.
