"""Supplier-neutral vacancy eligibility; adapters only normalise their feeds.

The existing family classifiers and common salary rules are the authority.
No supplier name or commercial exception belongs here.
"""
import re
from html import unescape

JUNK_MARKER = re.compile(r"\b(?:xdjnayx|xwwtmva)\b", re.I)
TRAINING_CONTEXT = re.compile(r"\b(?:training|course|programme|program|bootcamp|qualification|tuition)\b", re.I)
CANDIDATE_PAYMENT = re.compile(r"\b(?:self[-\s]funded|(?:candidate|learner|student)[-\s]funded|(?<!no )(?<!zero )(?:course|training|tuition) fees (?:apply|are payable|must be paid)|(?:you (?:must|will need to|are required to)|candidates? (?:must|will need to)) (?:pay|cover|fund) (?:for )?(?:your own|your|their own|their) (?:training|course|tuition|qualification)|(?:spread|finance) the cost of your (?:training|course)|(?:course|training) fees back)\b", re.I)
GENERIC_FEE = re.compile(r"(?<!no )(?<!zero )(?<!no course )(?<!no training )(?<!no tuition )\bfees apply\b", re.I)

def strip_feed_junk(text):
    """Remove only the two known standalone syndication markers, not the advert."""
    return JUNK_MARKER.sub("", str(text or ""))

def non_vacancy_hold(title, description, advertiser):
    """Reject paid participation and candidate-funded courses for either feed."""
    title = unescape(str(title or ""))
    description = unescape(str(description or ""))
    plain = re.sub(r"\s+", " ", re.sub(r"<[^>]*>", " ", title+" "+description)).strip()
    if TRAINING_CONTEXT.search(plain) and (CANDIDATE_PAYMENT.search(plain) or (TRAINING_CONTEXT.search(title) and GENERIC_FEE.search(plain))):
        return "candidate_funded_training_programme"
    key = re.sub(r"[^\w]+", "", str(advertiser or "").casefold())
    if key in {"afginc", "apexfocusgroup", "apexfocusgroupinc"}:
        return "research_participation_advertiser"
    title = title.casefold()
    description = description.casefold()
    if re.search(r"\b(?:panell?ist|survey taker|paid survey participant|focus group participant|market research participant)\b", title):
        return "paid_research_participation"
    if re.search(r"\b(?:market research panel|focus group|paid survey|consumer insights panel)\b", title) and (re.search(r"\b(?:welcome|ideal for|work at home|work from home|participan\w*|paid panel)\b", title) or (re.search(r"\b(?:participat\w*|take part|share your opinions)\b", description) and re.search(r"\b(?:studies|research sessions|product testing|focus groups|compensation)\b", description))):
        return "paid_research_participation"
    return ""

def family_candidate_decision(row, region, category, classifier, config, *, conflict_check=None, salary_review_ids=frozenset()):
    """One decision path for Finance, Legal and Marketing, for either source.

    Return the existing classifier reason on success, or an auditable hold.
    Geographic mapping, LIVE scope, dates and publication identity are handled
    before/after this routine by the adapters, not by a second title selector.
    """
    from . import service_admin_pipeline_core as admin
    from .shared_selection_policy import family_salary_hold
    from .jobg8_family_discovery import norm
    import pandas as pd
    c = admin.COL
    title = norm(row.get(c["title"], ""))
    description = norm(row.get(c["description"], ""))
    hold = non_vacancy_hold(title, description, row.get(c["advertiser_name"], ""))
    if hold:
        return False, hold
    if not title or not description:
        return False, "missing title or description"
    ok, reason = classifier(title, description, norm(row.get(c["salary_period"], "")),
                            row.get(c["salary_min"], ""), row.get(c["salary_max"], ""),
                            config, region=region)
    if not ok:
        # Only occupational title-boundary holds may receive a second look.
        # All other classifier decisions (salary, training, qualifications,
        # etc.) and all downstream quality checks remain binding.
        from .description_led_early_career import description_led_reason
        occupational_holds = {
            "outside frozen Accounts & Finance Operations boundary",
            "accountant title outside approved operational or early-career boundary",
            "specialist/senior title boundary",
            "outside frozen Legal family boundary",
            "outside frozen Marketing candidate boundary",
            "outside frozen Marketing family boundary",
            "ambiguous title lacks substantive Marketing delivery evidence",
        }
        alternative = (description_led_reason(title, description, category)
                       if reason in occupational_holds else "")
        if not alternative:
            return False, "classifier:"+str(reason)
        reason = alternative
    if conflict_check is not None and conflict_check(title, description, region):
        return False, "location_conflict"
    if norm(row.get(c["job_id"], "")) in salary_review_ids:
        return False, "salary_review_hold"
    normalized = row if isinstance(row, pd.Series) else pd.Series(row)
    salary_text, _ = admin.build_salary_details(normalized)
    hold = family_salary_hold(normalized, region, category, salary_text)
    if hold:
        return False, "quality:"+hold
    return True, reason
