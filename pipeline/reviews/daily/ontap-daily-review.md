# Ontap daily job review

> **NOT READY TO REVIEW — waiting for: JobG8, NEJobs, VONNE**
> Do not start reviewing yet. Rebuild this review after those source refreshes complete.

review_date: 2026-12-31
generated_at: 2026-12-31T19:02:39+00:00

**59 job(s) await a human decision; 0 already answered (59 review rows).**

Edit only each `action:` line:
- `action: sel` (or `action: select`) = include the vacancy.
- `action: exc` (or `action: exclude`) = reject the vacancy.
- Leave `action:` blank while you are still deciding it.
- Up to 15 unresolved/bad action rows per source are fail-closed at job level: those jobs are withheld and flagged while the rest of that source can continue.
- More than 15 unresolved/bad action rows in one source isolate that source from the run; they do not block other clean sources.
- Unchanged decisions are remembered by the source pipelines; they should not keep returning here.
- If the vacancy facts change, its fingerprint changes and it must be reviewed again.

## Source status

| Source | Status | Review date | Needs review | Note |
|---|---|---|---:|---|
| JobG8 | STALE | 2026-12-30 | 0 | — |
| NEJobs | STALE | 2026-09-18 | 0 | — |
| VONNE | STALE | 2026-12-29 | 0 | — |
| Teaching Vacancies | OK | 2026-12-31 | 59 | — |
| NHS Jobs | OK | 2026-12-31 | 0 | automatic Tier A/B publish; NHS POSS stays in the NHS-specific review and is optional |

> **Attention:** one or more active source reviews are stale or missing. Those sources contribute no jobs to this file and must not be treated as zero inventory.

## Teaching Vacancies — 59 to review

---
action:
POSS | Teaching Vacancies | Bedfordshire | Bedford, East of England, MK42 6BH | £31,015.00 - £33,672.00 Annually (Actual) | School Operations Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: school-operations-officer-lakeview-school
title: School Operations Officer
employer: Lakeview School
location: Bedford, East of England, MK42 6BH
region: Bedfordshire
salary: £31,015.00 - £33,672.00 Annually (Actual)
closing_date: 2027-01-02T12:00:00+00:00
reason: Borderline school administration title: operations officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/school-operations-officer-lakeview-school
hub_fingerprint: a2e39d91bab3046eb794dbbc001236745f7a857985000656dd6baae79d3ce24b
---

---
action:
POSS | Teaching Vacancies | Berkshire | Wokingham, South East, RG41 5LP | £9,457.00 Annually (Actual) Grade 4 SCP 7-11. Working 15 hours per week. Working Term Time only plus 5 INSET days. Plus SEN allowance | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-oak-tree-school
title: Finance Assistant
employer: Oak Tree School
location: Wokingham, South East, RG41 5LP
region: Berkshire
salary: £9,457.00 Annually (Actual) Grade 4 SCP 7-11. Working 15 hours per week. Working Term Time only plus 5 INSET days. Plus SEN allowance
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-oak-tree-school
hub_fingerprint: 162196ca6f3d21e6d7b68e769c52cc27e5f2f3c410cdbbba08024c53f4ce1379
---

---
action:
POSS | Teaching Vacancies | Cambridgeshire | Huntingdon, PE28 5TQ | £29,176.57 - £32,226.45 Annually (Actual) | Legal Support Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: legal-support-officer-meridian-trust
title: Legal Support Officer
employer: Meridian Trust
location: Huntingdon, PE28 5TQ
region: Cambridgeshire
salary: £29,176.57 - £32,226.45 Annually (Actual)
closing_date: 2027-01-06T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/legal-support-officer-meridian-trust
hub_fingerprint: 724ec0d426a7e3bf50781334caf469fe8efccfb6be36906104da7234f9824719
---

---
action:
POSS | Teaching Vacancies | Cambridgeshire | Peterborough, East of England, PE7 8HR | £19,985.00 - £22,406.00 Annually (Actual) Grade 7 (£29,541 to £33,119 FTE) | SEN Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: sen-administration-assistant-hampton-gardens-secondary-school-peterborough-cambridgeshire
title: SEN Administration Assistant
employer: Hampton Gardens Secondary School
location: Peterborough, East of England, PE7 8HR
region: Cambridgeshire
salary: £19,985.00 - £22,406.00 Annually (Actual) Grade 7 (£29,541 to £33,119 FTE)
closing_date: 2027-01-04T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/sen-administration-assistant-hampton-gardens-secondary-school-peterborough-cambridgeshire
hub_fingerprint: bdb554b5e8b1582946b7fef52985e87b473ef4846845cff67038def05b101aec
---

---
action:
POSS | Teaching Vacancies | Cheshire - Warrington & Halton | Warrington, North West, WA2 0LN | £18,435.00 - £18,728.00 Annually (Actual) | Administrative Support Officer (General Admin Role)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrative-support-officer-general-admin-role
title: Administrative Support Officer (General Admin Role)
employer: Padgate Academy
location: Warrington, North West, WA2 0LN
region: Cheshire - Warrington & Halton
salary: £18,435.00 - £18,728.00 Annually (Actual)
closing_date: 2027-01-07T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrative-support-officer-general-admin-role
hub_fingerprint: 2b178bbd9102e998a422c55b2d97b061decadfa54a9b9f7b6f482179596c8012
---

---
action:
POSS | Teaching Vacancies | Cheshire - Warrington & Halton | Warrington, North West, WA5 3AL | Grade 2-3, Point 4-6 - FTE £26,016 - £26,847 - Actual Salary - £21,803.48 - £22,499.93 | Administration & Reception Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administration-reception-assistant-chapelford-village-primary-school
title: Administration & Reception Assistant
employer: Chapelford Village Primary School
location: Warrington, North West, WA5 3AL
region: Cheshire - Warrington & Halton
salary: Grade 2-3, Point 4-6 - FTE £26,016 - £26,847 - Actual Salary - £21,803.48 - £22,499.93
closing_date: 2027-01-15T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/administration-reception-assistant-chapelford-village-primary-school
hub_fingerprint: 5fdba49f2efe5ee30fb502150be2bf49c1aefb53a73cf00f6c8990280afdc3bf
---

