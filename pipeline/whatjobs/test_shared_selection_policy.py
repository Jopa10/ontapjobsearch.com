import pytest
from scripts.shared_selection_policy import (
    listing_date_allowed, add_unambiguous_geo_aliases, mapped_place,
    salary_backed_title, duplicate_provider_decision,
)
from scripts import finance_accounts_pipeline as finance
from scripts.jobg8_title_policy import is_jobg8_accountant_title
from scripts.shared_family_selection import strip_feed_junk
from scripts.service_admin_pipeline_core import COL as C
from whatjobs.compose_trial import validate
from datetime import date

DESC = "Process invoices, reconcile ledgers and support the accounts department. Maintain accurate records and respond to supplier questions."

@pytest.mark.parametrize("title", ["Accounts Payable Specialist","Accounts Payable Supervisor","Accounts Payable Team Leader","Accounts Semi-Senior","Accounts Senior","Accounts Technician","Bookkeeper & Accounts Preparation Accountant"])
def test_salary_backed_finance_both_suppliers(title):
    assert finance.classify(title,DESC,"annual",30000,35000,region="London")[0],title
    row={C["salary_min"]:"30000",C["salary_max"]:"35000",C["salary_period"]:"annual",C["salary_additional"]:""}
    assert not is_jobg8_accountant_title({"title":title,"source":"JobG8","salary_text":"£30,000 - £35,000 per year","region":"London"})
    assert not finance.classify(title,DESC,"annual",55000,60000,region="London")[0]
    assert not finance.classify(title,DESC+" ACCA qualification is essential.","annual",30000,35000,region="London")[0]

def test_not_wholesale_senior_release():
    assert not salary_backed_title("Finance Director",30000,35000)
    assert not salary_backed_title("Accounts Senior",None,None)
    assert not salary_backed_title("Accounts Senior",30000,51000)
    assert not salary_backed_title("Accounts Senior",45000,49000)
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
    assert strip_feed_junk(DESC[:45]+"...")==DESC[:45]+"..."
    assert strip_feed_junk("xdjnayx")==""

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


@pytest.mark.parametrize("phrase,lo,hi", [
    ("£13.02 per hour","13.02","13.02"),
    ("£15 - £20 per hour + Benefits","15","20"),
    ("From £14.24 to £14.25 per hour","14.24","14.25"),
    ("£13 per hour + None","13","13"),
    ("Pay: £15.10 per hour","15.10","15.10"),
    ("£17.28 hourly rate","17.28","17.28"),
    ("£13 - £14 per hour","13","14"),
    ("Up to £13.99 per hour","","13.99"),
])
def test_explicit_gbp_phrase_salary_parity(phrase,lo,hi,monkeypatch):
    from pathlib import Path
    import pandas as pd
    from scripts.shared_selection_policy import explicit_salary_fields
    from scripts.pipeline_refinement import assess_salary,load_salary_thresholds
    from scripts import service_admin_pipeline_core as core
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parent))
    from whatjobs.select_trial import salary_basis
    # JobG8 receives original field(s), WhatJobs receives normalized endpoints.
    assert explicit_salary_fields(phrase,phrase)==(lo,hi,"hourly")
    period,basis=salary_basis(lo,hi,{"hourly"},"",verify_description_amount=True)
    assert (period,basis)==("hourly","structured_confirmed")
    common=dict(salary_text="",region="London",thresholds=load_salary_thresholds())
    raw=assess_salary(salary_min=phrase,salary_max=phrase,salary_period="",**common)
    normalized=assess_salary(salary_min=lo,salary_max=hi,salary_period=period,**common)
    assert raw==normalized
    assert raw.annual_lower_gbp==pytest.approx(float(lo or hi)*1950)
    assert raw.annual_upper_gbp==pytest.approx(float(hi)*1950)
    assert assess_salary(salary_min=phrase,salary_max=phrase,salary_period="annual",**common).corrupt
    row=pd.Series({core.COL["salary_min"]:phrase,core.COL["salary_max"]:phrase,
                   core.COL["salary_period"]:"",core.COL["salary_additional"]:""})
    assert core.build_salary_details(row)[0].endswith(" per hour")
    assert core.build_salary_details(row)[0].startswith("Up to ") == (not lo)


