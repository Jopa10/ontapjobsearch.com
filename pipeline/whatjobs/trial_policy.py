"""Advertiser-level commercial exclusions for the WhatJobs trial only."""
import re
import html

def trial_advertiser_excluded(name):
    key = re.sub(r'[^a-z0-9]+', '', html.unescape(str(name)).casefold())
    return key in {'placements24', 'glinc', 'whatjobsdirect'}