---
action:
POSS | Teaching Vacancies | Cornwall | Liskeard, PL14 3EA | £26,016.00 Annually (FTE) Actual salary approx. £9,400 pa | Assistant Governance Professional
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: assistant-governance-professional-south-east-cornwall-multi-academy-regional-trust
title: Assistant Governance Professional
employer: South East Cornwall Multi Academy Regional Trust
location: Liskeard, PL14 3EA
region: Cornwall
salary: £26,016.00 Annually (FTE) Actual salary approx. £9,400 pa
closing_date: 2027-01-05T23:59:00+00:00
reason: Borderline school administration title: governance professional
source_url: https://teaching-vacancies.service.gov.uk/jobs/assistant-governance-professional-south-east-cornwall-multi-academy-regional-trust
hub_fingerprint: 64994974d0078876b043bcd768db3c5925c6ef9cbc4454660eed0ea921997431
---

---
action:
POSS | Teaching Vacancies | Derbyshire | Bakewell, East Midlands, DE45 1JA | £26,016.00 - £26,427.00 Annually (FTE) Actual Salary £19,656 to £19,967 per annum | Inclusion Assistant (re-advertisement)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: inclusion-assistant-re-advertisement
title: Inclusion Assistant (re-advertisement)
employer: Lady Manners School
location: Bakewell, East Midlands, DE45 1JA
region: Derbyshire
salary: £26,016.00 - £26,427.00 Annually (FTE) Actual Salary £19,656 to £19,967 per annum
closing_date: 2027-01-10T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/inclusion-assistant-re-advertisement
hub_fingerprint: 0e363c35a2ca68a1ebed0fdb0d47bcae1ac82109c590dff381b75da84077b4cf
---

---
action:
POSS | Teaching Vacancies | Derbyshire | Derby, East Midlands, DE23 2FS | £23,121.00 - £24,234.00 Annually (Actual) NJC3 - NJC6 | Inclusion Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: inclusion-administration-assistant-derby-moor-spencer-academy
title: Inclusion Administration Assistant
employer: Derby Moor Spencer Academy
location: Derby, East Midlands, DE23 2FS
region: Derbyshire
salary: £23,121.00 - £24,234.00 Annually (Actual) NJC3 - NJC6
closing_date: 2027-01-04T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/inclusion-administration-assistant-derby-moor-spencer-academy
hub_fingerprint: 0f43050449fee5eae319357d6c8fb6bc72aa5a435fbc124b62d3d36a001fe3b9
---

---
action:
POSS | Teaching Vacancies | Dorset | Bournemouth, South West, BH10 4EX | £18.00 Hourly (£35,100 FTE) Minimum guaranteed annual salary: £2,160 plus holiday pay | Cluster Governance Clerk - Bournemouth Poole and Weymouth Secondaries
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: cluster-governance-clerk-bournemouth-poole-and-weymouth-secondaries
title: Cluster Governance Clerk - Bournemouth Poole and Weymouth Secondaries
employer: Glenmoor Academy
location: Bournemouth, South West, BH10 4EX
region: Dorset
salary: £18.00 Hourly (£35,100 FTE) Minimum guaranteed annual salary: £2,160 plus holiday pay
closing_date: 2027-01-08T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/cluster-governance-clerk-bournemouth-poole-and-weymouth-secondaries
hub_fingerprint: c8b59c4a3d53e0ca5e6b6556bf698b0731a3a5857a987aa600aaa288e52cb456
---

---
action:
POSS | Teaching Vacancies | Essex | Brentwood, CM13 2HG | £29,361.00 - £30,776.00 Annually (FTE) | Operational Support Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: operational-support-assistant-discovery-educational-trust
title: Operational Support Assistant
employer: Discovery Educational Trust
location: Brentwood, CM13 2HG
region: Essex
salary: £29,361.00 - £30,776.00 Annually (FTE)
closing_date: 2027-01-08T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/operational-support-assistant-discovery-educational-trust
hub_fingerprint: b563e40b8729f9d867411178ae4302a83075c0876e313ef0910dfd3319253557
---

---
action:
POSS | Teaching Vacancies | Gloucestershire | Lydney, GL15 5JH | £49,817 – £53,051 FTE, pro rata for part-time work | Finance and Payroll Manager
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-and-payroll-manager-severn-federation-academy-trust
title: Finance and Payroll Manager
employer: Severn Federation Academy Trust
location: Lydney, GL15 5JH
region: Gloucestershire
salary: £49,817 – £53,051 FTE, pro rata for part-time work
closing_date: 2027-01-11T09:00:59+00:00
reason: Part-time finance requires actual earnings/hours and qualification checks
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-and-payroll-manager-severn-federation-academy-trust
hub_fingerprint: e1b1de1e34129f19ad4dda767f28d0649fb30f087e4105c04f56703d50dff127
---

---
action:
POSS | Teaching Vacancies | Greater Manchester - Manchester & Salford | Manchester, North West, M43 7LJ | £22,806 - £23,920 (Actual salary) | Reception and Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: reception-and-administration-assistant-laurus-ryecroft-manchester
title: Reception and Administration Assistant
employer: Laurus Ryecroft
location: Manchester, North West, M43 7LJ
region: Greater Manchester - Manchester & Salford
salary: £22,806 - £23,920 (Actual salary)
closing_date: 2027-01-05T09:00:59+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/reception-and-administration-assistant-laurus-ryecroft-manchester
hub_fingerprint: 388b81c11f7e2744b917f7b35c4705620c0fab08139e3f55f0a9c98f4a42316e
---

