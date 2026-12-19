"""Final conservative eligibility checks for WhatJobs trial only.

Family discovery is not permission to publish. Reuse the existing owner salary,
language and title rules; hold ambiguous provider data rather than changing
JobG8 policy or fabricating facts.
"""
import html
import re
import pandas as pd
from scripts import service_admin_pipeline_core as admin
from scripts.pipeline_refinement import assess_salary
from scripts.shared_selection_policy import salary_backed_title, operational_title_family, salary_allows_seniority_evaluation
from scripts.customer_sales_production_refine import location_conflict, canonical_region

THRESHOLDS=admin.SALARY_THRESHOLDS
C=admin.COL
SENIOR_MANAGER=re.compile(r'\b(?:senior|manager|director|head of|chief)\b',re.I)
PAYMENTS_SPECIALIST=re.compile(r'\bpayments?\s+(?:manager|specialist|lead|strategist)\b',re.I)
BAD_FEED_TEXT=re.compile(r'\b(?:xdjnayx|xwwtmva)\b',re.I)
SNIPPET=re.compile(r'please click on the apply button to read the full job description|considering applying for this job\s+do not delay',re.I)

# Candidate-funded training adverts are not actual vacancies. Match explicit
# candidate payment in a training context; do not exclude ordinary paid apprenticeships.
TRAINING_CONTEXT=re.compile(r'\b(?:training|course|programme|program|bootcamp|qualification|tuition)\b',re.I)
CANDIDATE_PAYMENT=re.compile(r'\b(?:self[-\s]funded|(?:candidate|learner|student)[-\s]funded|(?<!no )(?<!zero )(?:course|training|tuition) fees (?:apply|are payable|must be paid)|(?:you (?:must|will need to|are required to)|candidates? (?:must|will need to)) (?:pay|cover|fund) (?:for )?(?:your own|your|their own|their) (?:training|course|tuition|qualification)|(?:spread|finance) the cost of your (?:training|course)|(?:course|training) fees back)\b',re.I)
GENERIC_FEE=re.compile(r'(?<!no )(?<!zero )(?<!no course )(?<!no training )(?<!no tuition )\bfees apply\b',re.I)

def candidate_funded_training(title,description):
    plain=re.sub(r'\s+',' ',re.sub(r'<[^>]*>',' ',html.unescape(title+' '+description))).strip()
    return bool(TRAINING_CONTEXT.search(plain) and (CANDIDATE_PAYMENT.search(plain) or (TRAINING_CONTEXT.search(title) and GENERIC_FEE.search(plain))))

def title_hold(title,description,row=None,region=''):
    override=False
    salary_seniority=False
    if row is not None:
        pay=assess_salary(salary_min=row[C['salary_min']],salary_max=row[C['salary_max']],salary_period=admin.normalise_salary_period(pd.Series(row)),salary_text=admin.build_salary_details(pd.Series(row))[0],region=region,thresholds=THRESHOLDS,family='admin_service')
        threshold=max(40000,pay.review_threshold_gbp) if operational_title_family(title)=='finance_accounts' else pay.review_threshold_gbp
        override=not pay.corrupt and salary_backed_title(title,pay.annual_lower_gbp,pay.annual_upper_gbp,threshold)
        salary_seniority=bool(region) and salary_allows_seniority_evaluation(title,pay)
    if candidate_funded_training(title,description):
        return 'candidate_funded_training_programme'
    hits=admin.absolute_hard_fail_hits(admin.normalise_title_for_register(title))
    if override and operational_title_family(title)=='finance_accounts':
        hits=[h for h in hits if h!='accountant/accountancy senior role']
    if hits:
        return 'owner_absolute_title_exclusion'
    if admin.LANGUAGE_REQUIRED_DESCRIPTION_RE.search(description):
        return 'mandatory_language'
    # Salary-backed titles may enter normal shared family evaluation. Other
    # supplier quality and occupational checks remain unchanged.
    if SENIOR_MANAGER.search(title) and not (override or salary_seniority):
        return 'seniority_or_management_review'
    if PAYMENTS_SPECIALIST.search(title):
        return 'specialist_payments_role'
    return ''

def description_hold(description):
    plain=re.sub(r'\s+',' ',description).strip()
    if not plain: return 'empty_description'
    # These are observed syndicated junk markers or explicit incomplete adverts.
    # Withhold the variant, do not rewrite the employer's description.
    if BAD_FEED_TEXT.search(plain): return 'observed_feed_junk_marker'
    if SNIPPET.search(plain): return 'truncated_description'
    return ''

def geographic_hold(title,description,region,lookup):
    conflict=location_conflict(title,description,region,lookup)
    if conflict: return 'declared_location_conflict'
    opening=re.sub(r'\s+',' ',description).casefold()[:700]
    target=canonical_region(region).casefold()
    # Explicit base/team-location language only; ordinary mentions of client
    # territory, qualifications or travel elsewhere are not sufficient.
    for place,mapped in lookup:
        if canonical_region(mapped).casefold()==target: continue
        if re.search(r'\b(?:based|located|work(?:ing)?|join (?:its|their|our) team)\s+in\s+(?:the\s+)?'+re.escape(place)+r'\b',opening):
            return 'explicit_workplace_conflict'
    if 'north wales' not in target and (re.search(r'\b(?:team|based|located)\s+in\s+anglesey\b',opening) or re.search(r'\bparalegal\s+north wales\b',opening)):
        return 'explicit_workplace_conflict'
    return ''

def salary_hold(row,region,category,salary_text):
    title=row[C['title']]
    period=admin.normalise_salary_period(pd.Series(row))
    salary=assess_salary(salary_min=row[C['salary_min']],salary_max=row[C['salary_max']],
        salary_period=period,salary_text=salary_text,region=region,thresholds=THRESHOLDS,family='admin_service')
    if salary.corrupt or salary.status=='unassessed': return 'unreliable_salary'
    if salary.annual_upper_gbp is not None and salary.annual_upper_gbp>50000: return 'hard_salary_max'
    # The owner permits genuine salary ranges whose lower bound is within
    # policy. Preserve existing part-time finance actual-earnings handling.
    part,stat,_,_=admin.assess_part_time_finance(title=title,employment_type=row[C['employment_type']],
        description=row[C['description']],salary_period=period,salary_text=salary_text,salary_assessment=salary)
    if part: return '' if stat=='ok' else 'part_time_salary_review'
    if salary.status=='missing': return ''
    if operational_title_family(title)=='finance_accounts' and salary_backed_title(title,salary.annual_lower_gbp,salary.annual_upper_gbp,max(40000,salary.review_threshold_gbp)): return ''
    status,_,hard=admin.owner_title_salary_rule(title,salary.annual_upper_gbp,salary.annual_lower_gbp)
    if hard or status in ('exclude','review'): return 'owner_title_salary_review'
    if status=='ok': return ''
    if salary.review_required: return 'regional_salary_review'
    return ''

def eligibility_hold(row,region,category,description,salary_text,lookup):
    title=row[C['title']]
    return (title_hold(title,description,row,region) or description_hold(description)
        or geographic_hold(title,description,region,lookup)
        or ('mandatory_professional_qualification' if category=='finance_accounts' and admin.MANDATORY_PROFESSIONAL_QUALIFICATION_RE.search(description) else '')
        or salary_hold(row,region,category,salary_text))
