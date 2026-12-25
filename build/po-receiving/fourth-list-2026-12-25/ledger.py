"""Answer ledger: each of Ammar's 43 answers of 24 and 25 Dec 2026 -> the tests that check it (Rule 156)."""
import json,re,collections
P='/home/user/Manual-test-Cases/build/po-receiving/'; F=json.load(open(P+'fourth-list-2026-12-25/FOURTH-LIST.json')); IDS=json.load(open(P+'TMS-ID-MAP.json'))
ALREADY={1:['PR-S1-16'],9:['PR-S1-131','PR-A2-13'],10:['PR-S1-124'],14:['PR-S2-07','PR-S2-08','PR-TP-A-22'],25:['PR-S4-15','PR-S2-22'],28:[],30:['PR-S6-07','PR-S6-12'],31:['PR-S6-08'],33:['PR-S6-73','PR-S6-28'],43:['PR-S6-33','PR-S6-34','PR-S6-35','PR-S6-36','PR-S6-37','PR-S6-38'],49:['PR-S10-39'],50:['PR-S9-33','PR-S9-35'],
 52:['PR-S11-30'],54:['PR-S9-20','PR-S9-21'],55:['PR-S11-39','PR-S11-40'],56:['PR-S9-53'],61:['PR-S17-16'],63:['PR-S9-59','PR-S6-53','PR-S6-54'],64:['PR-S13-130'],66:['PR-S13-92','PR-S13-94'],80:['PR-S1-24','PR-S8-02'],73:['PR-S15-50'],75:['PR-S15-42'],83:['PR-S18-06','PR-S18-14'],81:['PR-S17-04']}
NOTE={63:'PR-S6-53 and PR-S6-54 show that staff without either right cannot type a cost, so they cannot confirm $0.00.',31:'PR-S6-86 uses a role with Order parts and no Vendor and order management › View: it opens the PO from the work order, as today.',28:'Staff without the right to receive do not see the second sentence: no test, because undoing a placement needs the same right, so they never reach the tooltip.',57:'Can be run once Internal Work Orders is released (SV-11665).',64:'Waits for Internal Work Orders (SV-11665).',70:"The words of the failure message are not in the PRD yet, so the test asks for an error message, not exact words."}
Q=[int(x) for x in re.findall(r'^## Question (\d+)',open(P+'po-answers-2026-12-25/AMMAR-ANSWERS-2026-12-25.md').read(),re.M)]
T=dict(re.findall(r'^## Question (\d+) — (.+)$',open(P+'po-answers-2026-12-25/AMMAR-ANSWERS-2026-12-25.md').read(),re.M)); n=lambda k:'%s (%s)'%('C%s'%IDS[k] if k in IDS else 'new',k)
L=['# PO and Receiving: which test checks each of Ammar\'s answers (24 and 25 Dec 2026)','','Rule 156: every answer has at least one test. "Fourth list" = drafted 25 Dec 2026, not in TMS until the QA lead says yes.','','| Question | Subject | Already right in TMS | Fourth list | Note |','|---|---|---|---|---|']; bad=[]
for q in Q:
    a=ALREADY.get(q,[]); f=[c for c in F['cases'] if q in c['questions']]; r=[x for x in F['remove'] if q in x['questions']]
    miss=[k for k in a if k not in IDS]; assert not miss,miss
    if not a and not f: bad.append(q)
    L.append('| %d | %s | %s | %s | %s |'%(q,T[str(q)],', '.join(map(n,a)) or '—','; '.join('%s %s'%('new' if c['action']=='create' else 'released' if c['released'] else 'changed',n(c['key']) if c['action']!='create' else c['key']) for c in f)+(''.join('; removed '+n(x['key']) for x in r)) or '—',NOTE.get(q,'')))
open(P+'fourth-list-2026-12-25/ANSWER-LEDGER.md','w').write('\n'.join(L)+'\n'); print(len(Q),'answers; without a test:',bad)
