import json,re,html,sys
D='/home/user/Manual-test-Cases/build/founder-mode/bill-to/tms-2026-12-01/'
A=json.load(open(D+'REVIEW-A.json'));B=json.load(open(D+'REVIEW-B.json'));C=json.load(open(D+'REVIEW-C.json'))
L={l['id']:l for l in json.load(open(D+'live-cases-2026-12-01.json'))}
S=json.load(open(D+'results-snapshot-before-2026-12-01.json'))
sec={int(k):v['section_id'] for k,v in S['case_state'].items()}
folder2sec={}
for i,l in L.items(): folder2sec.setdefault(l['folder'],set()).add(sec[i])
assert all(len(v)==1 for v in folder2sec.values()), folder2sec
folder2sec={k:list(v)[0] for k,v in folder2sec.items()}
AUTO='AUTOMATION: Not available on Build to test Yet - Last checked 12/1/2026'

def parse_expected(t):
    t=t.strip()
    lines=t.split('\n'); out=[]; auto=None
    for ln in lines:
        s=ln.strip()
        if not s: continue
        if s.startswith('AUTOMATION:'): auto=s; continue
        m=re.match(r'^Step (\d+):\s*(.*)$',s)
        if m:
            out.append({'step':int(m.group(1)),'results':[]})
            if m.group(2): out[-1]['results'].append(m.group(2))
            continue
        if s.startswith('- '): s=s[2:]
        assert out, (t[:200])
        out[-1]['results'].append(s)
    return out,auto
def parse_bullets(t):
    out=[]
    for ln in t.strip().split('\n'):
        s=ln.strip()
        if not s: continue
        if s.startswith('- '): out.append(s[2:])
        else:
            assert out, t[:100]; out[-1]+=' '+s
    return out
def parse_steps(t):
    out=[]
    for ln in t.strip().split('\n'):
        s=ln.strip()
        if not s: continue
        m=re.match(r'^(\d+)\.\s+(.*)$',s)
        if m:
            assert int(m.group(1))==len(out)+1,(t[:300]); out.append(m.group(2))
        else:
            assert out; out[-1]+=' '+s
    return out
def html_items(h):
    h=h or ''
    items=re.findall(r'<li>(.*?)</li>',h,re.S)
    return [html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in items]
def live_expected(h):
    out=[]
    for it in html_items(h):
        m=re.match(r'^Step (\d+):\s*(.*)$',it)
        assert m,it
        n=int(m.group(1))
        if out and out[-1]['step']==n: out[-1]['results'].append(m.group(2))
        else: out.append({'step':n,'results':[m.group(2)]})
    return out
pics={str(p['tms_id']):p for p in C['live_case_pictures']}
entries=[]
def folder_entry(fp):
    return fp, folder2sec.get(fp)
for r in A['rows']:
    v=r['verdict']; tid=int(r['tms_id']) if r['tms_id'] else None
    e={'key':(r['draft_key'] or str(tid)),'source_batch':'A','verdict':v,'tms_id':tid}
    if v in('CORRECT','NEW'):
        ex,au=parse_expected(r['expected_text'])
        e.update(title=r['title'],preconditions=list(r['preconditions']),steps=list(r['steps']),expected=ex,automation=r['automation'],refs=r.get('refs'),folder_path=r['folder'])
        assert au==r['automation'],(e['key'],au,r['automation'])
        if r.get('note'): e['review_note']=r['note']
        if r.get('split_of'): e['split_of']=r['split_of']
    else:
        l=L[tid]
        e.update(title=l['title'],preconditions=html_items(l['preconditions']),steps=html_items(l['steps']),expected=live_expected(l['expected']),automation=AUTO,refs=l['refs'],folder_path=l['folder'])
    entries.append(e)
for r in B['rows']:
    v=r['verdict']; tid=r['tms_id'] if isinstance(r['tms_id'],int) else None
    key=str(tid) if tid else r['tms_id']
    e={'key':key,'source_batch':'B','verdict':v,'tms_id':tid}
    if v in('CORRECT','NEW'):
        ex,au=parse_expected(r['expected'])
        e.update(title=r['title'],preconditions=parse_bullets(r['preconditions']),steps=parse_steps(r['steps']),expected=ex,automation=r['automation'],refs=r.get('refs'),folder_path=r.get('proposed_folder') or r['folder'])
        assert au==r['automation'],(key,au)
        if r.get('note'): e['review_note']=r['note']
        if r.get('split_from'): e['split_of']=r['split_from']
    else:
        l=L[tid]
        e.update(title=l['title'],preconditions=html_items(l['preconditions']),steps=html_items(l['steps']),expected=live_expected(l['expected']),automation=AUTO,refs=l['refs'],folder_path=l['folder'])
    entries.append(e)
for r in C['new_design_cases']:
    e={'key':r['key'],'source_batch':'C','verdict':'NEW','tms_id':None,'title':r['title'],'preconditions':list(r['preconditions']),'steps':list(r['steps']),
       'expected':r['expected'],'automation':r['automation'],'refs':r['refs'],'folder_path':r['folder'],'pictures':list(r['pictures']),'held':r['held']}
    entries.append(e)
for e in entries:
    if e['tms_id']:
        p=pics[str(e['tms_id'])]; e['pictures']=list(p['pictures']); e['picture_note']=p.get('picture_note','')
    e['section_id']=folder2sec.get(e['folder_path'])
    e.setdefault('held', e['automation'].startswith('AUTOMATION: HOLD'))
json.dump(entries,open('base.json','w'),indent=1,ensure_ascii=False)
from collections import Counter
print(len(entries),Counter((e['source_batch'],e['verdict']) for e in entries))
print('no section',Counter(e['folder_path'] for e in entries if e['section_id'] is None))
print('held',sum(e['held'] for e in entries))