---
action:
POSS | Teaching Vacancies | Hampshire | Alton, South East, GU34 2BZ | £26,018.00 - £27,111.00 Annually (FTE) | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-amery-hill-school
title: Finance Assistant
employer: Amery Hill School
location: Alton, South East, GU34 2BZ
region: Hampshire
salary: £26,018.00 - £27,111.00 Annually (FTE)
closing_date: 2027-01-11T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-amery-hill-school
hub_fingerprint: 9637b6fa5d15642a4ff6879ba00a405ac365eaf2f8b7617e41e24417884cb659
---

---
action:
POSS | Teaching Vacancies | Leicestershire | Leicester, East Midlands, LE1 7RJ | The salary will be on the Sixth Form Colleges’ Support Staff pay scale 7 – 10 which ranges from £26,859 to £28,704 with the starting salary for this post being £26,859 per annum. | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-wqe-and-regent-college-group
title: Finance Assistant
employer: WQE and Regent College Group
location: Leicester, East Midlands, LE1 7RJ
region: Leicestershire
salary: The salary will be on the Sixth Form Colleges’ Support Staff pay scale 7 – 10 which ranges from £26,859 to £28,704 with the starting salary for this post being £26,859 per annum.
closing_date: 2027-01-10T15:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-wqe-and-regent-college-group
hub_fingerprint: 769e9f37167ce8d84d97d6a638136150b0eb0e97cb892ce6b44f87c0a6e44e6d
---

---
action:
POSS | Teaching Vacancies | Leicestershire | Loughborough, East Midlands, LE11 4SQ | £34,811.00 Annually (FTE) | Exams and Data Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: exams-and-data-officer-charnwood-college
title: Exams and Data Officer
employer: Charnwood College
location: Loughborough, East Midlands, LE11 4SQ
region: Leicestershire
salary: £34,811.00 Annually (FTE)
closing_date: 2027-01-04T23:59:00+00:00
reason: Borderline school administration title: data officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/exams-and-data-officer-charnwood-college
hub_fingerprint: 23b5dc0bf350ce5199f0d538e6c93898e8704adc985f90d8da6f4752d2f5fda9
---

---
action:
POSS | Teaching Vacancies | Lincolnshire | Grimsby, Yorkshire and the Humber, DN31 2ES | £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 14 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £23,156.51. | SEN Support Officer (SENSO) (8121)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: sen-support-officer-senso-8121
title: SEN Support Officer (SENSO) (8121)
employer: Macaulay Primary Academy
location: Grimsby, Yorkshire and the Humber, DN31 2ES
region: Lincolnshire
salary: £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 14 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £23,156.51.
closing_date: 2027-01-01T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/sen-support-officer-senso-8121
hub_fingerprint: a7b70f109f8c36e33476363b56763c3b4e462cab7b3640c6c2b4e86fcf1b3ad5
---

---
action:
POSS | Teaching Vacancies | Lincolnshire | Louth, LN11 0HG | £31,866.00 - £35,449.00 Annually (Actual) | HR & Payroll Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: hr-payroll-administrator-lincolnshire-gateway-academies-trust
title: HR & Payroll Administrator
employer: Lincolnshire Gateway Academies Trust
location: Louth, LN11 0HG
region: Lincolnshire
salary: £31,866.00 - £35,449.00 Annually (Actual)
closing_date: 2027-01-11T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/hr-payroll-administrator-lincolnshire-gateway-academies-trust
hub_fingerprint: 383bcb5d316edf2215e787494d785e9d92f2a66fbdf5f8e193bdf95d8b17a8ab
---

---
action:
POSS | Teaching Vacancies | Lincolnshire | Louth, LN11 8RS | £25,899.00 - £27,254.00 Annually (FTE) Term Time Only | Governance Professional
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: governance-professional-inspire-connected-communities-trust
title: Governance Professional
employer: Inspire Connected Communities Trust
location: Louth, LN11 8RS
region: Lincolnshire
salary: £25,899.00 - £27,254.00 Annually (FTE) Term Time Only
closing_date: 2027-01-29T23:59:00+00:00
reason: Borderline school administration title: governance professional
source_url: https://teaching-vacancies.service.gov.uk/jobs/governance-professional-inspire-connected-communities-trust
hub_fingerprint: 350c610219c650aa286c80f04701fedba9b571f11d6116cf0b5cadde52f8f2a7
---

---
action:
POSS | Teaching Vacancies | Lincolnshire | Spalding, East Midlands, PE12 7PU | £23,547.00 - £24,692.00 Annually (Actual) | Safeguarding Team Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: safeguarding-team-assistant
title: Safeguarding Team Assistant
employer: University Academy Holbeach
location: Spalding, East Midlands, PE12 7PU
region: Lincolnshire
salary: £23,547.00 - £24,692.00 Annually (Actual)
closing_date: 2027-01-25T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/safeguarding-team-assistant
hub_fingerprint: 3546f5d6d41aadfd5d4ec0e10685ec0febe337e5f1a27d7fa5ef99c69e39bcf4
---

---
action:
POSS | Teaching Vacancies | London | Beckenham, London, BR3 1RF | £30,843.00 - £32,655.00 Annually (FTE) | Administration Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administration-officer-9a036e50-f3dd-4ece-a25f-6a2dc9d41428
title: Administration Officer
employer: Worsley Bridge Primary School
location: Beckenham, London, BR3 1RF
region: London
salary: £30,843.00 - £32,655.00 Annually (FTE)
closing_date: 2027-01-15T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/administration-officer-9a036e50-f3dd-4ece-a25f-6a2dc9d41428
hub_fingerprint: 72bed44b6bf3cc23c07b1fa52e562f74fd55432d956e60ec8818a63a1f5a85a3
---

