#!/usr/bin/env python3
"""failed_have_tickets.py — QA lead 24 Dec 2026: "make sure that all the failed test cases must have a story defect too". Every Failed / Blocked / Retest test of a run: its newest result must name a ticket that is a Story Defect, still open, and that names the test. Exit 1 when one does not. Usage: python3 failed_have_tickets.py [run=70]"""
import json, re, subprocess, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); import tms_prefix_sweep as t
run = int(sys.argv[1]) if len(sys.argv) > 1 else 70; bad = 0; n = 0; J = {}
def jira(k):
    if k not in J:
        f = json.loads(subprocess.run(['curl', '-s', '-m', '30', f'https://shopview.atlassian.net/rest/api/3/issue/{k}?fields=status,issuetype,description'], capture_output=True, text=True).stdout)['fields']; J[k] = (f['issuetype']['name'], f['status']['name'], f['status']['statusCategory']['key'], json.dumps(f['description']))
    return J[k]
for it in t.items(run):
    s = str(it.get('current_status')); 
    if it.get('case_deleted') or s.lower() not in ('5', '2', '4', 'failed', 'blocked', 'retest'): continue
    if str(it.get('title', '')).startswith('Staging - '): print('waits for Staging', it['case_id']); continue
    n += 1; r = t.c(f"/run-items/{it['id']}/results").get('data', []); r = max(r, key=lambda x: x.get('created_at', '')) if r else {}
    k = re.findall(r'browse/(SV-\d+)', json.dumps(r)) or re.findall(r'SV-\d+', str(r.get('defects') or ''))
    if not k: print('NO TICKET', it['case_id'], s, it.get('title')); bad += 1; continue
    k = k[-1]; ty, st, cat, desc = jira(k); ok = ty == 'Story Defect' and cat != 'done' and str(it['case_id']) in desc; bad += not ok; print('OK ' if ok else 'CHECK', it['case_id'], s, k, ty, st, 'names the test' if str(it['case_id']) in desc else 'does NOT name the test')
print(n, 'not passed,', bad, 'to fix'); sys.exit(bool(bad))
