# JobG8 register-first broad-family reconciliation

Jobs reconciled: **43,243**
Jobs assigned first from an existing selected Ontap register: **2,907**
Original title-rule Other / Unclassified: **9,568**
Jobs resolved by description-majority pass: **562**
Remaining Other / Unclassified after register-first + title + description passes: **5,904**

Every job is counted once and only once. Existing selected Ontap registers take priority; then conservative title rules; descriptions are used only for unresolved titles with a clear majority signal. Diagnostic only: no publishing logic is changed.

## Refined family totals

| Broad family | Jobs | Share |
|---|---:|---:|
| Education / Teaching | 7,425 | 17.2% |
| Other / Unclassified | 5,904 | 13.7% |
| Professional Finance / Accountancy | 5,146 | 11.9% |
| Driving / Warehouse / Logistics | 5,125 | 11.9% |
| Sales / Business Development | 2,666 | 6.2% |
| Admin / Customer Service | 2,406 | 5.6% |
| IT / Data / Software | 2,064 | 4.8% |
| Healthcare / Clinical | 2,031 | 4.7% |
| Care / Support Work | 1,935 | 4.5% |
| Legal / Conveyancing | 1,684 | 3.9% |
| Engineering / Technical | 1,318 | 3.0% |
| HR / Recruitment | 1,072 | 2.5% |
| Marketing / Digital / Creative | 761 | 1.8% |
| Management / Team Leadership | 676 | 1.6% |
| Financial Advice / Mortgages | 619 | 1.4% |
| Construction / Trades / Property | 549 | 1.3% |
| Operations / General Management | 403 | 0.9% |
| Insurance / Claims | 376 | 0.9% |
| Property / Housing / Planning | 218 | 0.5% |
| Procurement / Buying / Supply Chain | 187 | 0.4% |
| Compliance / Risk / Quality | 174 | 0.4% |
| Charity / Fundraising / Community | 104 | 0.2% |
| Retail / Store | 93 | 0.2% |
| Security / Emergency Services | 77 | 0.2% |
| Cleaning / Domestic / Facilities | 63 | 0.1% |
| Employment Support / Careers | 53 | 0.1% |
| Market Research / Field Interviewing | 50 | 0.1% |
| Science / Laboratory | 29 | 0.1% |
| Manufacturing / Production | 19 | 0.0% |
| Hospitality / Catering | 14 | 0.0% |
| Agriculture / Environment | 2 | 0.0% |
| **TOTAL** | **43,243** | **100.0%** |

## Refined family totals by salary band

Salary uses the midpoint of the available structured minimum/maximum after annualising hourly, daily, weekly or monthly amounts. Five-figure values are treated as annual even when the source period is inconsistent. The first column combines genuinely sub-£20k jobs with missing or unusable salary so every family reconciles exactly to its total.

