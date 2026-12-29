import sys; sys.path.insert(0,'/tmp/t78'); from t import *
s=S('st'); T0=time.time(); T=s.taxes(); have={x['name'] for x in T}; need=[n for n in (f'ZZ78 QA Fill {i:03d}' for i in range(262)) if n not in have]; q=[]
def one(n):
    if time.time()-T0<48: q.append(s.timed('POST','/api/taxes',{'name':n,'isEnabledLabor':True,'isEnabledParts':True,'isEnabledShopSupplies':True,'isDefault':False,'rates':[{'name':'R','percentage':3}]}))
with TP(5) as x: list(x.map(one,need))
print('before',len(T),'added',len(q),'codes',{a for a,_ in q},'slowest',round(max(b for _,b in q),2),'now',len(s.taxes()))
