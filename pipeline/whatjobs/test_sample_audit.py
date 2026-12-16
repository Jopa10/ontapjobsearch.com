from whatjobs.sample_audit import sample_audit
def test_near_title_sample_records_review_without_mutating_selection():
    text='Process invoices reconcile accounts maintain accurate ledgers support the finance team reporting and expenses. '*6
    primary=[dict(job_id='jobg8-fixture',source='JobG8',title='Senior Accounts Assistant',company='Example Ltd',location='Leeds',description=text)]
    selected=[dict(job_id='whatjobs-'+'1'*64,provider_id='a',source='WhatJobs',title='Accounts Assistant',company='Example',location='Leeds',description=text)]
    before=[dict(x) for x in selected]
    audit=[]
    assert sample_audit(primary,selected,audit)=={'sampled':1,'additional_review_flags':1}
    assert selected==before and audit[0]['decision']=='review' and audit[0]['matchedId']=='jobg8-fixture'
    assert sample_audit(primary,selected,audit)['additional_review_flags']==0