---
action:
POSS | Teaching Vacancies | London | Beckenham, London, BR3 3BP | £15,511.00 - £16,188.00 Annually (Actual) | Finance Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-officer-langley-park-school-for-boys
title: Finance Officer
employer: Langley Park School for Boys
location: Beckenham, London, BR3 3BP
region: London
salary: £15,511.00 - £16,188.00 Annually (Actual)
closing_date: 2027-01-10T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-officer-langley-park-school-for-boys
hub_fingerprint: d6ea73eeaa128ea9e024996e066c30f83985296164984aa5602376872e926682
---

---
action:
POSS | Teaching Vacancies | London | London, London, E17 5DP | Between £32,000-£36,000 | Pastoral Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: pastoral-administrator-walthamstow-academy
title: Pastoral Administrator
employer: Walthamstow Academy
location: London, London, E17 5DP
region: London
salary: Between £32,000-£36,000
closing_date: 2027-01-10T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/pastoral-administrator-walthamstow-academy
hub_fingerprint: 5fc628134c11e8cccc95c1cea5abf9bfa2ff9c7f8e8cd9aff7f1d9c829c186e3
---

---
action:
POSS | Teaching Vacancies | London | London, London, N11 1NP | £5,239.00 - £5,545.00 Annually (Actual) | SEND Administrative Support Assistant (1 Day per Week (7.5 hours))
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: send-administrative-support-assistant-1-day-per-week-7-5-hours
title: SEND Administrative Support Assistant (1 Day per Week (7.5 hours))
employer: St Andrew the Apostle Greek Orthodox School
location: London, London, N11 1NP
region: London
salary: £5,239.00 - £5,545.00 Annually (Actual)
closing_date: 2027-01-04T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/send-administrative-support-assistant-1-day-per-week-7-5-hours
hub_fingerprint: 85d319ea932b80b36fbc8586b7eb765cd5eba205a14a0eb845e7823b9ea53d8c
---

---
action:
POSS | Teaching Vacancies | London | London, London, NW2 1TR | £34,116.00 - £36,627.00 Annually (Actual) | Finance Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-officer-clarion
title: Finance Officer
employer: Clarion
location: London, London, NW2 1TR
region: London
salary: £34,116.00 - £36,627.00 Annually (Actual)
closing_date: 2027-01-11T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-officer-clarion
hub_fingerprint: c9922279e7b7bf0687c86aec497789a3cade7067668dfcea8ee8d864ff459efa
---

---
action:
POSS | Teaching Vacancies | London | London, London, NW6 6HJ | £15,738 - £17,652 Actual per year | Finance Officer (Maternity Cover)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-officer-maternity-cover-ark-franklin-primary-academy
title: Finance Officer (Maternity Cover)
employer: Ark Franklin Primary Academy
location: London, London, NW6 6HJ
region: London
salary: £15,738 - £17,652 Actual per year
closing_date: 2027-12-31T15:00:09+00:00
reason: Part-time finance requires actual earnings/hours and qualification checks
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-officer-maternity-cover-ark-franklin-primary-academy
hub_fingerprint: f00cb1e88ee614f1f9366a442fb555821345e43816482e11303617415440c52b
---

---
action:
POSS | Teaching Vacancies | London | London, London, SW18 5JR | £57,180 | Accountant (Part-time)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: accountant-part-time
title: Accountant (Part-time)
employer: Saint Cecilia's Church of England School
location: London, London, SW18 5JR
region: London
salary: £57,180
closing_date: 2027-01-04T09:00:00+00:00
reason: Part-time finance requires actual earnings/hours and qualification checks
source_url: https://teaching-vacancies.service.gov.uk/jobs/accountant-part-time
hub_fingerprint: a90f06892939df796f3b5c4ecc0fb41a9ffba42f9ba2ad50219d419e5ea981c9
---

---
action:
POSS | Teaching Vacancies | London | London, SE14 5SF | £34,029.00 - £40,153.00 Annually (FTE) | Trust Finance Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: trust-finance-officer-haberdashers-aske-s-federation-trust
title: Trust Finance Officer
employer: Haberdashers' Aske's Federation Trust
location: London, SE14 5SF
region: London
salary: £34,029.00 - £40,153.00 Annually (FTE)
closing_date: 2026-12-31T23:59:00+00:00
reason: Office/finance salary over £40k
source_url: https://teaching-vacancies.service.gov.uk/jobs/trust-finance-officer-haberdashers-aske-s-federation-trust
hub_fingerprint: 226adc50ab8de804eb7e946c0f0530bdab37c2652554f47594f7de99a54ffe89
---

---
action:
POSS | Teaching Vacancies | London | London, SE28 8AT | £30,408.00 - £32,655.00 Annually (Actual) | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-bee7c77d-cfaf-449c-9ce6-9d756e6ad677
title: Finance Assistant
employer: Polymat
location: London, SE28 8AT
region: London
salary: £30,408.00 - £32,655.00 Annually (Actual)
closing_date: 2027-01-03T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-bee7c77d-cfaf-449c-9ce6-9d756e6ad677
hub_fingerprint: 33286c47aa0bbc3bda8038b3c2a6acad45a823ed94da221761763e9ec2fd461d
---

---
action:
POSS | Teaching Vacancies | London | Southall, London, UB1 2GU | £11,025.00 - £11,503.00 Annually (Actual) 14 hrs per week plus 2 inset days. 3 extra days to be taken as leave during term time. | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-greenford-high-school
title: Finance Assistant
employer: Greenford High School
location: Southall, London, UB1 2GU
region: London
salary: £11,025.00 - £11,503.00 Annually (Actual) 14 hrs per week plus 2 inset days. 3 extra days to be taken as leave during term time.
closing_date: 2027-01-14T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-greenford-high-school
hub_fingerprint: e04caaba7763727f86b4cb26fddf2773278cccbdf51b6f10a20b322a9d4da223
---

