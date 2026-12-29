import sys; sys.path.insert(0,'/tmp/t78'); from t import *
s=S('st',jar='/tmp/t78/B.jar'); sh=lambda k:print(k,[(x['name'],'default' if x['isDefault'] else '','can be deleted' if x['isDeletable'] else 'in use') for x in s.taxes()],flush=True)
b=lambda n,p,d,rt=None:{'name':n,'isEnabledLabor':True,'isEnabledParts':True,'isEnabledShopSupplies':True,'isDefault':d,'rates':rt or [{'name':'R','percentage':p}]}
sh('start'); z=next(x for x in s.taxes() if x['name']=='Zero Tax')
for n in ('ZZ78 D1','ZZ78 D2'):
    if n not in {x['name'] for x in s.taxes()}: s.api('POST','/api/taxes',b(n,1,False))
I={x['name']:x for x in s.taxes()}; sh('two new taxes')
try:
    for n in ('ZZ78 D1','ZZ78 D2'):
        c,_=s.api('POST','/api/taxes/'+I[n]['id'],b(n,1,True,I[n]['rates'])); sh(f'{n} made default {c}'); print('delete default ->',s.api('DELETE','/api/taxes/'+I[n]['id'],q=True)[0])
finally:
    c,_=s.api('POST','/api/taxes/'+z['id'],{**{k:z[k] for k in('name','isEnabledLabor','isEnabledParts','isEnabledShopSupplies','rates')},'isDefault':True}); sh(f'Zero Tax default again {c}')
for n in ('ZZ78 D1','ZZ78 D2'): print('delete',n,s.api('DELETE','/api/taxes/'+I[n]['id'])[0])
sh('end')
