"""Adds 'Work orders → View' where a test opens a work order and its role names no work-order right at all (any other work-order right already turns View on: Custom Roles, C26372)."""
import re
def needs(d):
    r=[(n,p) for n,p in enumerate(d['preconditions']) if re.match(r'(?i)sign in',p) and '→' in p]
    if len(r)!=1: return None
    if any('Work orders → View' in p for p in d['preconditions']): return None
    n,p=r[0]; pos=re.split(r",? but |,? and does not|does not have|do not have|, and no |,? without |,? and not ",p)[0]
    if re.search(r"Work orders? (lines )?→|Work order lines →",pos): return None
    if not re.search(r'(?i)\bopen (?:the|its|that|this|your)?\s*[^."]{0,25}\bwork order\b|"Work Orders"',' '.join(d['steps'])): return None
    return n
def fix(p):
    q=re.search(r"['\"](?=[A-Z][^'\"]*→)",p); c=q.group(0); return p[:q.start()]+f"{c}Work orders → View{c}, "+p[q.start():]
