#!/usr/bin/env python3
"""tms_case_text.py — prints the live text of TMS tests as plain lines with step numbers (title, set-up, steps, expected). Read only. Usage: python3 tms_case_text.py 10008816 [10008828 …] [--steps 14,15]. 30 Dec 2026."""
import html, json, re, subprocess, sys
T = open('/tmp/tms/token').read().strip(); a = sys.argv[1:]; only = set(a[a.index('--steps') + 1].split(',')) if '--steps' in a else None
def lines(h):
    h = re.sub(r'(?i)<li[^>]*>', '\n§ ', h or ''); h = re.sub(r'(?i)</?(p|ol|ul|div|br|hr)[^>]*>', '\n', h); return [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '', h)).split('\n') if l.strip() and l.strip() != '§']
for i in [x for x in a if x.isdigit() and len(x) > 5]:
    d = json.loads(subprocess.run(['curl', '-s', '-m', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json', f'https://tms.shopview.com/api/v1/cases/{i}'], capture_output=True, text=True).stdout)
    print(f'\n##### {i} | {d["title"]} | created_by {d.get("created_by")} automation {d.get("automation_status")}')
    for k in ('preconditions', 'steps', 'expected'): print(f'-- {k}'); print('\n'.join(l for l in lines(d.get(k)) if not only or re.match(r'§? ?(Step )?(\d+)', l) and re.match(r'§? ?(?:Step )?(\d+)', l)[1] in only or k == 'preconditions'))
