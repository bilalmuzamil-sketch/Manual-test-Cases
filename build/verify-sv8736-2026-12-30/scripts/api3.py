import sys,time
from api import *
e=sys.argv[1]; a=Api(e); f=f'/tmp/sv8736/{e}.json'; S=json.load(open(f)); X=S['x']
sv=lambda:json.dump(S,open(f,'w'),indent=1)
SIX=[124.96545,122.99656,40.99885,0.123456,999.00001,1000.55555]
def req(o,l,items,ven,tag,**kw):
    out=[]
    for i,(c,q) in enumerate(items,1):
        r=a.p('/api/work-orders/part/make-request',dict({'work_order':o,'line':l,'description':f'Part {i} at {c}','part_number':f'Z{tag}-{i}','quantity':q,'part_source_type':'vendor','is_authorized':True,'part_category_id':S['cat'],'cost':c,'sell_price':round(c*1.5+1,2),'vendor_id':S['v'][ven]},**kw))
        if r[0]>=300: print(tag,i,'REQ',r[0],j(r[1])); continue
        dd=r[1].get('data') or {}; pid=dd.get('part_request_id') or dd.get('id')
        r=a.p('/api/work-orders/part/perform-request-status-action',{'part_request_id':pid,'action':'order','workOrderId':o})
        if r[0]>=300: print(tag,i,'ORDER',r[0],j(r[1]))
        out.append(pid)
    return out
if 'pspr' not in X:
    l=a.g(f"/api/work-orders/lines/{X['ps']}?limit=10")[1]['data']['collection'][0]['line_id']
    print(a.p('/api/work-orders/lines/change-status',{'line_id':l,'status':'authorized','workOrderId':X['ps']}))
    X['pspr']=req(X['ps'],l,[(c,1) for c in SIX],'A','PS'); S['wo']['PS']={'o':X['ps'],'items':[(c,1) for c in SIX],'ven':'A','ps':1}; sv(); print('ps',len(X['pspr']))
def wo(k,groups,**kw):
    if k in S['wo']: return
    r=a.p('/api/work-orders/create',{'company_id':S['co'],'customer_id':S['ct'],'vehicle_id':S['ve'],'workplace_id':S['W'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True}); o=r[1]['data']['work_order_id']
    r=a.p('/api/work-orders/lines/create',{'work_order_id':o,'lineName':f'Case {k}','is_diagnosis':False,'is_authorized_to_repair':True,'is_parts_required_are_authorized':True,'status':'authorized','fixed_price':0}); l=r[1]['data']['line_id']
    for v,it in groups: req(o,l,it,v,k+v,**kw)
    S['wo'][k]={'o':o,'l':l,'items':[x for _,it in groups for x in it],'ven':'+'.join(v for v,_ in groups)}; sv(); print(k,o)
wo('CORE',[('A',[(10.00555,2),(10.00666,1)])],core_charge=5.55555)
wo('TAXUP',[('B',[(72.30,1)])])
wo('MULTI',[('B',[(10.00555,1),(10.00666,1),(10.00777,1)]),('C',[(10.00444,1),(10.00333,1),(10.00222,1)])])
wo('HALFB',[('C',[(1.005,3)]*3+[(2.675,7)])])
wo('EDIT',[('B',[(c,2) for c in SIX])])
wo('HC',[('C',[(4.925,3),(17.715,3),(0.027,15)])])
wo('HC1',[('A',[(4.925,3)])])
r=None
if 'UIH' not in S['wo']:
    r=a.p('/api/work-orders/create',{'company_id':S['co'],'customer_id':S['ct'],'vehicle_id':S['ve'],'workplace_id':S['W'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True}); o=r[1]['data']['work_order_id']
    l=a.p('/api/work-orders/lines/create',{'work_order_id':o,'lineName':'Half a cent','is_diagnosis':False,'is_authorized_to_repair':True,'is_parts_required_are_authorized':True,'status':'authorized','fixed_price':0})[1]['data']['line_id']
    S['wo']['UIH']={'o':o,'l':l,'items':[(4.925,3)],'ven':'A'}; sv(); print('UIH',o)
wo('HQ',[('A',[(0.59,2.5)])])
