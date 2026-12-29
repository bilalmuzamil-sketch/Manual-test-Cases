import sys; sys.path.insert(0,'/tmp/t78'); from t import *
s=S(sys.argv[1]); R=s.R; ve={'credit_term':'COD','credit_limit':0,'name':'ZZAUTOTEST SV-15078 V'}; t=[R['tax'][f'ZZ78 QA Tax {i:02d}'] for i in (4,5)]
if 'ven' not in R: r=s.api('POST','/api/parts-catalogue/add-vendor',{**ve,'tax_id':t[0]}); R['ven']=r[1]['data']['vendor_id']; s.save()
f={x['id']:x['isDeletable'] for x in s.taxes()}; print('tax04 free?',f[t[0]],'tax05 free?',f[t[1]])
for k,x in (('same tax',t[0]),('same tax',t[0]),('other tax',t[1]),('other tax',t[0]),('other tax',t[1])):
    print(s.E,k,s.timed('POST','/api/parts-catalogue/change-vendor',{**ve,'vendor_id':R['ven'],'tax_id':x}))
f={x['id']:x['isDeletable'] for x in s.taxes()}; print('now 04',f[t[0]],'05',f[t[1]],len(f))
if s.E!='st':
    B=R['co']['B']; W=R['wo']['main']
    for i in range(5): print(s.E,'customer',s.timed('POST','/api/customers/change',{'id':B,'company_id':B,'name':'ZZAUTOTEST SV-15078 B','tax':{'id':t[i%2]}}))
    s.api('POST','/api/customers/change',{'id':B,'company_id':B,'name':'ZZAUTOTEST SV-15078 B','tax':None})