---
action:
POSS | Teaching Vacancies | London | West Wickham, London, BR4 0BA | £17,125.00 - £23,353.00 Annually (Actual) BR5 SCP 13-17 | Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administration-assistant-f0faa9e8-3efb-4b39-b683-6a596013dbed
title: Administration Assistant
employer: Hawes Down Primary School
location: West Wickham, London, BR4 0BA
region: London
salary: £17,125.00 - £23,353.00 Annually (Actual) BR5 SCP 13-17
closing_date: 2027-01-04T12:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administration-assistant-f0faa9e8-3efb-4b39-b683-6a596013dbed
hub_fingerprint: eadbda665f789d38853357b9e5a1544dfd3b442f5426a3e9b68ab26ff3379874
---

---
action:
POSS | Teaching Vacancies | Merseyside - Liverpool | Liverpool, North West, L12 1LF | £24,106.00 Annually (Actual) 28153 FTE | Student Services Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: student-services-assistant-st-edward-s-college-liverpool-merseyside
title: Student Services Assistant
employer: St Edward's College
location: Liverpool, North West, L12 1LF
region: Merseyside - Liverpool
salary: £24,106.00 Annually (Actual) 28153 FTE
closing_date: 2027-01-08T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/student-services-assistant-st-edward-s-college-liverpool-merseyside
hub_fingerprint: 501f351a115558af2bb86b7a05c9b2512fa23833d8110bbd93f3e7af902ecf2e
---

---
action:
POSS | Teaching Vacancies | Merseyside - St Helens & Knowsley | St. Helens, North West, WA10 4QH | £28,739.97 - £31,117.14 Annually (Actual) | Exams and Data Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: exams-and-data-officer-de-la-salle-school
title: Exams and Data Officer
employer: De La Salle School
location: St. Helens, North West, WA10 4QH
region: Merseyside - St Helens & Knowsley
salary: £28,739.97 - £31,117.14 Annually (Actual)
closing_date: 2027-01-04T16:00:00+00:00
reason: Borderline school administration title: data officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/exams-and-data-officer-de-la-salle-school
hub_fingerprint: bcd13976f074a33c65fd9c590b1f7d777cac8681c6d89b7ee7af0d40d27a6183
---

---
action:
POSS | Teaching Vacancies | Norfolk | Norwich, East of England, NR2 2LJ | £25,255 - £27,373 per annum | Apprenticeship Data Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: apprenticeship-data-officer
title: Apprenticeship Data Officer
employer: Norwich City College of Further and Higher Education
location: Norwich, East of England, NR2 2LJ
region: Norfolk
salary: £25,255 - £27,373 per annum
closing_date: 2027-01-04T23:59:00+00:00
reason: Borderline school administration title: data officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/apprenticeship-data-officer
hub_fingerprint: 7f746db42fc15982e6fc3b1a3253cf12f0517cbb216967c3171bbc61a441f3a0
---

---
action:
POSS | Teaching Vacancies | North East | Durham, North East, DH1 5ES | Support Grade C03; £29,320 per annum | Organisational Development and Staff Engagement Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: organisational-development-and-staff-engagement-assistant-new-college-durham
title: Organisational Development and Staff Engagement Assistant
employer: New College Durham
location: Durham, North East, DH1 5ES
region: North East
salary: Support Grade C03; £29,320 per annum
closing_date: 2027-01-03T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/organisational-development-and-staff-engagement-assistant-new-college-durham
hub_fingerprint: 661522d471b33341192557e6d80a0cb42eccc16b07be8331e77d5e846245a9c5
---

---
action:
POSS | Teaching Vacancies | Northamptonshire | Kettering, East Midlands, NN16 9NS | £16,424.04 - £17,314.50 Annually (Actual) Salary: £16,424.04 – £17,314.50 per annum (actual), equivalent to £25,896 – £27,300 FTE, depending on skills and experience. | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-kettering-buccleuch-academy
title: Finance Assistant
employer: Kettering Buccleuch Academy
location: Kettering, East Midlands, NN16 9NS
region: Northamptonshire
salary: £16,424.04 - £17,314.50 Annually (Actual) Salary: £16,424.04 – £17,314.50 per annum (actual), equivalent to £25,896 – £27,300 FTE, depending on skills and experience.
closing_date: 2027-01-14T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-kettering-buccleuch-academy
hub_fingerprint: a7f7385c4b10729ae17798a1005df32dd84e1f639027bbafc402f1d627f0822a
---

---
action:
POSS | Teaching Vacancies | Oxfordshire | Banbury, South East, OX16 0ET | £26,017.00 - £26,017.00 Annually (FTE) | School Office Assitant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: school-office-assitant
title: School Office Assitant
employer: St Joseph's Catholic Primary School, Banbury
location: Banbury, South East, OX16 0ET
region: Oxfordshire
salary: £26,017.00 - £26,017.00 Annually (FTE)
closing_date: 2027-01-08T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/school-office-assitant
hub_fingerprint: 213a6a8053b452bcd0cb7d90a07c1d70004f1dc1753bff4f17eb10f649f1c1d6
---

---
action:
POSS | Teaching Vacancies | Oxfordshire | Carterton, South East, OX18 1BU | G5.7 FTE £27,275 Temp fixed term contract - maternity cover to end of March 28. | Finance assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-carterton-community-college
title: Finance assistant
employer: Carterton Community College
location: Carterton, South East, OX18 1BU
region: Oxfordshire
salary: G5.7 FTE £27,275 Temp fixed term contract - maternity cover to end of March 28.
closing_date: 2027-01-11T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-carterton-community-college
hub_fingerprint: 8dc7f618ca462f34f3a386fee5fd4a0ee2913e78dbd3c07aca723b2c6fff795b
---

