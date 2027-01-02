from datetime import date
from scripts.shared_family_selection import non_vacancy_hold, strip_feed_junk
from scripts.shared_selection_policy import family_salary_hold
from scripts.service_admin_pipeline_core import COL as C, clean_description
import pandas as pd
from whatjobs.compose_trial import compose_preview

DESCRIPTION='Our client seeks a practical office professional. You will support colleagues, maintain accurate records and help with routine administration. Responsible for accurate processing and supporting team operations.'
GEO=[('anglesey','North Wales - West'),('derby','Derbyshire'),('gosport','Hampshire'),('brighton','Sussex')]
def row(title,desc=DESCRIPTION,pay='35000',period='annual',employment='full-time'):
    return {C['title']:title,C['description']:desc,C['salary_min']:pay,C['salary_max']:pay,C['salary_period']:period,
            C['salary_additional']:'',C['employment_type']:employment}

def test_regional_salary_and_normal_jobs():
    for title,pay,region in [('Remote Social Media Strategist','48000','Oxfordshire'),('Social Media Specialist','45000','Hampshire')]:
        r=row(title,pay=pay)
        assert family_salary_hold(pd.Series(r),region,'marketing','£'+pay+' per year')=='regional_salary_review'
    r=row('Social Media Specialist',pay='32000')
    assert not family_salary_hold(pd.Series(r),'Yorkshire - West','marketing','£32,000 per year')
    r=row('Email Marketing Specialist')
    assert not family_salary_hold(pd.Series(r),'Hampshire','marketing','£35,000 per year')
    r=row('Office Administrator - Part-Time',pay='15',period='hourly',employment='part-time')
    assert not family_salary_hold(pd.Series(r),'Sussex','admin_service','£15 per hour')

def test_feed_marker_cleanup_keeps_valid_job():
    assert clean_description(DESCRIPTION+' xdjnayx')==clean_description(DESCRIPTION)
    assert clean_description(DESCRIPTION+' xwwtmva')==clean_description(DESCRIPTION)
    assert strip_feed_junk(DESCRIPTION+' Proactivel...')==DESCRIPTION+' Proactivel...'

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
    assert non_vacancy_hold(title,desc,'Example')=='candidate_funded_training_programme'
    assert non_vacancy_hold('Trainee Accounts Assistant','Training course fees apply. Access recruitment support after training.','Example')=='candidate_funded_training_programme'
    assert non_vacancy_hold('Junior Administrator','You must pay for your own training before joining the programme.','Example')=='candidate_funded_training_programme'
    assert non_vacancy_hold(title,'This is a self-<b>funded</b> programme; fees apply.','Example')=='candidate_funded_training_programme'
    for title,desc in [
        ('Junior Content Creator Apprentice','Paid apprenticeship; employer-funded training and no fees apply. '+DESCRIPTION),
        ('Trainee Office Administrator','Employer pays all course fees. No training fees apply. We will pay for your training. '+DESCRIPTION),
        ('Video Editor - Promotional Content','Produce promotional video for social media campaigns. '+DESCRIPTION),
        ('Creative Content Producer','Collaborate with marketing teams on campaigns and brand messaging. '+DESCRIPTION),
        ('Content Writer','Write marketing materials and SEO website copy. '+DESCRIPTION),
    ]:
        assert not non_vacancy_hold(title,desc,'Example'),title


def test_trial_commercial_exclusions():
    from whatjobs.trial_policy import trial_advertiser_excluded
    for name in ('Placements24','Placements 24','PLACEMENTS-24','GL Inc','GL, Inc.','WhatJobs Direct','WHATJOBS-DIRECT','WhatJobsDirect',' WhatJobs  Direct '):
        assert trial_advertiser_excluded(name),name
    for name in ('GL Recruitment','Other advertiser','Example Ltd','WhatJobs','WhatJobs Direct Recruitment'):
        assert not trial_advertiser_excluded(name),name


def test_one_bad_vacancy_withholds_every_placement_but_keeps_valid_inventory():
    good = supplier("good", "Brighton", DESCRIPTION, "Different employer")
    bad = supplier("bad", "Portsmouth", DESCRIPTION, "Different employer")
    bad["company"] = ""
    rows, counts = compose_preview([], [good, bad], active_scopes={("Test", "Finance")},
        as_of=date(2026,12,16), limit=250, source_healthy=True)
    assert len(rows) == 1
    assert rows[0]["provider_id"] == "good"
    assert counts["invalid_or_unapproved"] == 1
    assert not counts.get("source_isolated")


def test_systemic_invalid_rows_still_isolate_supplier():
    bad = supplier("bad", "Portsmouth", DESCRIPTION, "")
    rows, counts = compose_preview([], [bad, {**bad, "provider_id": "bad2"}],
        active_scopes={("Test", "Finance")}, as_of=date(2026,12,16),
        limit=250, source_healthy=True)
    assert rows == []
    assert counts["source_isolated"] == 1