| Broad family | Below £20k / unknown | £20k–<£35k | £35k–£45k | Over £45k | Total |
|---|---:|---:|---:|---:|---:|
| Education / Teaching | 5,257 | 613 | 581 | 974 | 7,425 |
| Other / Unclassified | 2,470 | 1,647 | 644 | 1,143 | 5,904 |
| Professional Finance / Accountancy | 2,261 | 804 | 723 | 1,358 | 5,146 |
| Driving / Warehouse / Logistics | 1,111 | 2,289 | 1,272 | 453 | 5,125 |
| Sales / Business Development | 688 | 616 | 554 | 808 | 2,666 |
| Admin / Customer Service | 610 | 1,389 | 290 | 117 | 2,406 |
| IT / Data / Software | 1,088 | 178 | 172 | 626 | 2,064 |
| Healthcare / Clinical | 870 | 199 | 300 | 662 | 2,031 |
| Care / Support Work | 371 | 1,229 | 173 | 162 | 1,935 |
| Legal / Conveyancing | 1,044 | 123 | 112 | 405 | 1,684 |
| Engineering / Technical | 463 | 162 | 277 | 416 | 1,318 |
| HR / Recruitment | 224 | 425 | 247 | 176 | 1,072 |
| Marketing / Digital / Creative | 296 | 155 | 170 | 140 | 761 |
| Management / Team Leadership | 151 | 128 | 175 | 222 | 676 |
| Financial Advice / Mortgages | 200 | 43 | 125 | 251 | 619 |
| Construction / Trades / Property | 165 | 95 | 129 | 160 | 549 |
| Operations / General Management | 132 | 60 | 66 | 145 | 403 |
| Insurance / Claims | 200 | 49 | 50 | 77 | 376 |
| Property / Housing / Planning | 38 | 34 | 62 | 84 | 218 |
| Procurement / Buying / Supply Chain | 53 | 46 | 29 | 59 | 187 |
| Compliance / Risk / Quality | 65 | 14 | 22 | 73 | 174 |
| Charity / Fundraising / Community | 65 | 16 | 7 | 16 | 104 |
| Retail / Store | 80 | 8 | 1 | 4 | 93 |
| Security / Emergency Services | 28 | 13 | 11 | 25 | 77 |
| Cleaning / Domestic / Facilities | 15 | 42 | 6 | 0 | 63 |
| Employment Support / Careers | 10 | 39 | 4 | 0 | 53 |
| Market Research / Field Interviewing | 31 | 19 | 0 | 0 | 50 |
| Science / Laboratory | 4 | 0 | 19 | 6 | 29 |
| Manufacturing / Production | 7 | 8 | 2 | 2 | 19 |
| Hospitality / Catering | 5 | 7 | 2 | 0 | 14 |
| Agriculture / Environment | 0 | 1 | 0 | 1 | 2 |
| **TOTAL** | **18,002** | **10,451** | **6,225** | **8,565** | **43,243** |

## Opportunity and Ontap-region density

Geography uses the same geo_lookup Area→Cluster and controlled LocationFallback logic as Ontap Module 2. Existing-register jobs are already selected by a current Ontap register. New/uncovered is diagnostic only.

