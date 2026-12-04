# JobG8 register-first broad-family reconciliation

Jobs reconciled: **43,010**
Jobs assigned first from an existing selected Ontap register: **2,886**
Original title-rule Other / Unclassified: **9,617**
Jobs resolved by description-majority pass: **566**
Remaining Other / Unclassified after register-first + title + description passes: **5,912**

Every job is counted once and only once. Existing selected Ontap registers take priority; then conservative title rules; descriptions are used only for unresolved titles with a clear majority signal. Diagnostic only: no publishing logic is changed.

## Refined family totals

| Broad family | Jobs | Share |
|---|---:|---:|
| Education / Teaching | 7,389 | 17.2% |
| Other / Unclassified | 5,912 | 13.7% |
| Professional Finance / Accountancy | 5,171 | 12.0% |
| Driving / Warehouse / Logistics | 5,013 | 11.7% |
| Sales / Business Development | 2,641 | 6.1% |
| Admin / Customer Service | 2,351 | 5.5% |
| IT / Data / Software | 2,074 | 4.8% |
| Healthcare / Clinical | 2,038 | 4.7% |
| Care / Support Work | 1,944 | 4.5% |
| Legal / Conveyancing | 1,700 | 4.0% |
| Engineering / Technical | 1,321 | 3.1% |
| HR / Recruitment | 1,065 | 2.5% |
| Marketing / Digital / Creative | 744 | 1.7% |
| Management / Team Leadership | 673 | 1.6% |
| Financial Advice / Mortgages | 581 | 1.4% |
| Construction / Trades / Property | 533 | 1.2% |
| Operations / General Management | 391 | 0.9% |
| Insurance / Claims | 378 | 0.9% |
| Property / Housing / Planning | 230 | 0.5% |
| Procurement / Buying / Supply Chain | 189 | 0.4% |
| Compliance / Risk / Quality | 177 | 0.4% |
| Charity / Fundraising / Community | 106 | 0.2% |
| Retail / Store | 91 | 0.2% |
| Security / Emergency Services | 76 | 0.2% |
| Cleaning / Domestic / Facilities | 56 | 0.1% |
| Market Research / Field Interviewing | 51 | 0.1% |
| Employment Support / Careers | 49 | 0.1% |
| Science / Laboratory | 30 | 0.1% |
| Manufacturing / Production | 21 | 0.0% |
| Hospitality / Catering | 13 | 0.0% |
| Agriculture / Environment | 2 | 0.0% |
| **TOTAL** | **43,010** | **100.0%** |

## Refined family totals by salary band

Salary uses the midpoint of the available structured minimum/maximum after annualising hourly, daily, weekly or monthly amounts. Five-figure values are treated as annual even when the source period is inconsistent. The first column combines genuinely sub-£20k jobs with missing or unusable salary so every family reconciles exactly to its total.