---
action:
POSS | Teaching Vacancies | Oxfordshire | Faringdon, SN7 7LB | £30,023.00 - £32,045.00 Monthly Support Staff NJC Grade 7. 2.25 hours per week per school. Actual Annual Salary in the region of £1,530 - £1,633 | Clerk to Local Governing Commitee
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: clerk-to-local-governing-commitee
title: Clerk to Local Governing Commitee
employer: Cambrian Learning Trust
location: Faringdon, SN7 7LB
region: Oxfordshire
salary: £30,023.00 - £32,045.00 Monthly Support Staff NJC Grade 7. 2.25 hours per week per school. Actual Annual Salary in the region of £1,530 - £1,633
closing_date: 2027-01-15T23:59:00+00:00
reason: Salary period needs verification
source_url: https://teaching-vacancies.service.gov.uk/jobs/clerk-to-local-governing-commitee
hub_fingerprint: 555a05678943a464bb46da2a500006eb96df2fcc3d20db344ec75434aa68ac89
---

---
action:
POSS | Teaching Vacancies | Oxfordshire | Oxford, South East, OX33 1QH | £4,946.00 - £5,359.00 Annually (Actual) Grade 6 Pro rata £4946 - £5359 (Full time equivalent £27710 - £30025) | Access Arrangements Coordinator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: access-arrangements-coordinator-wheatley-park-school
title: Access Arrangements Coordinator
employer: Wheatley Park School
location: Oxford, South East, OX33 1QH
region: Oxfordshire
salary: £4,946.00 - £5,359.00 Annually (Actual) Grade 6 Pro rata £4946 - £5359 (Full time equivalent £27710 - £30025)
closing_date: 2027-01-06T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/access-arrangements-coordinator-wheatley-park-school
hub_fingerprint: 31bc2444ada9700896d1c98cf5fa8b0964400e4b74a0859b031d2d762cac7282
---

---
action:
POSS | Teaching Vacancies | Shropshire | Telford, TF2 9TW | £27,898.00 - £29,810.00 Annually (Actual) | HR Co-ordinator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: hr-co-ordinator-learning-community-trust
title: HR Co-ordinator
employer: Learning Community Trust
location: Telford, TF2 9TW
region: Shropshire
salary: £27,898.00 - £29,810.00 Annually (Actual)
closing_date: 2027-01-11T12:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/hr-co-ordinator-learning-community-trust
hub_fingerprint: 001f6d0e747d6529d500cd5613bf3ba0673160c2c1a374cb257360d5d9dd4dcf
---

---
action:
POSS | Teaching Vacancies | Somerset | Radstock, South West, BA3 3NQ | £20,017 - £20,996 | Trust Estates Administration Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: trust-estates-administration-assistant
title: Trust Estates Administration Assistant
employer: Writhlington School
location: Radstock, South West, BA3 3NQ
region: Somerset
salary: £20,017 - £20,996
closing_date: 2027-01-03T23:59:59+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/trust-estates-administration-assistant
hub_fingerprint: 3b8971e3faa508cf40b2ffddc3307a5d43b5fcf948054159d3932cac9410cd45
---

---
action:
POSS | Teaching Vacancies | Suffolk | Ipswich, East of England, IP5 2PB | £26,016.00 - £29,071.00 Annually (FTE) The pro rata salary (15 hours, 39 weeks) is £8995.76 - £10,052 | Curriculum Support Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: curriculum-support-assistant-kesgrave-high-school-ipswich-suffolk
title: Curriculum Support Assistant
employer: Kesgrave High School
location: Ipswich, East of England, IP5 2PB
region: Suffolk
salary: £26,016.00 - £29,071.00 Annually (FTE) The pro rata salary (15 hours, 39 weeks) is £8995.76 - £10,052
closing_date: 2027-01-13T09:00:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/curriculum-support-assistant-kesgrave-high-school-ipswich-suffolk
hub_fingerprint: 03d7e229c5aa86ec830daa7b4ba839c9bad83203b71e94b510a4e273171671cc
---

---
action:
POSS | Teaching Vacancies | Suffolk | Woodbridge, IP13 0RP | £41,177.00 - £45,166.00 Annually (FTE) | Trust Finance Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: trust-finance-officer-east-anglian-schools-trust-ltd-woodbridge-not-recorded
title: Trust Finance Officer
employer: East Anglian Schools Trust Ltd
location: Woodbridge, IP13 0RP
region: Suffolk
salary: £41,177.00 - £45,166.00 Annually (FTE)
closing_date: 2027-01-31T23:59:00+00:00
reason: Office/finance salary over £40k
source_url: https://teaching-vacancies.service.gov.uk/jobs/trust-finance-officer-east-anglian-schools-trust-ltd-woodbridge-not-recorded
hub_fingerprint: fd13a469efeb8e09dced19e43a19452c39d5c594ec5d72c3cc3c6a67c2857e5d
---

---
action:
POSS | Teaching Vacancies | Surrey | Epsom, South East, KT18 7AD | £15,406.00 - £16,803.00 Annually (Actual) PS5 FTE range £28,769 - £30,819 | Attendance & Communications Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: attendance-communications-officer-st-martin-s-church-of-england-junior-school
title: Attendance & Communications Officer
employer: St Martin's Church of England Junior School
location: Epsom, South East, KT18 7AD
region: Surrey
salary: £15,406.00 - £16,803.00 Annually (Actual) PS5 FTE range £28,769 - £30,819
closing_date: 2027-01-12T09:00:00+00:00
reason: Borderline school administration title: communications officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/attendance-communications-officer-st-martin-s-church-of-england-junior-school
hub_fingerprint: fc3160d0dc1b227fc820421b621f9bc86ceaeb32b2308d8ef9a4379ca1d39bbe
---

---
action:
POSS | Teaching Vacancies | Surrey | Sunbury-on-Thames, South East, TW16 6LF | £24,570.00 - £26,730.00 Annually (Actual) P5 (FTE £28,700 to £31,224pa) | SEND Adminstrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: send-adminstrator-sunbury-manor-school
title: SEND Adminstrator
employer: Sunbury Manor School
location: Sunbury-on-Thames, South East, TW16 6LF
region: Surrey
salary: £24,570.00 - £26,730.00 Annually (Actual) P5 (FTE £28,700 to £31,224pa)
closing_date: 2027-01-10T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/send-adminstrator-sunbury-manor-school
hub_fingerprint: 93ed11e28449043f9160ecf646060c188ff04e7e7349aadc6abfae000a39e478
---

