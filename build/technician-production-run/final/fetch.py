#!/usr/bin/env python3
"""final/fetch.py — final round of run 90: read every test fresh from the test system (reads only) into final/items.json, final/cases.json and final/text/<case>.txt; retired tests are left out and listed. Then diff.py compares the words with the copy the scripts were made for (../cases.json)."""
import concurrent.futures as cf, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H)); from fetch_run90 import g, f as flat, ST
def lines(b): return [re.sub(r'^\s*[-•*]\s*', '', l).strip() for l in b.split('\n') if l.strip() and l.strip() not in ('Attached pictures', '[img]', '- [img]') and not re.match(r'^[-\s]*[\w.-]+\.png$', l.strip())]
items, n = [], 1
while True:
    d = g(f'/runs/90/items?per_page=200&page={n}')['data']; items += d; n += 1
    if len(d) < 200: break
def body(i): d = g(f"/cases/{i['case_id']}"); return d.get('data', d)
with cf.ThreadPoolExecutor(8) as ex: C = list(ex.map(body, items))
def site(pre, exp):
    """Where a test can run, read from its own words (29 Dec 2026: the section name says nothing any more, some of its tests now use data of the test site). Returns ('test', '') or ('staging', reason for the status page)."""
    t = [l for l in pre if re.search(r'deployed to staging|already on staging|on staging, |Staging (Heavy Duty|Lethbridge)', l) and not re.search(r'that is checked on staging', l)]
    if not t: return 'test', ''
    a = '\n'.join(pre)
    if re.search(r'pictures? show|BEFORE-|before this feature was deployed there', a): return 'staging', 'Release to Staging: it is compared with pictures taken on Staging before the release'
    if re.search(r'S2-\d+|before the release|did not have this feature', a): return 'staging', 'Release to Staging: it uses records made on Staging before the release'
    return 'staging', 'Release to Staging: its words ask for Staging after the release'
out, retired, stale, IT = [], [], [], []; secs = []
for i, c in zip(items, C):
    if i['section_name'] not in secs: secs.append(i['section_name'])
    if c.get('status') in ('retired', 'deleted') or c.get('retired_at') or c.get('deleted_at') or c.get('is_retired') or ST.get(i['current_status']) == 'Skipped': retired.append(i['case_id']); continue
    pre, st, ex = (flat(c[k]) for k in ('preconditions', 'steps', 'expected')); whole = pre + '\n' + ex; exp = re.split(r'\nLast checked|\nAUTOMATION|\nSource', '\n' + ex)[0]; E, k = {}, '1'
    for l in lines(exp):
        s = re.match(r'Step (\d+):$', l)
        if s: k = s.group(1); E[k] = []
        else: E.setdefault(k, []).append(l)
    out.append(dict(id=str(i['case_id']), item=str(i['id']), title=i['title'], section=f"{secs.index(i['section_name']) + 1:02d}", area=i['section_name'], refs=i['refs'], pre=lines(pre), steps=lines(st), exp=E, pics=re.findall(r'^[-\s]*([\w.-]+\.png)$', whole, re.M))); out[-1]['site'], out[-1]['why_staging'] = site(out[-1]['pre'], E)
    IT.append({**{q: i.get(q) for q in ('id', 'case_id', 'case_version_id', 'title', 'section_id', 'section_name', 'refs', 'assigned_to', 'current_status')}, 'version_no': c.get('version_no'), 'automation_status': c.get('automation_status'), 'created_by': c.get('created_by')})
    if i.get('is_latest_version') is False: stale.append(i['case_id'])
BV = {i for v in json.load(open(H + '/bv.json')).values() for i in v} if os.path.exists(H + '/bv.json') else None   # 29 Dec 2026, order of the QA lead: only the 390 ready tests run now (bv_list.py)
for c in out:
    if BV is not None and c['id'] not in BV: c['site'], c['why_staging'] = ('staging', c['why_staging'] or 'Release to Staging') if 'Staging' in c['area'] else ('hold', 'Nobody: this case cannot be made by hand, it is left out on purpose' if c['id'] == '10006320' else 'Developer: the newest changes (on/off switches, deleting a technician with finished work, the 4,000 work order limit) are not on the test site yet, expected 30 December')
json.dump(IT, open(H + '/items.json', 'w'), indent=0); json.dump(out, open(H + '/cases.json', 'w'), indent=0, ensure_ascii=False)
print(len(items), 'in the run;', len(retired), 'retired:', retired, ';', len(out), 'tests,', sum(len(c['steps']) for c in out), 'steps,', sum(sum(map(len, c['exp'].values())) for c in out), 'expected lines; the run holds an older version of:', stale)
if '--keys' in sys.argv: print({k: str(v)[:80] for k, v in C[0].items()}); print({k: str(v)[:80] for k, v in items[0].items()})
