"""Two repairs of our own tests, applied on top of the tech-plan drafts (24 Dec 2026).
A. LOST: checks dropped by the 22 Dec step split (18 tests outside group B; the other 42 are in DRAFTS-B).
B. GROUPS: PRD S1-R18 - every Tasks group starts closed, also after a tab switch; a step now opens it."""
import re, copy
LOST = {  # key: (which occurrence of the anchor, anchor regex on step text, results to add)
 'PR-S9-14': (-1, r'"Purchase Orders" in the', ['The PO that holds "PR-S9-14 Oil Filter" shows "Partial Delivery".']),
 'PR-S9-15': (-1, r'"Purchase Orders" in the', ['The PO that holds "PR-S9-15 Air Filter" shows "Partial Delivery".']),
 'PR-S9-25': (-1, r'"Vendor Invoices" in the', ['Vendor invoice 92501 is listed once, with a total of $80.00 (10 × $8.00).']),
 'PR-S9-37': (-1, r'"Vendor Invoices" in the', ['An additional vendor invoice of $10.00 (10 × ($9.00 − $8.00)) is linked to vendor invoice 93701.','Vendor invoice 93701 still totals $80.00.']),
 'PR-S9-38': (-1, r'"Vendor Invoices" in the', ['An additional vendor invoice of $13.00 ($93.00 − $80.00) is linked to vendor invoice 93801.']),
 'PR-S9-41': (-1, r'"Vendor Invoices" in the', ['An additional vendor invoice of $10.00 (10 × $1.00) is linked to vendor invoice 94101.','Vendor invoice 94101 still totals $100.00 with $50.00 paid.']),
 'PR-S9-42': (-1, r'"Vendor Invoices" in the', ['The correction shows the hold reason "Closed period correction waiting for confirmation".','It is dated in December 2026, the first open period.']),
 'PR-S9-45': (-1, r'"Vendor Invoices" in the', ['No row shows "Closed period correction waiting for confirmation".','The correction of 94501 is listed with no hold reason.']),
 'PR-S10-11': (-1, r'"Vendor Invoices" in the', ['"Record Carrier Invoice" does not show.']),
 'PR-S10-25': (-1, r'"Vendor Invoices" in the', ['Vendor invoice P102501 from "PR-S10-25 Carrier" is listed with a total of $31.50 ($30.00 + 5% tax).','Its row shows no work order, part sale or PO.','Vendor invoice 102501 from "PR-S10-25 Vendor" totals $20.00 (1 × $20.00) with no freight added.']),
 'PR-S10-26': (-1, r'"Vendor Invoices" in the', ['No vendor invoice from "PR-S10-26 Carrier" is listed; vendor invoices of other vendors still show.']),
 'PR-S10-35': (-1, r'"Vendor Invoices" in the', ['Vendor invoice 103501 is listed once, total $50.00 ($40.00 + $10.00 freight).']),
 'PR-S10-39': (-1, r'"Vendor Invoices" in the', ["Vendor invoice P103901 from \"PR-S10-39 Carrier\" is listed or not as the PO's answer to the question on this case says."]),
 'PR-S17-07': (0, r'"Vendor Invoices" under', ['The row "PRS17-7-88507" shows "QB Unexported", the reason "Freight Account Needed" and a "Retry" button in its Status cell.']),
 'PR-S17-21': (0, r'"Vendor Invoices" under', ['"PRS17-21-88521" shows with no "QB Unexported" badge and no "Retry".']),
 'PR-S18-05': (0, r'"Vendor Invoices" under', ['"PRS18-5-88605" shows Total Cost $95.00, Status "Pending/Held" and a "Needs Export Review" badge.']),
 'PR-S18-16': (0, r'"Vendor Invoices" under', ['The row "PRS18-16-88616" shows "QB Unexported" with "Vendor Charges Account Needed" and "Retry"; Status "Unpaid", no "Needs Export Review".']),
 'PR-S18-29': (0, r'"Vendor Invoices" under', ['"PRS18-29-88629" shows "Needs Export Review" and no "QB Unexported" badge.']),
}
def ex(d): return {e['step']: list(e['results']) for e in d['expected']}
def fix_lost(d):
    k=d['key']
    if k not in LOST: return False
    n,rx,add=LOST[k]; hits=[i for i,s in enumerate(d['steps']) if re.search(rx,s)]
    if not hits: return None
    e=ex(d); st=hits[n]+1; have=' '.join(r for v in e.values() for r in v)
    miss=[a for a in add if a not in have]
    if not miss: return False
    e[st]=e[st]+miss; d['expected']=[{'step':i,'results':e[i]} for i in sorted(e)]
    return True
