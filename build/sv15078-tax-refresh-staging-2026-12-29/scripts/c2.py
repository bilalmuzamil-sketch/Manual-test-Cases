exec(open('/tmp/t78/flags.py').read())
R.setdefault('cu9',[]); 
while len(R['cu9'])<9: i=len(R['cu9']); R['cu9'].append(s.api('POST','/api/customers/create',{'name':f'ZZAUTOTEST SV-15078 load {i}'})[1]['data']['company_id'])
s.save(); 
def p(i): return [s.timed('POST','/api/customers/change',{'id':R['cu9'][i],'company_id':R['cu9'][i],'name':f'ZZAUTOTEST SV-15078 load {i}','tax':{'id':tid['0'+str(4+j%2)]}}) for j in range(4)]
with TP(9) as x: Q=sum(x.map(p,range(9)),[])
q=[b for _,b in Q]; l=f"{time.strftime('%FT%TZ',time.gmtime())}|st|{len(s.taxes())}|9 people at once, customer save|median {st.median(q):.2f}|max {max(q):.2f}|n {len(q)}|codes {sorted({a for a,_ in Q})}|"; print(l); open('times.txt','a').write(l+'\n')
for i in range(9): s.api('POST','/api/customers/change',{'id':R['cu9'][i],'company_id':R['cu9'][i],'name':f'ZZAUTOTEST SV-15078 load {i}','tax':None})
chk('all let go',set())