---
action:
POSS | Teaching Vacancies | Surrey | Weybridge, South East, KT13 8UZ | £34,659.00 - £36,943.00 Annually (FTE) Actual Salary: £9,786 - £10,430 per annum | Clerk to the Local Advisory Board
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: clerk-to-the-local-advisory-board-heathside-school
title: Clerk to the Local Advisory Board
employer: Heathside School
location: Weybridge, South East, KT13 8UZ
region: Surrey
salary: £34,659.00 - £36,943.00 Annually (FTE) Actual Salary: £9,786 - £10,430 per annum
closing_date: 2027-01-11T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/clerk-to-the-local-advisory-board-heathside-school
hub_fingerprint: c7fb60ce7a7fdcdad87821f1e3a36820257b62fa8d4d3945f147c6f686bcefb4
---

---
action:
POSS | Teaching Vacancies | Sussex | Crawley, South East, RH11 0DB | £35,934.72 - £39,317.98 Annually (Actual) Working 40 weeks per year (term time, plus two additional weeks), with salary paid in 12 equal monthly instalments, calculated over 46.2 weeks inclusive of annual leave. | Data and Admissions Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: data-and-admissions-officer-ifield-community-college
title: Data and Admissions Officer
employer: Ifield Community College
location: Crawley, South East, RH11 0DB
region: Sussex
salary: £35,934.72 - £39,317.98 Annually (Actual) Working 40 weeks per year (term time, plus two additional weeks), with salary paid in 12 equal monthly instalments, calculated over 46.2 weeks inclusive of annual leave.
closing_date: 2027-01-11T12:00:00+00:00
reason: Salary period needs verification
source_url: https://teaching-vacancies.service.gov.uk/jobs/data-and-admissions-officer-ifield-community-college
hub_fingerprint: f8320aacd5d985717fde06e096d7c2d5d5ca36d02fb15e341505fba2b7a24d61
---

---
action:
POSS | Teaching Vacancies | West Midlands - Black Country | Dudley, West Midlands, DY1 4AS | FTE Salary: £31,868 - £34,621 per annum | Payroll Officer - full time and part time considered
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: payroll-officer-full-time-and-part-time-considered
title: Payroll Officer - full time and part time considered
employer: Dudley College of Technology
location: Dudley, West Midlands, DY1 4AS
region: West Midlands - Black Country
salary: FTE Salary: £31,868 - £34,621 per annum
closing_date: 2027-01-03T23:59:00+00:00
reason: Part-time finance requires actual earnings/hours and qualification checks
source_url: https://teaching-vacancies.service.gov.uk/jobs/payroll-officer-full-time-and-part-time-considered
hub_fingerprint: 3989d3a1ba1dd7c5956d5091ccfdb325bc09d144fc0e288577a81a1c8ca2843f
---

---
action:
POSS | Teaching Vacancies | Wiltshire | Calne, SN11 0DS | £26,427.00 - £27,274.00 Annually (FTE) NJC Grade C Pt 5 - 7 | [261207] Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: 261207-finance-assistant
title: [261207] Finance Assistant
employer: Reach South Academy Trust
location: Calne, SN11 0DS
region: Wiltshire
salary: £26,427.00 - £27,274.00 Annually (FTE) NJC Grade C Pt 5 - 7
closing_date: 2027-01-17T23:59:00+00:00
reason: Part-time finance requires actual earnings/hours and qualification checks
source_url: https://teaching-vacancies.service.gov.uk/jobs/261207-finance-assistant
hub_fingerprint: de7265cd189942a82a5e464e86156588430a9dd4d9e4460b8da1dedee9c9b70a
---

---
action:
POSS | Teaching Vacancies | Wiltshire | Swindon, SN1 2LB | £31,525.00 - £35,570.00 Annually (Actual) | HR Operations Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: hr-operations-officer-7424ff98-38c4-4e1b-bc83-ac4e218ec756
title: HR Operations Officer
employer: The White Horse Federation
location: Swindon, SN1 2LB
region: Wiltshire
salary: £31,525.00 - £35,570.00 Annually (Actual)
closing_date: 2027-01-05T23:59:00+00:00
reason: Borderline school administration title: operations officer
source_url: https://teaching-vacancies.service.gov.uk/jobs/hr-operations-officer-7424ff98-38c4-4e1b-bc83-ac4e218ec756
hub_fingerprint: 5dd1d8bc9ea9b1641d8403660441d6d6f7d17a07418e108ca9eebecf3f608775
---

---
action:
POSS | Teaching Vacancies | Yorkshire - South | Barnsley, Yorkshire and the Humber, S70 2YW | Salary: £21,622per annum (£26,667 full time equivalent) Pay Award Pending | Work Placement Coordinator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: work-placement-coordinator-barnsley-college
title: Work Placement Coordinator
employer: Barnsley College
location: Barnsley, Yorkshire and the Humber, S70 2YW
region: Yorkshire - South
salary: Salary: £21,622per annum (£26,667 full time equivalent) Pay Award Pending
closing_date: 2027-01-03T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/work-placement-coordinator-barnsley-college
hub_fingerprint: 5bc94e82961df2d5296fe9635c736f6819ce551b53d0454af4438aa33a2b355c
---