| Broad family | Below £20k / unknown | £20k–<£35k | £35k–£45k | Over £45k | Total |
|---|---:|---:|---:|---:|---:|
| Education / Teaching | 5,266 | 599 | 550 | 974 | 7,389 |
| Other / Unclassified | 2,485 | 1,662 | 625 | 1,140 | 5,912 |
| Professional Finance / Accountancy | 2,266 | 795 | 740 | 1,370 | 5,171 |
| Driving / Warehouse / Logistics | 1,111 | 2,161 | 1,278 | 463 | 5,013 |
| Sales / Business Development | 669 | 610 | 545 | 817 | 2,641 |
| Admin / Customer Service | 592 | 1,356 | 288 | 115 | 2,351 |
| IT / Data / Software | 1,074 | 192 | 175 | 633 | 2,074 |
| Healthcare / Clinical | 891 | 202 | 280 | 665 | 2,038 |
| Care / Support Work | 373 | 1,225 | 174 | 172 | 1,944 |
| Legal / Conveyancing | 1,063 | 122 | 108 | 407 | 1,700 |
| Engineering / Technical | 475 | 161 | 272 | 413 | 1,321 |
| HR / Recruitment | 222 | 411 | 249 | 183 | 1,065 |
| Marketing / Digital / Creative | 286 | 158 | 162 | 138 | 744 |
| Management / Team Leadership | 138 | 129 | 176 | 230 | 673 |
| Financial Advice / Mortgages | 184 | 39 | 129 | 229 | 581 |
| Construction / Trades / Property | 164 | 88 | 123 | 158 | 533 |
| Operations / General Management | 130 | 59 | 62 | 140 | 391 |
| Insurance / Claims | 200 | 47 | 52 | 79 | 378 |
| Property / Housing / Planning | 38 | 38 | 65 | 89 | 230 |
| Procurement / Buying / Supply Chain | 52 | 46 | 29 | 62 | 189 |
| Compliance / Risk / Quality | 71 | 13 | 21 | 72 | 177 |
| Charity / Fundraising / Community | 66 | 15 | 8 | 17 | 106 |
| Retail / Store | 79 | 7 | 1 | 4 | 91 |
| Security / Emergency Services | 28 | 12 | 11 | 25 | 76 |
| Cleaning / Domestic / Facilities | 13 | 38 | 5 | 0 | 56 |
| Market Research / Field Interviewing | 32 | 19 | 0 | 0 | 51 |
| Employment Support / Careers | 9 | 36 | 4 | 0 | 49 |
| Science / Laboratory | 4 | 1 | 19 | 6 | 30 |
| Manufacturing / Production | 8 | 9 | 2 | 2 | 21 |
| Hospitality / Catering | 4 | 7 | 2 | 0 | 13 |
| Agriculture / Environment | 0 | 1 | 0 | 1 | 2 |
| **TOTAL** | **17,993** | **10,258** | **6,155** | **8,604** | **43,010** |

## Opportunity and Ontap-region density

Geography uses the same geo_lookup Area→Cluster and controlled LocationFallback logic as Ontap Module 2. Existing-register jobs are already selected by a current Ontap register. New/uncovered is diagnostic only.

