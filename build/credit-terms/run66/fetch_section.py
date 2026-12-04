"""fetch_section.py - 4 Dec 2026: fetch every run-66 item of a section (by name prefix) into cases/<item>.json and write <PREFIX>-cases.txt (preconditions, steps, expected as plain text, no source quotes). Usage: python3 fetch_section.py "S2 """
import json, subprocess, html, re, sys, os
T = open('/tmp/tms/token').read().strip(); pre = sys.argv[1]; it = [x for x in json.load(open('items.json')) if x['section_name'].startswith(pre)]
f = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<img[^>]*>', '', re.sub(r'<(li|p)[^>]*>', ' - ', re.sub(r'</(li|p|ul|ol)>', ' ', s or ''))))).strip()
out = []
for x in it:
    p = 'cases/%d.json' % x['id']
    if not os.path.exists(p):
        r = subprocess.run(['curl', '-s', '--max-time', '30', '-H', 'Authorization: Bearer ' + T, 'https://tms.shopview.com/api/v1/run-items/%d' % x['id']], capture_output=True, text=True); open(p, 'w').write(r.stdout)
    c = json.load(open(p))['content']; e = f(c['expected']); e = e[:e.find('Last checked')] if 'Last checked' in e else e; e = e[:e.find('Exact quotes')] if 'Exact quotes' in e else e
    out.append('### %d (case %d) %s\nPRE: %s\nSTEPS: %s\nEXP: %s\n' % (x['id'], x['case_id'], x['title'], f(c['preconditions'])[:700], f(c['steps'])[:600], e[:1100]))
open(pre.strip().replace(' ', '_') + '-cases.txt', 'w').write('\n'.join(out)); print(len(out))
