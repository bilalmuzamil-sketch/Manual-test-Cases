import sys; from kit import *
w=json.load(open('wos.json'))
for k in sys.argv[1:]:
    s=SV('A' if k[1]=='A' else 'B'); x=s.api('GET','/api/work-orders/view/'+w[k]['wo'])[1]['data']; x=x.get('work_order',x); d=s.api('GET','/api/work-orders/lines/'+w[k]['wo'])[1]['data']; d=d if isinstance(d,list) else d.get('collection') or d.get('lines'); print(k,x['display_number'],x['status'],[(l.get('name') or l.get('line_name'),l.get('status')) for l in d])