| Broad family | Total | Existing register | New / uncovered | Ontap regions | Median / region | Regions 5+ | Regions 10+ | Geo unknown | Top regions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Education / Teaching | 7,389 | 0 | 7,389 | 79 | 34 | 65 | 62 | 1767 | London (1675); Essex (250); Hampshire (186); Hertfordshire (179); Kent (171) |
| Professional Finance / Accountancy | 5,171 | 976 | 4,195 | 93 | 27 | 76 | 62 | 470 | London (1027); Yorkshire - West (208); Surrey (189); Hampshire (164); Kent (141) |
| Driving / Warehouse / Logistics | 5,013 | 27 | 4,986 | 94 | 19.0 | 69 | 58 | 1554 | London (436); Northamptonshire (156); Hampshire (140); Essex (138); West Midlands - Coventry & Warwickshire (115) |
| Sales / Business Development | 2,641 | 0 | 2,641 | 82 | 12.0 | 61 | 45 | 485 | London (642); Hampshire (75); Berkshire (68); Surrey (65); Kent (63) |
| Admin / Customer Service | 2,351 | 845 | 1,506 | 85 | 13 | 57 | 49 | 460 | London (505); Surrey (89); Hampshire (71); Kent (61); Sussex (49) |
| IT / Data / Software | 2,074 | 0 | 2,074 | 81 | 10 | 56 | 41 | 258 | London (568); Hampshire (103); Bristol & Bath (60); Cambridgeshire (54); Hertfordshire (51) |
| Healthcare / Clinical | 2,038 | 0 | 2,038 | 91 | 8 | 65 | 42 | 411 | London (288); Hampshire (88); Surrey (82); Sussex (72); Berkshire (62) |
| Care / Support Work | 1,944 | 903 | 1,041 | 90 | 9.0 | 57 | 43 | 597 | London (199); Hampshire (82); Sussex (64); North East - Tyneside, Wearside & Northumberland (50); Devon (50) |
| Legal / Conveyancing | 1,700 | 0 | 1,700 | 75 | 10 | 51 | 39 | 83 | London (375); Greater Manchester - Manchester & Salford (113); Essex (66); Yorkshire - West (55); Sussex (48) |
| Engineering / Technical | 1,321 | 0 | 1,321 | 76 | 7.0 | 47 | 30 | 246 | London (314); Hampshire (57); Bristol & Bath (36); Berkshire (34); Oxfordshire (26) |
| HR / Recruitment | 1,065 | 135 | 930 | 71 | 5 | 38 | 22 | 205 | London (302); Hampshire (35); Hertfordshire (32); Bristol & Bath (31); Surrey (30) |
| Marketing / Digital / Creative | 744 | 0 | 744 | 58 | 5.0 | 31 | 15 | 91 | London (258); Surrey (35); Berkshire (26); Kent (20); Hertfordshire (19) |
| Management / Team Leadership | 673 | 0 | 673 | 72 | 4.0 | 33 | 15 | 120 | London (123); Hampshire (25); Kent (24); Sussex (23); Yorkshire - West (17) |
| Financial Advice / Mortgages | 581 | 0 | 581 | 68 | 4.5 | 34 | 17 | 21 | London (100); Kent (31); Surrey (30); Yorkshire - West (24); Essex (20) |
| Construction / Trades / Property | 533 | 0 | 533 | 66 | 3.0 | 24 | 6 | 83 | London (163); Hertfordshire (26); Kent (15); Essex (14); Hampshire (14) |
| Operations / General Management | 391 | 0 | 391 | 50 | 3.0 | 18 | 5 | 60 | London (147); Surrey (11); Nottinghamshire (11); Hampshire (11); Bristol & Bath (11) |
| Insurance / Claims | 378 | 0 | 378 | 51 | 3 | 15 | 9 | 45 | London (94); Greater Manchester - Manchester & Salford (26); Yorkshire - West (24); Essex (18); Kent (15) |
| Property / Housing / Planning | 230 | 0 | 230 | 44 | 2.0 | 10 | 2 | 38 | London (64); Hampshire (11); Essex (9); Oxfordshire (8); Sussex (8) |
| Procurement / Buying / Supply Chain | 189 | 0 | 189 | 48 | 2.0 | 8 | 1 | 36 | London (36); Sussex (8); Hampshire (6); Surrey (6); Oxfordshire (6) |
| Compliance / Risk / Quality | 177 | 0 | 177 | 42 | 2.0 | 7 | 1 | 22 | London (53); West Midlands - Coventry & Warwickshire (7); Yorkshire - West (6); Hampshire (5); Essex (5) |
| Charity / Fundraising / Community | 106 | 0 | 106 | 33 | 2 | 4 | 1 | 9 | London (33); Yorkshire - West (5); Surrey (5); Hertfordshire (5); Devon (4) |
| Retail / Store | 91 | 0 | 91 | 43 | 1 | 2 | 1 | 10 | London (16); Kent (6); Surrey (4); Northern Ireland - East (3); Scotland Central - Edinburgh & Lothians (3) |
| Security / Emergency Services | 76 | 0 | 76 | 16 | 2.0 | 2 | 1 | 17 | London (22); Hampshire (6); Bristol & Bath (4); Wiltshire (4); Berkshire (3) |
| Cleaning / Domestic / Facilities | 56 | 0 | 56 | 23 | 1 | 1 | 1 | 6 | London (22); Leicestershire (3); Sussex (2); Nottinghamshire (2); Hampshire (2) |
| Market Research / Field Interviewing | 51 | 0 | 51 | 21 | 1 | 2 | 0 | 5 | Dorset (6); London (5); Devon (4); Shropshire (3); Yorkshire - South (3) |
| Employment Support / Careers | 49 | 0 | 49 | 19 | 1 | 1 | 1 | 10 | London (10); Lincolnshire (4); Yorkshire - West (3); Merseyside - Wirral (3); Lancashire - Central (2) |
| Science / Laboratory | 30 | 0 | 30 | 19 | 1 | 1 | 0 | 1 | London (5); Surrey (3); Somerset (2); Scotland West - Glasgow (2); Derbyshire (2) |
| Manufacturing / Production | 21 | 0 | 21 | 12 | 1.0 | 0 | 0 | 5 | London (3); Somerset (2); North East - Tyneside, Wearside & Northumberland (2); West Midlands - Black Country (1); West Midlands - Coventry & Warwickshire (1) |
| Hospitality / Catering | 13 | 0 | 13 | 4 | 2.0 | 1 | 0 | 2 | London (6); Scotland West - Glasgow (2); Hampshire (2); Surrey (1) |
| Agriculture / Environment | 2 | 0 | 2 | 2 | 1.0 | 0 | 0 | 0 | Wales - Mid (1); Somerset (1) |