| Broad family | Total | Existing register | New / uncovered | Ontap regions | Median / region | Regions 5+ | Regions 10+ | Geo unknown | Top regions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Education / Teaching | 7,425 | 0 | 7,425 | 80 | 35.5 | 66 | 61 | 1781 | London (1685); Essex (252); Hertfordshire (180); Kent (174); Hampshire (162) |
| Professional Finance / Accountancy | 5,146 | 952 | 4,194 | 94 | 26.5 | 74 | 60 | 477 | London (1024); Yorkshire - West (199); Surrey (181); Hampshire (160); Kent (137) |
| Driving / Warehouse / Logistics | 5,125 | 28 | 5,097 | 94 | 20.5 | 70 | 58 | 1564 | London (446); Northamptonshire (169); Hampshire (142); Essex (141); Leicestershire (118) |
| Sales / Business Development | 2,666 | 0 | 2,666 | 82 | 11.0 | 59 | 47 | 493 | London (646); Hampshire (76); Berkshire (67); Surrey (66); Kent (62) |
| Admin / Customer Service | 2,406 | 873 | 1,533 | 87 | 13 | 58 | 50 | 479 | London (512); Surrey (90); Hampshire (70); Kent (60); Sussex (52) |
| IT / Data / Software | 2,064 | 0 | 2,064 | 81 | 10 | 55 | 42 | 260 | London (556); Hampshire (114); Bristol & Bath (56); Cambridgeshire (54); Hertfordshire (51) |
| Healthcare / Clinical | 2,031 | 0 | 2,031 | 90 | 8.5 | 66 | 41 | 383 | London (280); Hampshire (95); Surrey (85); Sussex (74); Berkshire (62) |
| Care / Support Work | 1,935 | 911 | 1,024 | 89 | 10 | 58 | 45 | 592 | London (202); Hampshire (78); Sussex (64); Devon (52); North East - Tyneside, Wearside & Northumberland (48) |
| Legal / Conveyancing | 1,684 | 0 | 1,684 | 75 | 10 | 52 | 39 | 87 | London (359); Greater Manchester - Manchester & Salford (110); Essex (71); Yorkshire - West (54); Sussex (50) |
| Engineering / Technical | 1,318 | 0 | 1,318 | 75 | 7 | 47 | 29 | 240 | London (315); Hampshire (57); Bristol & Bath (38); Berkshire (30); Hertfordshire (29) |
| HR / Recruitment | 1,072 | 143 | 929 | 71 | 6 | 39 | 22 | 202 | London (306); Hertfordshire (34); Bristol & Bath (33); Hampshire (32); Surrey (32) |
| Marketing / Digital / Creative | 761 | 0 | 761 | 58 | 5.0 | 30 | 16 | 87 | London (259); Surrey (37); Berkshire (27); Kent (22); Hertfordshire (21) |
| Management / Team Leadership | 676 | 0 | 676 | 72 | 4.0 | 35 | 15 | 115 | London (129); Hampshire (27); Kent (26); Sussex (19); Yorkshire - West (16) |
| Financial Advice / Mortgages | 619 | 0 | 619 | 67 | 5 | 40 | 18 | 23 | London (100); Kent (32); Surrey (31); Yorkshire - West (28); Sussex (22) |
| Construction / Trades / Property | 549 | 0 | 549 | 69 | 3 | 26 | 5 | 88 | London (168); Hertfordshire (24); Hampshire (17); Kent (15); Essex (15) |
| Operations / General Management | 403 | 0 | 403 | 50 | 3.0 | 20 | 5 | 59 | London (150); Surrey (12); Hampshire (12); Bristol & Bath (12); Nottinghamshire (10) |
| Insurance / Claims | 376 | 0 | 376 | 51 | 3 | 16 | 8 | 41 | London (90); Greater Manchester - Manchester & Salford (28); Yorkshire - West (23); Essex (19); Kent (17) |
| Property / Housing / Planning | 218 | 0 | 218 | 44 | 2.0 | 10 | 1 | 37 | London (62); Oxfordshire (9); Essex (8); Hampshire (8); Buckinghamshire (7) |
| Procurement / Buying / Supply Chain | 187 | 0 | 187 | 49 | 2 | 7 | 1 | 37 | London (38); Sussex (8); Hertfordshire (8); Hampshire (6); Surrey (6) |
| Compliance / Risk / Quality | 174 | 0 | 174 | 43 | 2 | 8 | 1 | 21 | London (55); West Midlands - Coventry & Warwickshire (6); Sussex (5); Hampshire (5); Essex (5) |
| Charity / Fundraising / Community | 104 | 0 | 104 | 31 | 2 | 4 | 1 | 9 | London (33); Yorkshire - West (5); Surrey (5); Hertfordshire (5); Devon (4) |
| Retail / Store | 93 | 0 | 93 | 43 | 1 | 2 | 1 | 10 | London (18); Kent (6); Surrey (4); Northern Ireland - East (3); Scotland Central - Edinburgh & Lothians (3) |
| Security / Emergency Services | 77 | 0 | 77 | 18 | 2.0 | 2 | 1 | 16 | London (22); Hampshire (6); Bristol & Bath (4); Wiltshire (4); Berkshire (3) |
| Cleaning / Domestic / Facilities | 63 | 0 | 63 | 24 | 1.0 | 1 | 1 | 7 | London (26); Dorset (2); Sussex (2); West Midlands (2); Leicestershire (2) |
| Employment Support / Careers | 53 | 0 | 53 | 21 | 1 | 1 | 1 | 10 | London (11); Lincolnshire (4); Yorkshire - West (3); Merseyside - Wirral (3); Kent (3) |
| Market Research / Field Interviewing | 50 | 0 | 50 | 21 | 1 | 1 | 0 | 5 | Dorset (6); London (4); Devon (4); Shropshire (3); Yorkshire - South (3) |
| Science / Laboratory | 29 | 0 | 29 | 18 | 1.0 | 1 | 0 | 1 | London (5); Surrey (3); Somerset (2); Scotland West - Glasgow (2); Derbyshire (2) |
| Manufacturing / Production | 19 | 0 | 19 | 10 | 1.0 | 0 | 0 | 5 | London (3); Somerset (2); North East - Tyneside, Wearside & Northumberland (2); West Midlands - Black Country (1); West Midlands - Coventry & Warwickshire (1) |
| Hospitality / Catering | 14 | 0 | 14 | 4 | 2.0 | 1 | 0 | 2 | London (7); Scotland West - Glasgow (2); Hampshire (2); Surrey (1) |
| Agriculture / Environment | 2 | 0 | 2 | 2 | 1.0 | 0 | 0 | 0 | Wales - Mid (1); Somerset (1) |

