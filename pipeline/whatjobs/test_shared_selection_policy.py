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

def test_explicit_salary_fields_both_suppliers():
    from scripts.shared_selection_policy import explicit_salary_fields
    from scripts.pipeline_refinement import assess_salary,load_salary_thresholds
    phrase="£13 - £14 per hour"
    assert explicit_salary_fields(phrase,phrase)==("13","14","hourly")
    assert explicit_salary_fields("Up to £13.99 per hour","Up to £13.99 per hour")==("","13.99","hourly")
    assert explicit_salary_fields("£30,000 OTE","£30,000 OTE")[2]==""
    assert explicit_salary_fields(phrase,"£20 per hour")[2]==""
    p=assess_salary(salary_min=phrase,salary_max=phrase,salary_period="",salary_text="",region="London",thresholds=load_salary_thresholds())
    assert p.annual_lower_gbp==25350 and p.annual_upper_gbp==27300
    assert assess_salary(salary_min=phrase,salary_max=phrase,salary_period="annual",salary_text="",region="London",thresholds=load_salary_thresholds()).corrupt

def test_jobg8_adapter_keeps_one_same_reference_and_quarantines_conflicts(tmp_path):
    from scripts.jobg8_xml_adapter import convert,REQUIRED
    from openpyxl import load_workbook
    from xml.etree import ElementTree as ET
    import zipfile
    root=ET.Element("Jobs")
    def append(i,title="Administrator"):
        row=ET.SubElement(root,"Job")
        for key in REQUIRED:
            k=key.split("/")[-1]
            ET.SubElement(row,k).text=i if k=="DisplayReference" else title if k=="Position" else "fixture"
    for n in range(100): append(str(n))
    append("0")
    append("1","Conflicting title")
    source=tmp_path/"feed.zip"; result=tmp_path/"feed.xlsx"
    with zipfile.ZipFile(source,"w") as z:z.writestr("Jobs.xml",ET.tostring(root))
    assert convert(source,result,100,200)==99
    wb=load_workbook(result,read_only=True)
    rows=list(wb.active.values); header=rows[0]; ids=[r[header.index("/Job/DisplayReference")] for r in rows[1:]]
    assert ids.count("0")==1 and "1" not in ids and len(ids)==99
    wb.close()


def test_pay_ceiling_remains_a_ceiling_in_display():
    import pandas as pd
    from scripts import service_admin_pipeline_core as core
    row=pd.Series({core.COL['salary_min']:'',core.COL['salary_max']:'13.99',core.COL['salary_period']:'hourly', '/Job/SalaryIsCeiling':'true'})
    assert core.build_salary_details(row)[0]=='Up to £13.99 per hour'