SKIP={'PR-S1-56','PR-S1-130','PR-S1-141','PR-S2-44','PR-D-13','PR-D-14','PR-D-15','PR-S15-S03','PR-S1-29','PR-TP-D-06','PR-S16-24'}
SEARCH={ # the part must be absent: search for it, so a closed group cannot hide it. (step regex, part)
 ('PR-S4-01','Receive'):'PR-S4-1 Radiator',('PR-S5-12','Auth To Order'):'PR-S5-12 Filter',('PR-S5-13','Auth To Order'):'PR-S5-13 Rotor',
 ('PR-S5-42','Receive'):'PR-S5-42 Hose',('PR-S14-08','Receive'):'PR-S14-08-CL',('PR-S15-S11','Receive'):'PR-S15-S11-A',('PR-S15-S12','Receive'):'PR-S15-S12-A',
 ('PR-S15-S13','Receive'):'PR-S15-S13-A'}
OPN=re.compile(r'[Ee]xpand|arrow|[Oo]pen (the|its|both|each|every)[^.]*\bgroup|[Cc]lick the [^.]*group\b')
TAB=re.compile(r'"?(Requested|Auth To Order|Inventory|Receive)"? tab')
START='Start on "Tasks" on the "Receive" tab.'
def fix_start(d):
    if d['key']=='PR-S4-17' or START not in d['preconditions']: return 0
    d['preconditions'][d['preconditions'].index(START)]='Start on "Tasks" on the "Receive" tab, and open the group that holds this test\'s parts with its arrow (groups start closed).'
    return 1
def _ins(d,i,step,res,cur):  # step i (1-based) keeps result cur, new step i+1 follows
    d['steps'].insert(i,step); e=d['expected']; e[i-1]['results']=[cur]
    for x in e[i:]: x['step']+=1
    e.insert(i,{'step':i+1,'results':res})
def fix_hand(d):
    k=d['key']
    if k=='PR-S5-45': _ins(d,6,'Type "PR-S5-45 Mirror" in "Search".',['"No parts match your search." shows: "PR-S5-45 Mirror" is not on this tab.'],'The Requested tab opens.')
    elif k=='PR-S5-48': _ins(d,6,'Type "PR-S5-48 Wiper" in "Search".',['"No parts match your search." shows: "PR-S5-48 Wiper" is not on this tab (1 in stock + 0 on order + 6 on draft PO = 7, above Min 4).'],'The Inventory tab opens.')
    elif k=='PR-S5-49': _ins(d,6,"Open the vendor's group with its arrow.",d['expected'][5]['results'],'The Inventory tab opens with its groups closed.')
    elif k=='PR-S13-125':
        d['expected'][5]['results']=['The Receive tab opens.']
        for a in ('PR-S13-125 Belt','PR-S13-125 Hose'):
            d['steps'].append(f'Type "{a}" in "Search".'); d['expected'].append({'step':len(d['steps']),'results':[f'"No parts match your search." shows: "{a}" is not on this tab.']})
        d['steps'].append('Open "Purchase Orders" and search "PR-S13-125 Vendor".'.split(' and ')[0]+'.'); d['expected'].append({'step':len(d['steps']),'results':['The Purchase Orders list opens.']})
        d['steps'].append('Search for "PR-S13-125 Vendor".'); d['expected'].append({'step':len(d['steps']),'results':['No purchase order for "PR-S13-125 Vendor" is listed: the empty ones are gone.']})
    elif k=='PR-S5-16': return 0
    else: return 0
    return 1
