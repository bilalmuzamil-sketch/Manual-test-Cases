"""PO and Receiving questions 132 to 152 (28 Dec 2026). QA lead: "I want all the questions for AMMAR to completed now, see the questions sheet and see if more questions need to be added for him." 132-135 = points 59-62 of Ammar's PRD comment; the rest from A.json, B.json, C.json (C1 = A4)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); A,B,C=(json.load(open(f'{H}/{x}.json')) for x in 'ABC')
ONCE=' You can answer here or under your PRD comment; once is enough.'
def o(k,t,rec=False,why=''): return dict(k=k,t=t,rec=rec,why=why)
Q=[]
def add(title,stem,story,where,context,options,waiting=0,held=()): Q.append(dict(area='PO and Receiving',story=story,title=title,stem=stem,options=[dict(k=x['k'],t=x['t'],rec=bool(x.get('rec')),why=x.get('why') or '') for x in options],context=context,where=where,waiting=waiting,pictures=[],held_cases=list(held)))
P='Your PRD comment of 27 Dec 2026, point '
add('Which reports and columns show "Cost Pending" (point 59 of your PRD comment)','Is your list of reports and columns under point 59 complete and right?','Price parts at receipt and complete missing costs',P+'59; PRD v146 S9-R14, S9-R8',
 'You listed the reports and columns that show "Cost Pending" when a part has no known cost, and asked Milan to confirm the list: Sales (Parts Cost, Parts Margin, Profit, Margin); Service Advisor Analysis (Parts Cost, Parts Profit, Parts Margin, Total Profit, Total Margin); Sales By Customer and Sales By Representative (Parts Margin, Margin, Margin %); Sales By Tier and Sales By Category (Parts Cost, Parts Margin, Parts Margin %); Parts Velocity (Avg Cost, Margin, Margin %); Inventory Value (Unit Cost, Margin, Margin %, Total Cost); Internal Work Orders (Parts cost, Redo parts cost). The technical plan changes only Sales By Customer, Sales By Representative and Parts Velocity. Our 12 report tests are written from your full list and can\'t start until it is confirmed.'+ONCE,
 [o('a','Yes, the whole list stands: every report and column named under point 59 shows "Cost Pending".',True,'The tests are written this way, and a missing cost then looks the same in every report.'),o('b','Only some of them. Please name the reports and columns that are out.')],12,['PR-S9-55']+[f'PR-F5-5-{i}' for i in range(23,34)])
add('The shortened QuickBooks reference on Retry (point 60 of your PRD comment)','When a vendor invoice number is already used in QuickBooks, does Retry send it with an ending such as "-2" in place of the last characters, within 21 characters?','Keep QuickBooks bills complete and recoverable',P+'60; PRD v146 S17-R1',
 'Example: vendor invoice number NAPA-2026-12-00088421 is already used in QuickBooks. Staff choose Retry. You told us the last characters are replaced by an ending such as "-2", so the number still fits in 21 characters, and asked Milan whether his plan does the same.'+ONCE,
 [o('a','Yes, that is how it works.',True,'It is what you told us, and the bill can then be sent without staff changing the number.'),o('b','No. Please say what Retry sends.')])
add('Moving a part to another job (point 61 of your PRD comment)','Is it right that a part can\'t be moved to a job that already exists, and only today\'s Split work order moves it with its line?','Track delivery problems and corrections',P+'61; PRD v146 S7-R10, S7-R18',
 'The technical plan mentions "reassign". You wrote that there is no move to an existing job, only today\'s Split work order, and that splitting one supplier line between a job and stock stays. You asked Milan whether his plan matches.'+ONCE,
 [o('a','Yes: no move to an existing job, only Split work order.',True,'Your answer 35 on this page already says so, and the tests follow it.'),o('b','No, there will be a move. Please say where staff find it and what it does.')])
add('Status fixes this feature needs (point 62 of your PRD comment)','Do SV-14244, SV-14295 and SV-14135 ship before or with this feature, and does SV-14244 keep an ordered part "Awaiting" when its line loses its approval?','Hold estimates and confirm actual placement',P+'62',
 'Example: a part is ordered for work order S2-1057, then staff take the approval off its line. Your understanding is that SV-14244 keeps the part "Awaiting". You also asked for a ticket for rule P8 on the Work Order Status Flow page. We need to know which fixes come with this feature, so we test the right behavior.'+ONCE,
 [o('a','Yes to both. Please also give the ticket number for rule P8.',True,'The answers you gave us so far only work when these fixes are in.'),o('b','No. Please say which ticket comes later, or what SV-14244 really does.')])
def take(q,title,stem,opts=None,ctx=None): add(title,stem,q['story'].split(': ',1)[-1],'In the app: '+q['where'],ctx or q['context'],opts or q['options'])
for q in A:
    if q['title'].startswith('On Receive Parts, what happens when a ticked'): q['options'][0]['why']='The part stays visible until staff decide, and the same words already exist in Quick Receive.'; q['options'][1]['why']=''
    if q['title'].startswith('When staff confirm receiving more'): q['options']=q['options'][:2]
T=[(A,0,'Cancel on a short line inside Receive Parts: when it takes effect'),(A,1,'Vendor changed on Receive Parts, but only some units arrived'),(A,2,'Receiving more than was ordered for a job'),(A,3,'Delete PO with a partly received line'),(A,4,'Changing cost, sell price or vendor on the Receive tab after the job is invoiced'),
 (B,0,'A freight credit on a vendor invoice that covers several jobs'),(B,1,'Freight changed on a saved vendor invoice'),
 (A,5,'Sell Price on an Inventory row in Quick Receive'),(A,6,'A ticked part with quantity 0 or empty on Receive Parts'),(A,7,'Quick Receive when a stock part has more than one bin'),(A,8,'A phone order made on an earlier day'),
 (B,2,'A vendor\'s credit for a vendor charge, such as a handling fee'),(B,3,'A vendor credit that can\'t be sent to QuickBooks'),(B,4,'A vendor invoice after Mark as Exported'),
 (C,1,'Sell price of a part on a Fixed Line Total line while receiving'),(C,2,'Not A Separate Vendor Invoice after a return or credit'),(C,3,'"N Parts Waiting" with Require Ordering Parts off')]
for src,i,t in T: take(src[i],t,src[i]['title'])
S={2:'Order work-order parts and inventory',4:'Hold estimates and confirm actual placement',5:'Correct preparation and resolve actual commitments',6:'Receive actual quantities in one flow',7:'Track delivery problems and corrections',9:'Price parts at receipt and complete missing costs',10:'Enter vendor and carrier freight on Receive',11:'Show work-order freight and vendor extras',12:'Open Receive Parts from Waiting On Parts',13:'Keep one vendor invoice across POs',17:'Keep QuickBooks bills complete and recoverable',1:'Gather and follow parts needs'}
for i,k in zip(range(4,21),(6,6,6,5,1,11,10,6,6,6,4,7,17,17,9,13,12)): Q[i]['story']=S[k]
def fix(t): return t.replace("By Ammar's answer","By your answer").replace('rule Ammar gave','rule you gave')
for n,q in enumerate(Q,132):
    q['context']=fix(q['context'])
    for x in q['options']: x['why']=fix(x['why'])
    assert 'Ammar' not in json.dumps(q),q['title']
    q['n']=n; json.dump(q,open(f'{H}/seed/q{n}.json','w'),ensure_ascii=False,indent=1); print(n,q['title'],'|',q['story'],'|',[x['k']+('*' if x['rec'] else '') for x in q['options']],len(q['context']))
