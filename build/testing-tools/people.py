#!/usr/bin/env python3
"""people.py — "Name - Department" for the status pages (QA lead 30 Dec 2026: "Like Bilal - {{QA Lead}} Nikola - {{Developer}} {{Name}} -{{Department}}"; Rule 167). label(display name) gives "Nikola - Developer"; a person who is not in DEP is shown by first name with "department not known": add the row then. RETEST = who retests a fix."""
DEP = {'Nikola': 'Developer', 'Dipesh': 'Developer', 'Chris': 'Product Owner', 'Bilal': 'QA Lead', 'Mudassir': 'QA Automation Engineer'}
RETEST = 'Bilal - QA Lead'
def label(name):
    if not name: return 'Nobody yet - no one is assigned'
    f = name.split()[0]; return f"{'Chris Ward' if f == 'Chris' else f} - {DEP.get(f, 'department not known')}"
