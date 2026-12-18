from datetime import date
from whatjobs.quality_gate import title_hold, eligibility_hold, description_hold, C
from whatjobs.compose_trial import compose_preview

DESCRIPTION='Our client seeks a practical office professional. You will support colleagues, maintain accurate records and help with routine administration. Responsible for accurate processing and supporting team operations.'
GEO=[('anglesey','North Wales - West'),('derby','Derbyshire'),('gosport','Hampshire'),('brighton','Sussex')]
def row(title,desc=DESCRIPTION,pay='35000',period='annual',employment='full-time'):
    return {C['title']:title,C['description']:desc,C['salary_min']:pay,C['salary_max']:pay,C['salary_period']:period,
            C['salary_additional']:'',C['employment_type']:employment}

def test_owner_exclusions_apply_across_families():
    for title in ('Digital Marketing Manager','Ecommerce Payments Manager','Performance Marketing Manager','Senior Content Strategist','German Speaking Credit Controller'):
        assert title_hold(title,DESCRIPTION),title
    assert title_hold('Credit Controller','Fluency in German and English is essential for this position.')
    assert not title_hold('Email Marketing Specialist',DESCRIPTION)

def test_regional_salary_and_normal_jobs():
    for title,pay,region in [('Remote Social Media Strategist','48000','Oxfordshire'),('Social Media Specialist','45000','Hampshire')]:
        r=row(title,pay=pay)
        assert eligibility_hold(r,region,'marketing',DESCRIPTION,'£'+pay+' per year',GEO)=='regional_salary_review'
    r=row('Social Media Specialist',pay='32000')
    assert not eligibility_hold(r,'Yorkshire - West','marketing',DESCRIPTION,'£32,000 per year',GEO)
    r=row('Email Marketing Specialist')
    assert not eligibility_hold(r,'Hampshire','marketing',DESCRIPTION,'£35,000 per year',GEO)
    r=row('Office Administrator - Part-Time',pay='15',period='hourly',employment='part-time')
    assert not eligibility_hold(r,'Sussex','admin_service',DESCRIPTION,'£15 per hour',GEO)

def test_quality_holds_mismatch_and_feed_junk():
    desc='Fee-Earning Employment Paralegal North Wales The Opportunity. TSR Legal is recruiting for a paralegal to join its team in Anglesey. '+DESCRIPTION
    r=row('Fee-Earning Employment Paralegal',desc,pay='')
    assert eligibility_hold(r,'Hampshire','legal_assistant_paralegal',desc,'Competitive',GEO) in ('declared_location_conflict','explicit_workplace_conflict')
    assert description_hold(DESCRIPTION+' xdjnayx')=='observed_feed_junk_marker'
    assert not description_hold(DESCRIPTION+' Proactivel...')
    assert not description_hold('Maintain office records and answer calls.')
    assert description_hold('')=='empty_description'
    assert description_hold(DESCRIPTION+' Please click on the apply button to read the full job description')=='truncated_description'
    assert not description_hold(DESCRIPTION)

def supplier(pid,place,desc,company='Placements24'):
    return dict(provider_id=pid,source='WhatJobs',title='Payroll Administrator',company=company,location=place,
        region='Test',category='Finance',description=desc,apply_url='https://example.org/'+pid,posted_date='2026-12-16',
        selection_approved=True,salary_hold=False)

def test_same_supplier_factual_and_template_variants_held_not_different_employers():
    desc='The vacancy is based in Brighton. '+' '.join('Process payroll records accurately maintain compliance and resolve employee questions promptly. Complete monthly payments and reconcile pension contributions. Support accurate reporting and tax records. Maintain sensitive information securely. Work alongside colleagues and ensure deadlines are met. Use payroll systems to calculate deductions and benefits. Update new starter records and prepare reconciliations.'.split())
    a=supplier('a','Brighton',desc)
    b=supplier('b','Brighton',desc+' Work in a supportive team.')
    c=supplier('c','Portsmouth',desc.replace('Brighton','Portsmouth'))
    d=supplier('d','Portsmouth',desc.replace('Brighton','Portsmouth'),'Different employer')
    # Existing content fingerprint can legitimately detect exact duplicates
    # irrespective of employer, so give the distinct employer distinct copy.
    d['description']=DESCRIPTION
    audit=[]
    rows,counts=compose_preview([], [a,b,c,d],active_scopes={('Test','Finance')},as_of=date(2026,12,16),limit=250,source_healthy=True,audit=audit)
    assert len(rows)==2
    assert len(audit)==2
    assert {x['matchedSource'] for x in audit}=={'WhatJobs'}
    assert any(x['reason']=='same_supplier_template_held' and x['similarityScore']>=.92 for x in audit)
    # The retained representative can be in either town, in which case both
    # others correctly match its near-identical template. Separately assert
    # the factual hold when only same-town variants are present.
    town_audit=[]
    same_town,_=compose_preview([], [a,b],active_scopes={('Test','Finance')},as_of=date(2026,12,16),limit=250,source_healthy=True,audit=town_audit)
    assert len(same_town)==1 and len(town_audit)==1
    assert town_audit[0]['matchType'] in ('factual','exact_content')

def test_candidate_funded_training_is_not_a_vacancy():
    title='HR Administrator Placement Programme – No Experience Needed'
    desc='This is a self-funded programme that leads to employment, fees apply. Complete the programme and get a job, or get your course fees back.'
    assert title_hold(title,desc)=='candidate_funded_training_programme'
    assert title_hold('Trainee Accounts Assistant','Training course fees apply. Access recruitment support after training.')=='candidate_funded_training_programme'
    assert title_hold('Junior Administrator','You must pay for your own training before joining the programme.')=='candidate_funded_training_programme'
    assert title_hold(title,'This is a self-<b>funded</b> programme; fees apply.')=='candidate_funded_training_programme'
    for title,desc in [
        ('Junior Content Creator Apprentice','Paid apprenticeship; employer-funded training and no fees apply. '+DESCRIPTION),
        ('Trainee Office Administrator','Employer pays all course fees. No training fees apply. We will pay for your training. '+DESCRIPTION),
        ('Video Editor - Promotional Content','Produce promotional video for social media campaigns. '+DESCRIPTION),
        ('Creative Content Producer','Collaborate with marketing teams on campaigns and brand messaging. '+DESCRIPTION),
        ('Content Writer','Write marketing materials and SEO website copy. '+DESCRIPTION),
    ]:
        assert not title_hold(title,desc),title


def test_trial_commercial_exclusions():
    from whatjobs.trial_policy import trial_advertiser_excluded
    for name in ('Placements24','Placements 24','PLACEMENTS-24','GL Inc','GL, Inc.'):
        assert trial_advertiser_excluded(name),name
    for name in ('GL Recruitment','Other advertiser','Example Ltd'):
        assert not trial_advertiser_excluded(name),name