def fix_groups(d):
    h=fix_hand(d); s=fix_start(d); 
    if h: return h
    n=_fix_groups(d)
    if d['key'] in('PR-S13-24','PR-TP-C-23'):
        w=1
        for i,x in enumerate(d['steps']):
            m=re.match(r'In browser (\d)',x); w=m[1] if m else w
            if x.startswith('Open the group'): d['steps'][i]=f'In browser {w}, o'+x[1:]
    return n+s
def _fix_groups(d):
    k=d['key']
    if k in SKIP: return 0
    e=ex(d); out=[]; on=any(p.startswith('Start on "Tasks"') for p in d['preconditions']); n=0; mp={}; pend=None; st=d['steps']
    for i,s in enumerate(st):
        if re.search(r'^((In|At) [^,]+, )?(open|click|go to|under|return).*\bTasks\b',s,re.I): on=True
        elif re.search(r'^(Open|Go to|Click|Type).*(work order|part sale|Purchase Orders|Vendor Invoices|Inventory" in the Parts|Catalog)',s) and not re.search('group',s): on=False
        r=e.get(i+1,[]); m=TAB.search(s); j=' + '.join(r); nxt=' '.join(st[i+1:i+3])
        def emit(step,res): out.append((step,res))
        if on and m and re.search(r'^((In|At) [^,]+, )?(click|open|go to)',s,re.I) and 'opens on' not in s:
            t=m.group(1); key=(k,t)
            if key in SEARCH:
                emit(s,[f'The {t} tab opens.']); mp[i+1]=len(out)
                emit(f'Type "{SEARCH[key]}" in "Search".',[f'"No parts match your search." shows: "{SEARCH[key]}" is not on this tab.']); n+=1; continue
            if k=='PR-S15-S13' and t=='Inventory':
                emit(s,['The Inventory tab opens with "PR-S15-S13-A" still in "Search" and shows "No parts match your search."']); mp[i+1]=len(out); n+=1; continue
            grp=any('Group By' in x for x in st[i+1:i+3])
            haspart=re.search(r'PR-[A-Z]*\d*-|\bparts?\b|row|radiator|pads|hose|filters?\b',j) or re.search(r'^Tick (the row|")',st[i+1] if i+1<len(st) else '')
            if haspart and not OPN.search(nxt) and not OPN.search(s) and not re.search(r'with (every|its|all) groups? closed',j):
                emit(s,[f'The {t} tab opens with its groups closed.']); mp[i+1]=len(out); n+=1
                if grp: pend=1
                else:
                    r2=[x for x in r if not re.fullmatch(r'The (Receive|Auth To Order|Requested|Inventory) tab( of "Tasks")?( opens| is shown)\.?',x)] or ["This test's parts show."]
                    many=len(set(re.findall(r'"(PR-[^"]+)"',j)))>1 or re.search(r'\b(both|two|three|five) parts|the parts|Both|lists both|three parts',j)
                    emit("Open each group that holds this test's parts, with the group's arrow." if many else "Open the group that holds this test's part, with the group's arrow.",r2)
                continue
        out.append((s,r)); mp[i+1]=len(out)
        if pend and s.startswith('Choose "') and 'Group By' not in s:
            r=[re.sub(r'^Both rows show under ("[^"]+")\.$',r'The group \1 shows.',x) for x in r]; out[-1]=(s,r); out.append(("Open the \"PR-S6-8 Napa\" group with its arrow, if it is closed." if k=='PR-S6-08' else "Open the vendor's group with its arrow.",['"PR-S6-8 Filter A" and the other "PR-S6-8 Napa" parts show.' if k=='PR-S6-08' else 'Both parts show.'])); pend=None
    if n:
        ren=lambda x: re.sub(r'\b([Ss]tep) (\d+)',lambda m:f"{m.group(1)} {mp.get(int(m.group(2)),int(m.group(2)))}",x)
        d['steps']=[ren(s) for s,_ in out]; d['expected']=[{'step':i+1,'results':[ren(x) for x in r]} for i,(_,r) in enumerate(out)]
    return n
