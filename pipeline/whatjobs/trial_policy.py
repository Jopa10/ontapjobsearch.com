"""Advertiser-level commercial exclusions for the WhatJobs trial only."""
import re
import html

def trial_advertiser_excluded(name):
    key = re.sub(r'[^a-z0-9]+', '', html.unescape(str(name)).casefold())
    return key in {'placements24', 'glinc', 'whatjobsdirect'}


FULL_PUBLICATION = "FULL"
APPROVED_LIMITS = (250, 500, 750, FULL_PUBLICATION)


def parse_publication_limit(value):
    if value == FULL_PUBLICATION:
        return value
    if value in ("250", "500", "750"):
        return int(value)
    raise ValueError("explicit approved publication limit or FULL required")


def within_publication_limit(count, limit):
    return limit == FULL_PUBLICATION or count <= limit
