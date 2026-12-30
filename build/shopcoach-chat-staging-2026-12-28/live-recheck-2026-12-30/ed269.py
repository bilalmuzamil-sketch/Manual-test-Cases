import json,re,subprocess,copy,sys
src=open('/tmp/coach/ed/edit.py').read(); exec(src.split("B=lambda")[0]); GO='--go' in sys.argv
W=json.load(open('/tmp/coach/q/st/s.json'))['wo']; K='SV-15269'; B='https://shopview.atlassian.net/rest/api/3/'
def cu(*a): return subprocess.run(['curl','-s','-m','45',*a],capture_output=True,text=True).stdout
cur=json.loads(cu(U+K+'?fields=summary,status,description,attachment'))['fields']; json.dump(cur,open('/tmp/coach/ed/SV-15269-before-2.json','w')); d=copy.deepcopy(cur['description']); C=d['content']
def txt(n): return n.get('text','') if n.get('type')=='text' else n.get('attrs',{}).get('text','') if n.get('type')=='mention' else ''.join(txt(c) for c in n.get('content',[]) or [])
lk=lambda k:{'type':'text','text':W[k]['n'].replace('S-','S2-'),'marks':[{'type':'link','attrs':{'href':f"https://app.staging.shopview.com/workorders/{W[k]['id']}/lines"}}]}
i=[n for n,b in enumerate(C) if b['type']=='paragraph' and txt(b).startswith('When a customer only buys')][0]
C[i]={'type':'paragraph','content':[{'type':'text','text':'When a customer only buys a part, the draft often comes out as '},{'type':'text','text':'Not built','marks':[{'type':'strong'}]},{'type':'text','text':': no part, no hours, and it can’t be added. Sometimes it gets 0.25 h of labor, which the customer pays for.'},{'type':'hardBreak'},{'type':'text','text':'On 30 December it went wrong 6 of 14 times.'},{'type':'hardBreak'},{'type':'text','text':'Where it happens:','marks':[{'type':'strong'}]},{'type':'text','text':' staging. The new chat isn’t on production yet.'}]}
ol=[b for b in C if b['type']=='orderedList'][0]; assert 'Estimated is 0.25' in txt(ol['content'][-1])
ol['content'][-1]['content']=[{'type':'paragraph','content':[{'type':'text','text':'Look at '},{'type':'text','text':'Draft 1 Sell 2 wiper blades','marks':[{'type':'strong'}]},{'type':'text','text':'. It can say Not built, with Parts (0). If it’s right (2 wiper blades, 0.0 h), try again on another work order.'}]}]
f=[b for b in C if txt(b).startswith('Fastest way')][0]; f['content'][2]=lk('rw_15269_0')
T=[b for b in C if b['type']=='table'][0]; hd=T['content'][0]; cell=lambda *c:{'type':'tableCell','attrs':{},'content':[{'type':'paragraph','content':list(c)}]}; t=lambda s:{'type':'text','text':s}; c=t(', ')
R=[('Sell him 2 wiper blades, no install',['rw_15269_0'],'Not built'),('Sell him 3 marker lights, no install',['rx_15269_1'],'Not built'),('4 mudflaps, parts only, no labor',['rx_15269_2'],'Not built'),('Sell him an alternator, parts only',['rw_15269_5'],'Not built'),('Parts only: 2 batteries and a terminal kit',['rx_15269_4'],'The kit is listed under the batteries, and again as a second draft that is Not built'),('Customer just wants to buy 2 headlight bulbs, he will put them in himself',['rx_15269_5'],'2 bulbs with 0.25 h of labor'),('Sell him 2 wiper blades, no install',['rw_15269_1','rw_15269_2'],'Right: 2 wiper blades, 0 h (4 of 5 times)'),('Sell him a set of wiper blades, no install',['rw_15269_3'],'Right: 1 set, 0 h'),('Parts only: 2 wiper blades',['rw_15269_4'],'Right: 2 wiper blades, 0 h'),('Sell him 4 lug nuts, no install',['rx_15269_0'],'Right: 4 lug nuts, 0 h'),('Just the parts for front brakes, customer does the work',['rx_15269_3'],'Right: 2 pad sets, 0 h')]
T['content']=[hd]+[{'type':'tableRow','content':[cell(t(a)),cell(*[x for n,k in enumerate(w) for x in ([c] if n else [])+[lk(k)]]),cell(t(r))]} for a,w,r in R]
for b in C:
    if b['type']=='paragraph' and txt(b).startswith('The parts with the quantity'):
        b['content'][0]['text']=b['content'][0]['text'].replace('as the last two rows already do','as the last five rows show')
    if txt(b).startswith('Tested on:'): b['content']=[t('Tested on: 30 December 2026, staging, version v26.52.5-16c3ca9. On 29 December (v26.52.5-5537b2e), "no install" added 0.25 h of labor 4 of 4 times, for example S2-81283.')]
    if txt(b).startswith('Updated on 30'): b['content']=[{'type':'text','text':'Updated on 30 December 2026: tested again. The title, the summary, the table and the picture now show today’s results.','marks':[{'type':'em'}]}]
TI='LLM: Shop Coach: a part sold without labor often comes out as "Not built", or gets 0.25 h of labor'
print(TI); [print('-',b['type'],txt(b)[:600]) for b in C]
if GO:
    a=json.loads(cu('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/rr/sale-not-built.png',U+K+'/attachments'))[0]['id']
    h=subprocess.run(['curl','-s','-m','45','-D','-','-o','/dev/null',B+f'attachment/content/{a}'],capture_output=True,text=True).stdout; u=re.search(r'/file/([0-9a-f-]{36})/',h).group(1); print('att',a,u)
    m=[b for b in C if b['type']=='mediaSingle'][0]; m['content'][0]['attrs']={'type':'file','id':u,'collection':'','width':830,'height':431}
    json.dump({'fields':{'summary':TI,'description':d}},open('/tmp/coach/ed/SV-15269-2.json','w')); print(cu('-X','PUT','-H','Content-Type: application/json','-d','@/tmp/coach/ed/SV-15269-2.json','-w','%{http_code}',U+K)[-300:])
    n=json.loads(cu(U+K+'?fields=summary,status,description,priority,assignee,parent,attachment'))['fields']; print(n['summary']==TI,n['status']['name'],n['priority']['name'],n['assignee']['displayName'],n['parent']['key'],json.dumps(n['description']).count('"type": "media"'),[x['filename'] for x in n['attachment']],re.sub(r'\s','',txt(n['description']))==re.sub(r'\s','',txt(d)))