## Reconciliation basis

| Basis | Jobs |
|---|---:|
| title_rule_pass1 | 30,853 |
| still_unclassified | 5,912 |
| title_rule_pass2 | 2,793 |
| existing_register:finance_accounts | 976 |
| existing_register:support_worker | 903 |
| existing_register:admin_service | 608 |
| description_majority | 566 |
| existing_register:customer_service_contact_centre | 237 |
| existing_register:hr_recruitment | 135 |
| existing_register:warehouse_logistics | 27 |

## Largest titles still genuinely unclassified

| Count | Title |
|---:|---|
| 97 | Nursery Practitioner |
| 71 | Early Years Educator |
| 63 | Nursery Assistant |
| 55 | SOC Analyst Programme |
| 53 | Assistant Nursery Manager |
| 49 | Nursery Manager |
| 39 | HLTA |
| 35 | Behaviour Mentor |
| 26 | Early Years Practitioner |
| 26 | Support Workers - Learning Disabilities |
| 23 | Senior Manager - CRM & Relationship Intelligence |
| 22 | Occupational Health Advisor |
| 20 | Nursery Practitioner/ Nursery Assistant |
| 19 | PARCEL SORTER |
| 18 | Stores Operative |
| 18 | Food & Beverage Assistant |
| 17 | Level 3 Early Years Practitioner |
| 17 | Cover Supervisors |
| 16 | Drivers Mate |
| 16 | SENCo |
| 16 | Room Leader |
| 15 | General Assistant - Bank |
| 14 | Associate - disputes |
| 14 | Disputes Associate |
| 14 | Nursery Staff |
| 13 | Development Executive |
| 13 | Account Handler |
| 13 | Pitch Executive |
| 13 | Pitch Specialist (5.00pm - 1:30am) |
| 12 | SENDco |
| 12 | Nursery Room Leader |
| 12 | Recovery Worker (Drug and Alcohol) |
| 12 | Customer Relationship Manager |
| 11 | Tenant Liaison Officer |
| 11 | Repairs Planner |
| 11 | C-130J Simulator Pilot Instructor (Expression of Interest ) |
| 11 | Team Member Plus - Lifeguard |
| 10 | SEND TA |
| 10 | Exam Invigilator |
| 10 | Packing Operative |
| 10 | Chief Financial Officer |
| 10 | VAT Manager |
| 10 | Transfer Pricing Manager |
| 9 | Commercial Analyst |
| 9 | Registered Nurses |
| 9 | Level 3 Nursery Practitioner |
| 9 | LSA |
| 9 | Field Collections Agent |
| 9 | Primary Supply Teachers |
| 8 | Enterprise Architect |
| 8 | Tenancy Sustainment Officer |
| 8 | Bid Manager |
| 8 | Class 1 Drivers |
| 8 | Qualified Nursery practitioner |
| 8 | Inventory Controller |
| 8 | Learning mentor |
| 8 | Financial Reporting Manager |
| 8 | Neighbourhood Officer |
| 8 | SEMH Learning Mentor - Start ASAP |
| 8 | Simulator Flight Instructor & Examiner (SFI / SFE) |
| 7 | HSE Advisor |
| 7 | Early Years TA |
| 7 | SEND Support Assistant |
| 7 | Head of People |
| 7 | Deputy Nursery Manager |
| 7 | Financial Accounting Manager |
| 7 | Senior Credit Controller |
| 7 | External Examiner- BTEC - HN 4-7 - Higher Technical Qualification (MedTech) - Fully Remote |
| 7 | Account Director |
| 7 | Nursery Nurses Needed Immediately |
| 7 | Bank Phlebotomist |
| 7 | Postal Worker / Postman |
| 7 | Block Manager |
| 7 | ESEL Label Installer (Contract) |
| 7 | Primary Teachers Required |