---
action:
POSS | Teaching Vacancies | Yorkshire - South | Doncaster, Yorkshire and the Humber, DN12 3LZ | £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 14 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £22,215.66. | SEN Support Officer (SENSO) (7956)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: sen-support-officer-senso-7956-morley-place-academy
title: SEN Support Officer (SENSO) (7956)
employer: Morley Place Academy
location: Doncaster, Yorkshire and the Humber, DN12 3LZ
region: Yorkshire - South
salary: £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 14 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £22,215.66.
closing_date: 2027-01-08T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/sen-support-officer-senso-7956-morley-place-academy
hub_fingerprint: b18559bd5ed0356dd68c769f3a5efd5a41e5511c44986603eee384bc247c6a61
---

---
action:
POSS | Teaching Vacancies | Yorkshire - South | Sheffield, Yorkshire and the Humber, S5 8GN | Grade 3, SCP 5 to 6 (£26,428 to £26,846) | Admin Officer
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: admin-officer-meynell-nursery-primary-school-sheffield-south-yorkshire
title: Admin Officer
employer: Meynell Nursery & Primary School
location: Sheffield, Yorkshire and the Humber, S5 8GN
region: Yorkshire - South
salary: Grade 3, SCP 5 to 6 (£26,428 to £26,846)
closing_date: 2027-01-03T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/admin-officer-meynell-nursery-primary-school-sheffield-south-yorkshire
hub_fingerprint: 6fdbaeff145294f3cda511b6c46c294af905edb407478e55a8bbe9929f44035e
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Batley, WF17 0BJ | £14,749.00 Annually (Actual) Grade 7 | Governance Professional (X2 - Job Share)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: governance-professional-x2-job-share
title: Governance Professional (X2 - Job Share)
employer: Batley Multi Academy Trust
location: Batley, WF17 0BJ
region: Yorkshire - West
salary: £14,749.00 Annually (Actual) Grade 7
closing_date: 2027-01-11T09:00:00+00:00
reason: Borderline school administration title: governance professional
source_url: https://teaching-vacancies.service.gov.uk/jobs/governance-professional-x2-job-share
hub_fingerprint: fcc938989fdec0e21d2d6d5ce84fad13bfd074affa455aba75de288f991416a0
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Bradford, Yorkshire and the Humber, BD4 0LS | £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 12 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £23,156.51. | SEN Support Officer (SENSO) (8082)
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: sen-support-officer-senso-8082
title: SEN Support Officer (SENSO) (8082)
employer: Ryecroft Primary Academy
location: Bradford, Yorkshire and the Humber, BD4 0LS
region: Yorkshire - West
salary: £30,515.00 - £33,119.00 Annually (FTE) Grade F Points 12 to 19 (£30,515 to £33,119 Full Time Equivalent) subject to pro rata. The minimum actual pro rata salary per annum for this job starts at £23,156.51.
closing_date: 2027-01-01T23:59:00+00:00
reason: Administrative duties evidenced in description
source_url: https://teaching-vacancies.service.gov.uk/jobs/sen-support-officer-senso-8082
hub_fingerprint: 839bdbe3cdbfb32dbcaed6af043e04edccddc3a88759aaaa345019731b82321c
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Brighouse, Yorkshire and the Humber, HD6 3JT | £27,274.00 - £29,071.00 Annually (FTE) NJC Scale Points 7 – 11: £27,274- £29,071 per annum (FTE). The actual salary will be £18,853 - £20,095 per annum based on working 35 hours, term time only. | Finance Assistant
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-assistant-field-lane-primary-school
title: Finance Assistant
employer: Field Lane Primary School
location: Brighouse, Yorkshire and the Humber, HD6 3JT
region: Yorkshire - West
salary: £27,274.00 - £29,071.00 Annually (FTE) NJC Scale Points 7 – 11: £27,274- £29,071 per annum (FTE). The actual salary will be £18,853 - £20,095 per annum based on working 35 hours, term time only.
closing_date: 2027-01-10T23:59:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-assistant-field-lane-primary-school
hub_fingerprint: b642b14ad465d50f88aa0315701e02f7a2f0882a2dcd6a8fb325e80556684038
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Halifax, Yorkshire and the Humber, HX2 0BA | £24,231.00 - £25,828.00 Annually (Actual) Scale 4, SCP 7-11 (FTE £27,274 - £29,071), Term Time Plus 10 Days, 37 Hours Per Week | Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: administrator-e6314fd5-3a3c-4a98-97b2-f253750e23e8
title: Administrator
employer: The Halifax Academy
location: Halifax, Yorkshire and the Humber, HX2 0BA
region: Yorkshire - West
salary: £24,231.00 - £25,828.00 Annually (Actual) Scale 4, SCP 7-11 (FTE £27,274 - £29,071), Term Time Plus 10 Days, 37 Hours Per Week
closing_date: 2027-01-04T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/administrator-e6314fd5-3a3c-4a98-97b2-f253750e23e8
hub_fingerprint: c92ea3ff4a6ce40880fd716b8620a991715d37dffab65b692bb73d50358c0d49
---

---
action:
POSS | Teaching Vacancies | Yorkshire - West | Leeds, Yorkshire and the Humber, LS9 0JY | £13,475.00 - £14,618.00 Annually (Actual) Band C1. SCP 12 - 17 FTE: £29,542 - £32,046 per annum | Finance Administrator
source_key: teaching_vacancies
source: Teaching Vacancies
category: admin_service
source_job_id: finance-administrator-meadowfield-primary-school
title: Finance Administrator
employer: Meadowfield Primary School
location: Leeds, Yorkshire and the Humber, LS9 0JY
region: Yorkshire - West
salary: £13,475.00 - £14,618.00 Annually (Actual) Band C1. SCP 12 - 17 FTE: £29,542 - £32,046 per annum
closing_date: 2027-01-06T09:00:00+00:00
reason: Possible JobG8 duplicate requires review
source_url: https://teaching-vacancies.service.gov.uk/jobs/finance-administrator-meadowfield-primary-school
hub_fingerprint: 7480f6638947e7e5aed213ba704b71128e6cb276db1479de4c3c09aa3e769381
---

## NHS Jobs — 0 to review

_No new or changed human decisions required._
