from kit import *
AP={v['wo']:k for k,v in json.load(open('/tmp/pt/wos.json')).items()}
def look(p,brief=False):
    r=p.get('/invoices'); q=r['props'].get('portal',{}); o={}
    if r['comp']!='invoices/Index': return {'landed':r['url'],'page':r['comp'],'code':r['code']}
    inv=r['props']['invoices']; inv=inv.get('data',inv) if isinstance(inv,dict) else inv
    o['shop']=(r['props'].get('tenant') or {}).get('name'); o['shops']=[c['name'] for c in q.get('clients',[])]; o['invoices']=(r['props'].get('totalResults'),sorted({str(((i.get('customer') or {}).get('name')) or i.get('customer_name')) for i in inv}))
    o['counts']={k:v for k,v in q.items() if 'ount' in k or 'ending' in k}
    for n,u in (('requests','/service-requests'),('approvals','/approvals'),('manage','/admin/service-requests'),('settings','/admin/settings'),('user settings','/settings/profile'),('pay methods','/payment-methods'),('payments','/payments')):
        g=p.get(u); d=g['props']; x=(g['code'],g['comp'],g['url'] if g['url']!=u else '')
        if n in('requests','manage') and 'serviceRequests' in d: x+=(sorted(i.get('description','')[:34] for i in d['serviceRequests']['data']),)
        if n=='approvals' and 'pendingApprovalRequests' in d: x+=(sorted(AP.get(i['work_order_id'],i['id'][:8]) for i in d['pendingApprovalRequests']['data']),)
        if n=='payments' and 'payments' in d: x+=(sorted(str(i.get('customer_name')) for i in d['payments'].get('data',[])),)
        o[n]=x
    return o
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]: print('==',n); [print('   ',k,v) for k,v in look(PO(n)).items()]
