exec(open('/tmp/coach/q/note.py').read().split("C=[(")[0])
mk(['ie_a','ie_b'],{'make':'Freightliner','model':'Cascadia','year':'2024','notes':'Engine is a Cummins X15. Uses only Meritor brake shoes.'})
print(api('GET','/api/work-orders/view/'+W['ie_a']['id'])[1]['data']['work_order']['vehicle'].get('notes'))
with TP(2) as x: list(x.map(one,[('ie_a',None,None,['Replace the water pump.'],None),('ie_b',None,None,['Replace the rear brake shoes.'],None)]))