@pytest.mark.parametrize("phrase", [
    "£15.5 - £16.0 per hour + Salary up to £29000",
    "£15 per hour + £500 per week",
    "£30,000 OTE","USD 25000","£250","£20 - £15 per hour",
    "From £13.33 per hour","£15 per hour + commission","£15 per hour + bonus",
])
def test_malformed_or_ambiguous_phrase_stays_uninterpreted(phrase,monkeypatch):
    from pathlib import Path
    from scripts.shared_selection_policy import explicit_salary_fields
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parent))
    from whatjobs.select_trial import salary_basis
    assert explicit_salary_fields(phrase,phrase)==(phrase,phrase,"")
    assert salary_basis(phrase,phrase,set(),"")[0]==""


def test_gbp_phrase_conflict_and_hard_ceiling(monkeypatch):
    from pathlib import Path
    from scripts.shared_selection_policy import explicit_salary_fields,family_salary_ceiling_exceeded
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parent))
    from whatjobs.select_trial import salary_basis
    assert explicit_salary_fields("£13 per hour","£20 per hour")[2]==""
    assert explicit_salary_fields("13000","15000")==("13000","15000","")
    assert salary_basis("13","13",{"hourly"},"Salary £20 per hour",verify_description_amount=True)==("","description_amount_mismatch")
    assert salary_basis("13","13",{"hourly"},"Salary £26,000 per year",verify_description_amount=True)[0]==""
    assert salary_basis("13","13",{"hourly"},"Salary £13 per hour",verify_description_amount=True)[0]=="hourly"
    assert family_salary_ceiling_exceeded("","","£35 per hour","£35 per hour")
    assert not family_salary_ceiling_exceeded("","","£13 per hour","£13 per hour")


@pytest.mark.parametrize("phrase,lo,hi,period", [
    ("&pound;25000 - &pound;28000/annum", "25000", "28000", "annual"),
    ("&pound;16.75/hour", "16.75", "16.75", "hourly"),
    ("&#163;230 - &#163;250/day", "230", "250", "daily"),
    ("£600 - £800/week", "600", "800", "weekly"),
    ("&pound;2500/month", "2500", "2500", "monthly"),
    ("Up to &pound;13.99/hour", "", "13.99", "hourly"),
    ("&pound;13.50 - &pound;15.50/hour + Benefits", "13.50", "15.50", "hourly"),
])
def test_whatjobs_encoded_and_slash_pay(phrase,lo,hi,period):
    from whatjobs.select_trial import whatjobs_salary_fields, salary_basis
    assert whatjobs_salary_fields(phrase,phrase)==(lo,hi,period)
    assert salary_basis(lo,hi,{period},"",verify_description_amount=True)==(period,"structured_confirmed")


@pytest.mark.parametrize("phrase", [
    "&pound;15/hour + commission", "&pound;15/hour + £500/week",
    "&pound;20 - &pound;15/hour", "&pound;15/hour 12 hrs a day",
    "&pound;30000 OTE", "USD 25000/year",
])
def test_whatjobs_slash_pay_retains_malformed_holds(phrase):
    from whatjobs.select_trial import whatjobs_salary_fields, salary_basis
    lo,hi,period=whatjobs_salary_fields(phrase,phrase)
    assert period==""
    assert salary_basis(lo,hi,set(),"")[0]==""


def test_whatjobs_slash_pay_preserves_conflict_and_numeric_fields():
    from whatjobs.select_trial import whatjobs_salary_fields, salary_basis
    assert whatjobs_salary_fields("25000","30000")==("25000","30000","")
    assert whatjobs_salary_fields("&pound;15/hour","&pound;20/hour")[2]==""
    lo,hi,period=whatjobs_salary_fields("&pound;13/hour","&pound;13/hour")
    assert salary_basis(lo,hi,{period},"Salary £20/hour",verify_description_amount=True)[0]==""
    assert salary_basis(lo,hi,{period},"Salary £26000/annum",verify_description_amount=True)[0]==""
    assert salary_basis(lo,hi,{period},"Salary £13/hour",verify_description_amount=True)==("hourly","structured_confirmed")
