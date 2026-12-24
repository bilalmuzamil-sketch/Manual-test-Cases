import json,re,collections
M=json.load(open('MERGED.json')); live={r['key']:r for r in json.load(open('live-compact.json'))}; Q=json.load(open('new-questions.json'))
M_={m['key']:m for m in M}
def link(m): return f"[C{m['tms_id']}](https://tms.shopview.com/cases/{m['tms_id']})"
idk={k:r['id'] for k,r in live.items()}; ttl={m['key']:m['title'] for m in M}
def clean(s,k):
    s=s.replace("A step now opens the group on Tasks, because groups start closed (S1-R18).","").strip()
    s=re.sub(r'Puts back the check\(s\) that were lost from steps? [\d, ]+ when the menu step was split on 22 December\.','Puts back a check that was lost on 22 December.',s)
    s=s.replace('A step now opens the group, because groups start closed.','').replace('is new question NEW-C-1','is a new question (section 6)').replace('the PO confirmed','Ammar confirmed').replace('the PO answered','Ammar answered').replace('for the PO to confirm','for Ammar to confirm').replace('with the PO','with Ammar')
    if 'opens the Tasks group' in M_[k]['reasons']: s+=' A step now opens the group.'
    return re.sub(r'\s+',' ',s).strip()
L={d['key']:d for d in json.load(open('../drafts/ALL-DRAFTS-2026-12-21.json'))}
rel=[m for m in M if m['action']=='update' and 'HOLD' in L[m['key']]['automation'] and 'HOLD' not in m['automation']]; rk={m['key'] for m in rel}
src=[m for m in M if m['action']=='update' and 'source' in m['reasons'] and m['key'] not in rk]
lost=[m for m in M if m['action']=='update' and m['key'] not in rk and m not in src and 'lost check restored' in m['reasons']]
grp=[m for m in M if m['action']=='update' and m['key'] not in rk and m not in src and m not in lost]
new=[m for m in M if m['action']=='create']
o=['# PO and Receiving: tests to change, add and remove (24 December 2026)','',f'Nothing here is in TMS yet. {len(rel)+len(src)+len(lost)+len(grp)} tests to change, {len(new)} to add, 1 to remove.','']
o+=[f'## 1. Tests that can run now ({len(rel)})','','They were on hold, most of them waiting for Ammar. His answers, the requirements or the tech plan now give the result, or a way to do the step by hand was found.','','| Test | Title | What changes |','|---|---|---|']+[f"| {link(m)} | {m['title']} | {clean(m['change_note'],m['key'])} |" for m in rel]
o+=['',f'## 2. Other tests with a changed result, step or setup ({len(src)+len(lost)})','','| Test | Title | What changes |','|---|---|---|']+[f"| {link(m)} | {m['title']} | {clean(m['change_note'],m['key'])} |" for m in src+lost]
o+=['',f"## 3. Tests that only get a step to open the group on Tasks ({len(grp)})",'',"On Tasks the groups start closed, so the part a test needs is hidden until its group is opened. The expected results stay the same.",'','| Test | Title |','|---|---|']+[f"| {link(m)} | {m['title']} |" for m in grp]
o+=['','## 4. Test to remove (1)','',f"[C{idk['PR-S2-18']}](https://tms.shopview.com/cases/{idk['PR-S2-18']}) {live['PR-S2-18']['title']}: it repeats [C{idk['PR-S4-22']}](https://tms.shopview.com/cases/{idk['PR-S4-22']}) {live['PR-S4-22']['title']}, which checks the same and can be run.",'']
o+=[f'## 5. New tests ({len(new)})','','TMS numbers come when they are written.','']
by=collections.OrderedDict()
for m in new: by.setdefault(m['folder_path'].split(' > ')[1],[]).append(m)
for f,ms in by.items():
    o+=[f'### {f}','']
    for m in ms:
        o+=[f"**{m['title']}**"+(' (waits for Ammar)' if m['held'] else ''),'','Preconditions:','']+[f'- {p}' for p in m['preconditions']]+['']
        for i,(s,e) in enumerate(zip(m['steps'],m['expected']),1): o+=[f"{i}. {s}"]+[f'   - {r}' for r in e['results']]
        o+=['']
o+=[f'## 6. New questions for Ammar ({len(Q)})','']
for i,q in enumerate(Q,1):
    o+=[f"### {i}. {q['title']}",'',q['stem'],'']+[f"- {x['k']}) {x['t']}"+(f" **Recommended:** {x['why']}" if x['rec'] else '') for x in q['options']]+['',q['context'],'']
    ts=[t for t in q['tests']]; o+=['Tests: '+'; '.join((f"[C{idk[t]}](https://tms.shopview.com/cases/{idk[t]}) {ttl.get(t) or live[t]['title']}" if t in idk else f"new test \"{ttl[t]}\"") for t in ts) if ts else 'No test waits on this.','']
json.dump({'rel':len(rel),'src':len(src),'lost':len(lost),'grp':len(grp),'new':len(new)},open('counts.json','w')); print(open('counts.json').read())
open('PO and Receiving - tests to change and add (24 Dec 2026).md','w').write('\n'.join(o))
