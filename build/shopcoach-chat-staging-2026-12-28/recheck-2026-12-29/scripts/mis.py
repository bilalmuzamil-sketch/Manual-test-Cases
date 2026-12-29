import sys; E=sys.argv[1]; sys.argv=['x',E]; exec(open('/tmp/coach/q/qs.py').read().split("if __name__")[0])
mk(['n1','n2'],{'make':'Freightliner','model':'Cascadia','year':'2022'}); mk(['v1'])
if 'old' not in S: S['old']=api('POST','/api/vehicles/create',{'company_id':S['co'],'customer_id':S['ct'],'unit':'ZZ-OLD','make':'Kenworth','model':'T800','year':'1995'})[1]['data']['id']; save()
def go(a): return run(a)
with TP(3) as x: list(x.map(go,[['n1','Replace the starter'],['n2','Replace the water pump'],['v1','Replace the starter']]))
for k in ('n1','n2'):
    l=json.load(open(D+f'api/{k}.json'))['plans'][-1]['proposal']['lines'][0]; print(k,W[k]['n'],l['name'],l['estimate'],'|',(l['labor'].get('recommended') or {}).get('basis') or str(l['labor'].get('recommended'))[:200],'| add-on',l.get('age_add_on'))
i=W['v1']['id']; print('change truck',api('POST','/api/work-orders/change-vehicle',{'work_order_id':i,'vehicle_id':S['old']})[0]); t=th(i)[1]; p=t['plans'][-1]; print('v1',W['v1']['n'],p['status'],p['revision'],p['add_check'],[l.get('blocked') for l in p['proposal']['lines']])
