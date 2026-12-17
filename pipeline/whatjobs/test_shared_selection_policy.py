import pytest
from scripts.shared_selection_policy import (
    listing_date_allowed, add_unambiguous_geo_aliases, mapped_place,
    salary_backed_title, duplicate_provider_decision,
)
from scripts import finance_accounts_pipeline as finance
from scripts.jobg8_title_policy import is_jobg8_accountant_title
from whatjobs.quality_gate import title_hold, description_hold, C
from whatjobs.compose_trial import validate
from datetime import date

DESC = "Process invoices, reconcile ledgers and support the accounts department. Maintain accurate records and respond to supplier questions."

@pytest.mark.parametrize("title", ["Accounts Payable Specialist","Accounts Payable Supervisor","Accounts Payable Team Leader","Accounts Semi-Senior","Accounts Senior","Accounts Technician","Bookkeeper & Accounts Preparation Accountant"])
def test_salary_backed_finance_both_suppliers(title):
    assert finance.classify(title,DESC,"annual",30000,35000,region="London")[0],title
    row={C["salary_min"]:"30000",C["salary_max"]:"35000",C["salary_period"]:"annual",C["salary_additional"]:""}
    assert not title_hold(title,DESC,row,"London")
    assert not is_jobg8_accountant_title({"title":title,"source":"JobG8","salary_text":"£30,000 - £35,000 per year","region":"London"})
    assert not finance.classify(title,DESC,"annual",55000,60000,region="London")[0]
    assert not finance.classify(title,DESC+" ACCA qualification is essential.","annual",30000,35000,region="London")[0]

def test_not_wholesale_senior_release():
    assert not salary_backed_title("Finance Director",30000,35000)
    assert not salary_backed_title("Accounts Senior",None,None)
    assert not salary_backed_title("Accounts Senior",30000,51000)
    assert not salary_backed_title("Accounts Senior",45000,49000)
    assert title_hold("Senior Content Strategist",DESC)
    assert is_jobg8_accountant_title({"title":"Accounts Senior","source":"JobG8","salary_text":""})
    assert is_jobg8_accountant_title({"title":"Financial Accountant","source":"JobG8","salary_text":"£30,000 per year"})

def test_geo_and_age_and_repeated_ids():
    a,b=add_unambiguous_geo_aliases({"st. andrews":"Fife","bexhill-on-sea":"Sussex","st. ives":"Cornwall"},{"st ives":"Cambridgeshire"})
    assert mapped_place(a,"Saint Andrews")=="Fife"
    assert mapped_place(a,"bexhill on sea")=="Sussex"
    assert "st ives" not in a
    assert listing_date_allowed("2026-12-03","2026-12-17")
    assert not listing_date_allowed("2026-12-02","2026-12-17")
    assert not listing_date_allowed("2026-12-18","2026-12-17")
    assert listing_date_allowed("","2026-12-17")
    assert duplicate_provider_decision("a","a")=="identical"
    assert duplicate_provider_decision("a","b")=="conflicting"
    assert not description_hold(DESC[:45]+"...")
    assert description_hold("xdjnayx")=="observed_feed_junk_marker"

def test_composer_retains_14_day_listing_only_if_open():
    r=dict(provider_id="fixture",source="WhatJobs",title="Accounts Assistant",company="Example",location="Leeds",region="Yorkshire - West",category="Finance",description=DESC,apply_url="https://example.org/job",posted_date="2026-12-03",selection_approved=True,salary_hold=False)
    validate(r,{("Yorkshire - West","Finance")},date(2026,12,17))
    with pytest.raises(ValueError,match="outside fresh"): validate({**r,"posted_date":"2026-12-02"},{("Yorkshire - West","Finance")},date(2026,12,17))
    with pytest.raises(ValueError,match="expired"): validate({**r,"closing_date":"2026-12-16"},{("Yorkshire - West","Finance")},date(2026,12,17))