## Reconciliation basis

| Basis | Jobs |
|---|---:|
| title_rule_pass1 | 31,101 |
| still_unclassified | 5,904 |
| title_rule_pass2 | 2,769 |
| existing_register:finance_accounts | 952 |
| existing_register:support_worker | 911 |
| existing_register:admin_service | 622 |
| description_majority | 562 |
| existing_register:customer_service_contact_centre | 251 |
| existing_register:hr_recruitment | 143 |
| existing_register:warehouse_logistics | 28 |

## Largest titles still genuinely unclassified

| Count | Title |
|---:|---|
| 87 | Nursery Practitioner |
| 71 | Early Years Educator |
| 60 | Nursery Assistant |
| 55 | SOC Analyst Programme |
| 54 | Assistant Nursery Manager |
| 49 | Nursery Manager |
| 33 | HLTA |
| 31 | Behaviour Mentor |
| 31 | Early Years Practitioner |
| 25 | Support Workers - Learning Disabilities |
| 23 | Senior Manager - CRM & Relationship Intelligence |
| 20 | Stores Operative |
| 19 | Occupational Health Advisor |
| 18 | Food & Beverage Assistant |
| 17 | SENCO |
| 17 | Room Leader |
| 17 | PARCEL SORTER |
| 16 | Drivers Mate |
| 15 | Cover Supervisors |
| 14 | Level 3 Early Years Practitioner |
| 14 | Development Executive |
| 14 | Associate - disputes |
| 14 | Disputes Associate |
| 14 | Nursery Staff |
| 13 | General Assistant - Bank |
| 13 | Pitch Executive |
| 13 | Pitch Specialist (5.00pm - 1:30am) |
| 12 | Tenant Liaison Officer |
| 12 | Recovery Worker (Drug and Alcohol) |
| 12 | Account Handler |
| 12 | C-130J Simulator Pilot Instructor (Expression of Interest ) |
| 12 | Customer Relationship Manager |
| 11 | Nursery Room Leader |
| 11 | Repairs Planner |
| 11 | SEND TA |
| 11 | SENDco |
| 11 | Team Member Plus - Lifeguard |
| 10 | Disability Assessor |
| 10 | Packing Operative |
| 10 | Transfer Pricing Manager |
| 10 | Simulator Flight Instructor & Examiner (SFI / SFE) |
| 9 | Deputy Nursery Manager |
| 9 | Registered Nurses |
| 9 | Exam Invigilator |
| 9 | Level 3 Nursery Practitioner |
| 9 | LSA |
| 9 | Field Collections Agent |
| 9 | Chief Financial Officer |
| 9 | Bank Phlebotomist |
| 9 | Neighbourhood Officer |
| 8 | VAT Manager |
| 8 | Enterprise Architect |
| 8 | Tenancy Sustainment Officer |
| 8 | Bid Manager |
| 8 | Class 1 Drivers |
| 8 | Qualified Nursery practitioner |
| 8 | Inventory Controller |
| 8 | Financial Reporting Manager |
| 8 | Senior Credit Controller |
| 8 | Business Services Senior |
| 8 | Primary Supply Teachers |
| 8 | SEMH Learning Mentor - Start ASAP |
| 7 | Depot Manager |
| 7 | SEMH TA |
| 7 | SEND Support Assistant |
| 7 | Commercial Analyst |
| 7 | HSE Advisor |
| 7 | Contract Manager |
| 7 | Learning mentor |
| 7 | External Examiner- BTEC - HN 4-7 - Higher Technical Qualification (MedTech) - Fully Remote |
| 7 | Account Director |
| 7 | Nursery Nurses Needed Immediately |
| 7 | Postal Worker / Postman |
| 7 | Block Manager |
| 7 | Simulator Pilot Instructor - C-27J |
