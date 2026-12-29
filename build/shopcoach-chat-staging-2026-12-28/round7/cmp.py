import sys,json; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
K=['status','description','part_number','part_source_type','part_category_id','inventory_part_id','catalogue_part_id','vendor_id','quantity','cost','sell_price','core_charge','total_core_charge','core_part_id','environmental_charge','margin','workplace_tax','pricedBy']
for k in ('h1','h1n','h2','h2n'):
    for l in api('GET','/api/work-orders/lines/'+W[k]['id'])[1]['data']['collection']:
        for p in (l.get('part_requests') or [])+(l.get('parts') or []): print(k,{x:p.get(x) for x in K})
        print(k,'line parts total',l.get('total_parts_sell_price'),'warranty',l.get('is_warranty'))
