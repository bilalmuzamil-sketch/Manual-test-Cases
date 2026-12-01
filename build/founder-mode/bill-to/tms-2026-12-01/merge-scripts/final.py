import json,re,os
R='/home/user/Manual-test-Cases/'
D=R+'build/founder-mode/bill-to/'
OUT=D+'tms-2026-12-01/'
E=json.load(open('stage2.json'))
C=json.load(open(OUT+'REVIEW-C.json'))
OV=json.load(open('overrides.json'))
NP=json.load(open('newpics.json'))
livepics={str(p['tms_id']):p for p in C['live_case_pictures']}
NONE={'NEW-A22':'none fits: the asset Invoices tab is not in the design.','NEW-B08':'none fits: no credit screen is in the design.',
 'NEW-B13':'none fits: the design does not shoot the customer portal.','NEW-B14':'none fits: QuickBooks has no screen in the design.',
 'NEW-B15':'none fits: QuickBooks has no screen in the design.','NEW-B16':'none fits: QuickBooks has no screen in the design.',
 'NEW-B17':'none fits: the Public API has no screen.','NEW-B18':'none fits: the Public API has no screen.',
 'NEW-B19':'none fits: the asset Invoices tab is not in the design.','NEW-B20':'none fits: the Customers list, asset Invoices tab and contact page are not in the design.',
 'NEW-B21':'none fits: the design draws no report.','NEW-B22':'none fits: the purchase order, statement and reminder send windows are not in the design.'}
missing=[]
def resolve(name):
    name=name if name.endswith('.png') else name+'.png'
    for d in ('design-2026-12-01','design-2026-11-09'):
        p='build/founder-mode/bill-to/%s/files/project/shots/%s'%(d,name)
        if os.path.exists(R+p): return p
    missing.append(name); return None
def repo(p):
    q='build/founder-mode/bill-to/'+p
    if not os.path.exists(R+q): missing.append(q)
    return q
out=[]
for e in E:
    key=e['key']; v=e['verdict']
    action={'CORRECT':'update','NEW':'create','KEEP':'keep','RETIRE':'delete'}[v]
    pnote=''
    if e['tms_id']:
        lp=livepics[str(e['tms_id'])]; pics=[repo(p) for p in lp['pictures']]; pnote=lp.get('picture_note','')
    elif e['source_batch']=='C':
        pics=[repo(p) for p in e['pictures']]
        cr=[r for r in C['new_design_cases'] if r['key']==key][0]; pnote=cr.get('picture_note','')
    elif key in NP: pics=[resolve(n) for n in NP[key]]
    elif e.get('split_of') and str(e['split_of']) in livepics:
        lp=livepics[str(e['split_of'])]; pics=[repo(p) for p in lp['pictures']]; pnote=lp.get('picture_note','')
        if not pics: pnote=pnote or 'none fits (as for the case it was split from)'
    else:
        pics=[]; pnote=NONE.get(key,'')
        if not pnote: missing.append('NO PICTURE DECISION '+key)
    pics=[p for p in pics if p]
    assert not any('/after-p4-' in p for p in pics),key
    notes=list(e.get('notes',[]))
    if key in OV.get('notes',{}): notes.append(OV['notes'][key])
    if v=='KEEP':
        ch=[]
        if e.get('n_labels'): ch.append('record labels renamed to the per-case names (adopted practice)')
        if e.get('signin_changed'): ch.append('sign-in line rewritten with exact permissions (adopted practice)')
        notes.append('KEEP: title, steps, results and meaning are Vladimir\'s word for word; only the AUTOMATION line and pictures are added'+(' and '+'; '.join(ch) if ch else '')+'.')
    if v=='RETIRE': notes.append('Delete: deposits from two customers on one work order cannot be set up by a tester (batch A review). Text shown as live, for the record.')
    exp=[{'step':x['step'],'results':x['results']} for x in e['expected']]
    ent={'key':key,'action':action,'tms_id':e['tms_id'],'folder_path':e['folder_path'],'section_id':e['section_id'],
         'title':e['title'],'preconditions':e['preconditions'],'steps':e['steps'],'expected':exp,'automation':e['automation'],
         'refs':e['refs'],'pictures':pics,'source_batch':e['source_batch'],'held':bool(e['held'])}
    if pnote and not pics: ent['picture_note']=pnote
    if e.get('split_of'): ent['split_of']=e['split_of']
    if key=='10000881': notes.append('Moved from "Release day" to "Invoicing to the Bill To" (batch B: v21 removed the release-day line; the check is an everyday Credit Hold rule).')
    if notes: ent['note']=' '.join(notes)
    ent['_names_changed']=bool(e.get('n_labels') or e.get('n_letters')); ent['_signin_changed']=bool(e.get('signin_changed'))
    out.append(ent)
json.dump(out,open('final_internal.json','w'),indent=1,ensure_ascii=False)
print('missing',missing)
from collections import Counter
print(Counter(x['action'] for x in out), Counter(x['source_batch'] for x in out))
