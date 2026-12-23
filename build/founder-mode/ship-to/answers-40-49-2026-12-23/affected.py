import json,re,html,sys
D=json.load(open('/tmp/claude-0/s/009377708766/scratchpad/live-v37.json')); C={c['id']:c for c in D['cases']}
st={i['case_id']:i['current_status'] for i in D['items']}
p=lambda h:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',h or '')))
def body(c): return ' '.join([c['title'],p(c['preconditions']),p(c['steps']),p(c['expected']),p(json.dumps(c.get('steps_separated') or '',ensure_ascii=False))])
def refs(c): return str(c.get('refs') or c.get('references') or '')
Q={'S5-E3':r'Invoice not created|S5-E3','S13-R2':r'S13-R2|refund|cheque|credit memo','S10-N5':r'S10-N5|up to 500|500 (documents|estimates|open)','S13-R5/R4':r'S13-R[45]|Automated Sales Tax|Out of scope|tax agenc','S8-N2':r'S8-N2|Change Customer.*[Ii]nvoiced|[Ii]nvoiced.*Change Customer','S7-R10':r'S7-R10|\b[Mm]erg','S4-R3':r'S4-R3|Used before','S3-N3/S5-R10':r'S3-N3|S5-R10|Already saved','S6-N1':r'S6-N1','Address 2':r'Address 2|Unit \d|Suite','S1-R11 Cancel':r'S1-R11|"Cancel"'}
if __name__=='__main__':
    for k,r in Q.items():
        print('\n##',k)
        for i,c in C.items():
            b=body(c)+' '+refs(c)
            m=re.findall(r,b)
            if m: print(' ',i,'v%s'%c['version_no'],st[i],c['title'][:95],'|',refs(c)[:60],'|',(re.findall(r'AUTOMATION: ?[^.]{0,60}',b) or ['?'])[-1][:60])
